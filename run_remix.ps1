Set-StrictMode -Off
cd D:\ai-video-studio
New-Item -ItemType Directory -Path "output" -Force | Out-Null

$sourceVideo = "D:\ai-video-studio\assets\source.mp4"
$planPath = "D:\ai-video-studio\assets\remix_plan.json"

$plan = Get-Content $planPath -Raw -Encoding UTF8 | ConvertFrom-Json
$totalDur = [double](ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$sourceVideo")
Write-Host "Thoi luong source.mp4: $totalDur giay | So canh: $($plan.Count)" -ForegroundColor Cyan

Add-Type -AssemblyName System.Speech

foreach ($scene in $plan) {
  $id = $scene.scene_id
  $text = $scene.narration
  $start = $scene.source_start
  $end = $scene.source_end

  Write-Host "--- Dang xu ly Scene $id ($start -> $end) ---" -ForegroundColor Yellow

  $mp3 = "D:\ai-video-studio\assets\scene_$id.mp3"
  $wav = "D:\ai-video-studio\assets\scene_$id.wav"
  $srt = "D:\ai-video-studio\assets\scene_$id.srt"
  $srtFfmpeg = ($srt -replace '\\', '/') -replace ':', '\:'
  $rawCut = "D:\ai-video-studio\output\raw_cut_$id.mp4"
  $finalPart = "D:\ai-video-studio\output\part_$id.mp4"

  Remove-Item $rawCut, $finalPart -Force -ErrorAction SilentlyContinue

  # Chi tao lai mp3 neu chua co hoac rong
  if (-not (Test-Path $mp3) -or ((Get-Item $mp3).Length -eq 0)) {
    if (Get-Command edge-tts -ErrorAction SilentlyContinue) {
      edge-tts --voice "en-US-AriaNeural" --text "$text" --write-media "$mp3" 2>$null
    }
    if (-not (Test-Path $mp3) -or ((Get-Item $mp3).Length -eq 0)) {
      $synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
      $synth.SetOutputToWaveFile($wav)
      $synth.Speak($text)
      $synth.Dispose()
      ffmpeg -y -i "$wav" -c:a libmp3lame -b:a 192k "$mp3" -loglevel error
      Remove-Item $wav -Force -ErrorAction SilentlyContinue
    }
  }

  $audDur = [double](ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$mp3")
  $tsEnd = [TimeSpan]::FromSeconds($audDur)
  $endStr = "{0:00}:{1:00}:{2:00},{3:000}" -f $tsEnd.Hours, $tsEnd.Minutes, $tsEnd.Seconds, $tsEnd.Milliseconds
  $srtContent = "1`r`n00:00:00,000 --> $endStr`r`n$text`r`n"
  Set-Content -Path $srt -Value $srtContent -Encoding UTF8

  # Cat canh tu source.mp4
  ffmpeg -y -ss $start -to $end -i "$sourceVideo" -an -c:v libx264 -preset fast -r 30 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2" -pix_fmt yuv420p "$rawCut" -loglevel error

  $vidDur = [double](ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$rawCut")
  if ($vidDur -le 0) { $vidDur = 1 }
  $ratio = [Math]::Round(($audDur / $vidDur), 4)

  # Dong bo toc do hinh + gan giong doc + chen phu de
  ffmpeg -y -i "$rawCut" -i "$mp3" -vf "setpts=${ratio}*PTS,subtitles='${srtFfmpeg}':force_style='FontName=Arial,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2'" -c:v libx264 -preset fast -r 30 -c:a aac -b:a 192k -pix_fmt yuv420p -shortest "$finalPart" -loglevel error

  if (Test-Path $finalPart) {
    Write-Host "OK: Da tao $finalPart" -ForegroundColor Green
  } else {
    Write-Host "LOI: Khong tao duoc $finalPart" -ForegroundColor Red
    exit 1
  }
}

$partsTxt = "D:\ai-video-studio\output\parts.txt"
1..$plan.Count | ForEach-Object { "file 'D:/ai-video-studio/output/part_$_.mp4'" } | Set-Content -Path $partsTxt -Encoding ASCII

$outFinal = "D:\ai-video-studio\output\final_remix_video.mp4"
ffmpeg -y -f concat -safe 0 -i "$partsTxt" -c copy "$outFinal" -loglevel error

if (Test-Path $outFinal) {
  Write-Host "HOAN TAT! Video thanh pham: $outFinal" -ForegroundColor Green
  Get-Item $outFinal | Select-Object Name, Length, LastWriteTime
}
