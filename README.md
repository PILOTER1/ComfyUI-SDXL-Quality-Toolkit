# ComfyUI SDXL Quality Toolkit

A practical, community-oriented toolkit for building, documenting, and troubleshooting
high-quality SDXL image-generation workflows in ComfyUI.

> Status: initial public release. Contributions, reproducible tests, and feedback are welcome.

## What this project provides

- A concise SDXL workflow checklist for ComfyUI.
- A prompt and negative-prompt template focused on image quality and anatomy.
- A reproducibility template for recording model, sampler, scheduler, steps, CFG,
  resolution, seed, and add-on models.
- A small validation script for checking experiment metadata files.
- Documentation for comparing settings without assuming that more steps always
  produce a better image.

## Quick start

1. Copy `examples/sdxl_experiment.example.json` to your own experiment file.
2. Fill in the model and generation settings you actually used.
3. Validate it:

   ```bash
   python scripts/validate_experiment.py examples/sdxl_experiment.example.json
   ```

4. Record the resulting image and observations alongside the metadata.

## Important notes

- This toolkit does not promise that a particular sampler, CFG, or step count is
  universally best. Results depend on the checkpoint, VAE, prompt, resolution,
  and workflow.
- Do not publish copyrighted model files or other assets unless their licenses
  permit redistribution. Link to the original model pages instead.
- Keep example outputs and settings reproducible, and clearly label illustrative
  or untested configurations.

## Project structure

```text
.
├── docs/
│   ├── workflow-checklist.md
│   └── contribution-guide.md
├── examples/
│   ├── prompt-template.txt
│   └── sdxl_experiment.example.json
├── scripts/
│   └── validate_experiment.py
├── LICENSE
└── README.md
```

## Contributing

Please read [docs/contribution-guide.md](docs/contribution-guide.md) before opening
an issue or pull request. Contributions should include enough information for
others to reproduce the result.

## License

MIT. See [LICENSE](LICENSE).
