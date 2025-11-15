# Reflection — Dockerizing QR Code Generator

**Name:** <Your Name>  
**Course / Assignment:** Dockerize QR Code Generator  
**Date:** <YYYY-MM-DD>

## Summary
(2–3 sentences) What the project does and what you delivered.

## Steps I followed
- Built Flask app to generate QR codes.
- Wrote Dockerfile and built image locally.
- Created GitHub repo and CI workflow to push image to DockerHub.

## Challenges & How I solved them
- Example: permission issues writing files in container -> solved by running as non-root user and creating directories with correct ownership in Dockerfile.
- Example: Flask port binding -> exposed & used 0.0.0.0 and PORT env var.

## What I learned
- Basics of Dockerfile layering and caching.
- How to use GitHub Actions to automatically build and push Docker images.

## Next improvements
- Add tests for API.
- Add size optimization to Docker image (multi-stage build).
