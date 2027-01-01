# SDXL workflow checklist

Use this checklist when creating or comparing a ComfyUI SDXL workflow.

## Before generation

- [ ] Record the exact checkpoint name and version.
- [ ] Record the VAE, if selected separately.
- [ ] Confirm the intended SDXL base/refiner setup (if any).
- [ ] Record LoRAs, strengths, and source/license information.
- [ ] Use a resolution appropriate for the checkpoint and workflow.
- [ ] Save the seed and the complete positive/negative prompts.

## Sampling

Record all of the following rather than relying on memory:

- Sampler
- Scheduler
- Steps
- CFG
- Denoise
- Seed

More steps do not automatically mean a better image. Compare settings using the
same prompt, seed, checkpoint, and resolution wherever possible.

## Review

Check:

- Composition and framing
- Face and eye consistency
- Hands and fingers
- Anatomy and proportions
- Repeated or duplicated subjects
- Background coherence
- Artifacts, oversharpening, and unwanted texture

## Reproducibility

Save the ComfyUI workflow JSON with the image when possible. Remove private paths,
tokens, and personal information before sharing it publicly.
