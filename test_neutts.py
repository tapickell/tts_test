#!/usr/bin/env python3
"""
NeuTTS-Air Test Script
Tests the Neuphonic NeuTTS-Air TTS model for the Shinsuke project.
"""

import sys
import os
from pathlib import Path
import soundfile as sf

# Add neutts-air to path
neutts_path = Path(__file__).parent / "neutts-air"
if neutts_path.exists():
    sys.path.insert(0, str(neutts_path))

try:
    from neuttsair.neutts import NeuTTSAir
except ImportError as e:
    print(f"Error importing NeuTTSAir: {e}")
    print("\nMake sure you've run setup.sh first!")
    print("Run: bash setup.sh")
    sys.exit(1)


def test_basic_tts():
    """Test basic text-to-speech synthesis."""
    print("=" * 60)
    print("Testing NeuTTS-Air Basic TTS")
    print("=" * 60)

    print("\n1. Initializing NeuTTS-Air model...")
    print("   - Loading backbone model (neuphonic/neutts-air-q4-gguf)")
    print("   - Loading codec model (neuphonic/neucodec)")

    try:
        tts = NeuTTSAir(
            backbone_repo="neuphonic/neutts-air-q4-gguf",
            backbone_device="cpu",
            codec_repo="neuphonic/neucodec",
            codec_device="cpu"
        )
        print("   ✓ Models loaded successfully\n")
    except Exception as e:
        print(f"   ✗ Error loading models: {e}")
        return False

    # Test with simple text
    test_text = "Hello! My name is Shinsuke. I am your faithful AI assistant."

    print("2. Generating speech...")
    print(f"   Input: '{test_text}'")

    try:
        # For basic TTS without voice cloning, we can use the model directly
        # Note: For best results, you should provide reference audio
        # This is a simplified example
        output_path = "tts_test/output/basic_test.wav"
        os.makedirs("tts_test/output", exist_ok=True)

        print("\n   Note: For best results with NeuTTS-Air, use reference audio.")
        print("   This basic test may have limited quality.")
        print("   See test_voice_cloning() for proper usage.\n")

        # Basic inference (you may need to adapt this based on the actual API)
        # The model is designed primarily for voice cloning with reference audio
        print("   ⚠ Skipping basic test - NeuTTS-Air requires reference audio")
        print("   Please use the voice cloning test instead.\n")

        return True

    except Exception as e:
        print(f"   ✗ Error during synthesis: {e}")
        return False


def test_voice_cloning():
    """Test voice cloning with reference audio."""
    print("=" * 60)
    print("Testing NeuTTS-Air Voice Cloning")
    print("=" * 60)

    print("\n1. Initializing NeuTTS-Air model...")

    try:
        tts = NeuTTSAir(
            backbone_repo="neuphonic/neutts-air-q4-gguf",
            backbone_device="cpu",
            codec_repo="neuphonic/neucodec",
            codec_device="cpu"
        )
        print("   ✓ Models loaded successfully\n")
    except Exception as e:
        print(f"   ✗ Error loading models: {e}")
        return False

    # Check for reference audio
    ref_audio_path = "tts_test/samples/reference.wav"
    ref_text_path = "tts_test/samples/reference.txt"

    if not os.path.exists(ref_audio_path):
        print("2. Reference audio not found!")
        print(f"\n   Please provide a reference audio file at:")
        print(f"   {ref_audio_path}")
        print("\n   Requirements:")
        print("   - Mono channel")
        print("   - 16-44 kHz sample rate")
        print("   - 3-15 seconds long")
        print("   - Clean audio with minimal background noise")
        print("   - Natural continuous speech")
        print("\n   Also create a text file with the transcript:")
        print(f"   {ref_text_path}")
        return False

    print("2. Loading reference audio and text...")
    try:
        if os.path.exists(ref_text_path):
            with open(ref_text_path, "r") as f:
                ref_text = f.read().strip()
        else:
            print(f"   Warning: {ref_text_path} not found, using empty reference")
            ref_text = ""

        print(f"   Reference audio: {ref_audio_path}")
        print(f"   Reference text: '{ref_text[:50]}...' ({len(ref_text)} chars)")

        # Encode reference audio
        print("\n3. Encoding reference audio...")
        ref_codes = tts.encode_reference(ref_audio_path)
        print("   ✓ Reference encoded successfully")

    except Exception as e:
        print(f"   ✗ Error loading reference: {e}")
        return False

    # Generate speech with cloned voice
    test_texts = [
        "Hello! I am Shinsuke, your faithful AI assistant.",
        "I can understand your voice commands and respond naturally.",
        "This is a test of the NeuTTS-Air text-to-speech system."
    ]

    print("\n4. Generating speech with cloned voice...")
    os.makedirs("tts_test/output", exist_ok=True)

    for i, text in enumerate(test_texts, 1):
        try:
            print(f"\n   Test {i}/{len(test_texts)}: '{text}'")

            # Generate audio
            wav = tts.infer(text, ref_codes, ref_text)

            # Save to file
            output_path = f"tts_test/output/cloned_test_{i}.wav"
            sf.write(output_path, wav, 24000)

            print(f"   ✓ Saved to: {output_path}")

        except Exception as e:
            print(f"   ✗ Error: {e}")
            return False

    print("\n" + "=" * 60)
    print("✓ Voice cloning test completed successfully!")
    print("=" * 60)
    return True


def create_sample_reference_instructions():
    """Create instructions for providing reference audio."""
    instructions = """
# Reference Audio Setup Instructions

To test NeuTTS-Air voice cloning, you need to provide reference audio:

## 1. Record or find a reference audio sample

Requirements:
- Mono channel audio
- 16-44 kHz sample rate
- 3-15 seconds duration
- Clean audio (minimal background noise)
- Natural, continuous speech

## 2. Save the audio file

Save your reference audio as:
`tts_test/samples/reference.wav`

## 3. Create transcript file

Create a text file with the exact transcript of the reference audio:
`tts_test/samples/reference.txt`

Example content:
```
Hello, my name is Sarah and I'm from California.
I enjoy working with AI technology and voice synthesis.
```

## 4. Run the test

After providing the reference files, run:
```bash
python test_neutts.py --voice-clone
```

## Alternative: Use sample audio

You can download sample reference audio from the neutts-air repository:
```bash
cp neutts-air/samples/dave.wav tts_test/samples/reference.wav
cp neutts-air/samples/dave.txt tts_test/samples/reference.txt
```
"""

    with open("tts_test/samples/README.md", "w") as f:
        f.write(instructions)

    print("Created reference audio instructions: tts_test/samples/README.md")


def main():
    """Main test function."""
    import argparse

    parser = argparse.ArgumentParser(description="Test NeuTTS-Air TTS")
    parser.add_argument(
        "--voice-clone",
        action="store_true",
        help="Test voice cloning (requires reference audio)"
    )
    parser.add_argument(
        "--setup-instructions",
        action="store_true",
        help="Create instructions for reference audio setup"
    )

    args = parser.parse_args()

    if args.setup_instructions:
        create_sample_reference_instructions()
        return

    print("\n" + "=" * 60)
    print("NeuTTS-Air Testing for Shinsuke Project")
    print("=" * 60)
    print()

    if args.voice_clone:
        success = test_voice_cloning()
    else:
        print("Usage options:")
        print("  --voice-clone          Test voice cloning with reference audio")
        print("  --setup-instructions   Create reference audio setup guide")
        print("\nRecommended: Start with --setup-instructions")
        return

    if success:
        print("\n✓ All tests passed!")
    else:
        print("\n✗ Some tests failed. Check output above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
