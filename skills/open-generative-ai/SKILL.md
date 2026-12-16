---
name: open-generative-ai
description: Automate and orchestrate Anil-matcha/open-generative-ai at D:\ai-tools\open-generative-ai (Next.js studio, workflow-builder, ai-agent, design-agent, Vite, and Electron) to generate image and video assets for D:\ai-video-studio pipelines.
---

# Open Generative AI Automation Skill

## Workspace & Paths
- **Upstream Repository**: https://github.com/anil-matcha/open-generative-ai
- **Local App Directory**: D:\ai-tools\open-generative-ai
- **Project Reference Files**: D:\ai-tools\open-generative-ai\project_knowledge.md and models_dump.json
- **Video Studio Workspace**: D:\ai-video-studio
- **Output Asset Directory**: D:\ai-video-studio\assets\generated

## Available Scripts & Startup Commands
- **Initial Submodules & Dependencies**: Run 
pm run setup (or 
pm install + 
pm run build:packages) if submodules, workspace packages, or 
ode_modules are missing.
- **Web / Studio Dev & Prod Server**: Use 
pm run dev -- -p 3005 or 
pm run build && npm run start -- -p 3005 so port 3001 stays free for FreeLLMAPI.
- **Workspace Builds**: 
pm run build:studio, 
pm run build:workflow, 
pm run build:agent, 
pm run build:design, or 
pm run build:packages.
- **Vite / Electron Workflows**: 
pm run vite:dev, 
pm run electron:dev, or 
pm run electron:build:win when desktop/local binary workflows are needed.

## Execution Protocol for Claude Code
1. **Check Environment & Port Isolation**:
   - Port 3001 is reserved for FreeLLMAPI. Always bind open-generative-ai web/dev servers to port 3005 (or another unused port).
   - Verify D:\ai-tools\open-generative-ai exists and inspect project_knowledge.md or models_dump.json before starting generation jobs.
2. **Start Service Only When Needed**:
   - If the target workflow requires the local app server, start it in a separate background PowerShell process (Start-Process) and check port 3005 before calling endpoints.
3. **Asset Pipeline Integration**:
   - Save or copy generated images and video clips into D:\ai-video-studio\assets\generated with clean scene/character names (e.g., ep01_scene01_bao_panda.png) for downstream Blender rigging or Remotion rendering.
   - Never commit 
ode_modules, build artifacts, model binaries, .env keys, or large generated media files to D:\ai-video-studio.
