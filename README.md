# NeuTTS-Air Testing for Shinsuke

This directory contains testing code for the [Neuphonic NeuTTS-Air](https://huggingface.co/neuphonic/neutts-air) text-to-speech model.

## Overview

NeuTTS-Air is a state-of-the-art TTS model that features:
- ⚡ **Real-time generation** - Fast inference on CPU
- 🎭 **Instant voice cloning** - Clone any voice with 3-15 seconds of reference audio
- 📱 **On-device deployment** - Optimized for mobile/embedded devices
- 🎯 **High quality** - Natural-sounding speech synthesis

## Quick Start

### 1. Setup Environment

Run the setup script to install all dependencies:

```bash
cd tts_test
bash setup.sh
```

This will:
- Create a Python virtual environment
- Install `espeak-ng` (required dependency)
- Clone the `neutts-air` repository
- Install all Python dependencies

### 2. Activate Environment

```bash
source venv/bin/activate
```

### 3. Setup Reference Audio

NeuTTS-Air works best with reference audio for voice cloning. You have two options:

#### Option A: Use sample audio from the repo

```bash
# Copy sample reference files
cp neutts-air/samples/dave.wav samples/reference.wav
cp neutts-air/samples/dave.txt samples/reference.txt
```

#### Option B: Provide your own reference audio

1. Record or obtain a clean audio sample (3-15 seconds)
2. Save it as `samples/reference.wav`
3. Create `samples/reference.txt` with the transcript

For detailed requirements, run:
```bash
python test_neutts.py --setup-instructions
```

### 4. Run Tests

Test voice cloning:

```bash
python test_neutts.py --voice-clone
```

Generated audio will be saved to `output/` directory.

## Requirements

- **Python**: 3.11 or higher
- **OS**: macOS or Linux
- **Dependencies**:
  - espeak-ng (for phonemization)
  - PyTorch
  - soundfile, librosa, numpy
  - neutts-air package

## Reference Audio Guidelines

For best voice cloning results, your reference audio should:

- ✅ Be **mono channel**
- ✅ Have **16-44 kHz** sample rate
- ✅ Be **3-15 seconds** long
- ✅ Have **minimal background noise**
- ✅ Contain **natural, continuous speech**
- ✅ Be spoken in a **consistent tone**

## Directory Structure

```
tts_test/
├── README.md              # This file
├── setup.sh               # Setup script
├── requirements.txt       # Python dependencies
├── test_neutts.py        # Main test script
├── samples/              # Reference audio samples
│   ├── reference.wav     # Your reference audio
│   ├── reference.txt     # Transcript of reference audio
│   └── README.md         # Reference audio setup guide
├── output/               # Generated TTS audio (created during testing)
├── neutts-air/           # Cloned neutts-air repo (created by setup.sh)
└── venv/                 # Python virtual environment (created by setup.sh)
```

## Integration with Shinsuke

Once testing is complete, this TTS model can be integrated into the Shinsuke project:

1. **Service Layer**: Create `api/tts/neutts_air.py`
2. **Celery Task**: Add TTS task in `worker/tasks/tts.py`
3. **Configuration**: Add NeuTTS provider to `.env`
4. **API Route**: Expose via `/v1/tts` endpoint

Example integration:

```python
# api/tts/neutts_air.py
from neuttsair.neutts import NeuTTSAir

class NeuTTSAirService:
    def __init__(self):
        self.tts = NeuTTSAir(
            backbone_repo="neuphonic/neutts-air-q4-gguf",
            backbone_device="cpu",
            codec_repo="neuphonic/neucodec",
            codec_device="cpu"
        )
        # Load default reference voice
        self.default_ref_codes = self.tts.encode_reference("voices/default.wav")

    def synthesize(self, text: str, ref_codes=None, ref_text=""):
        if ref_codes is None:
            ref_codes = self.default_ref_codes
        return self.tts.infer(text, ref_codes, ref_text)
```

## Troubleshooting

### espeak-ng not found

**macOS:**
```bash
brew install espeak-ng
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install espeak-ng
```

### Import errors

Make sure you've activated the virtual environment:
```bash
source venv/bin/activate
```

And installed all dependencies:
```bash
cd neutts-air && pip install -r requirements.txt
```

### Model download issues

Models are downloaded from Hugging Face on first run. Ensure you have:
- Internet connection
- Sufficient disk space (~500MB for models)

## Performance Notes

- **CPU Inference**: Works well on modern CPUs
- **GPU Acceleration**: Can use CUDA if available (change `device="cpu"` to `device="cuda"`)
- **Memory**: Requires ~2GB RAM
- **Speed**: Real-time on most modern hardware

## Next Steps

1. ✅ Test basic voice cloning
2. ⏭️ Experiment with different reference voices
3. ⏭️ Integrate into Shinsuke API
4. ⏭️ Add voice profile management
5. ⏭️ Implement voice caching for faster inference

## Resources

- [NeuTTS-Air on Hugging Face](https://huggingface.co/neuphonic/neutts-air)
- [Neuphonic GitHub](https://github.com/neuphonic/neutts-air)
- [Shinsuke Project Spec](../project_spec.md)
