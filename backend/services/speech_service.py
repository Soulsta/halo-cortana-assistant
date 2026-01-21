"""
Azure Speech Service - Handle speech-to-text and text-to-speech
"""
import azure.cognitiveservices.speech as speechsdk
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class AzureSpeechService:
    def __init__(self, speech_key: str, speech_region: str):
        self.speech_key = speech_key
        self.speech_region = speech_region
        
        # Configure speech
        self.speech_config = speechsdk.SpeechConfig(
            subscription=speech_key,
            region=speech_region
        )
        
        # Set voice to sound like Cortana (closest we can get)
        self.speech_config.speech_synthesis_voice_name = "en-US-JennyNeural"
        
        logger.info("Azure Speech Service initialized")
    
    def speech_to_text(self) -> Optional[str]:
        """
        Convert speech to text using microphone
        
        Returns:
            Recognized text or None if failed
        """
        try:
            speech_recognizer = speechsdk.SpeechRecognizer(
                speech_config=self.speech_config
            )
            
            logger.info("Listening for speech...")
            result = speech_recognizer.recognize_once()
            
            if result.reason == speechsdk.ResultReason.RecognizedSpeech:
                logger.info(f"Recognized: {result.text}")
                return result.text
            elif result.reason == speechsdk.ResultReason.NoMatch:
                logger.warning("No speech recognized")
                return None
            else:
                logger.error(f"Speech recognition error: {result.reason}")
                return None
                
        except Exception as e:
            logger.error(f"Error in speech_to_text: {e}")
            return None
    
    def text_to_speech(self, text: str, output_file: Optional[str] = None) -> bool:
        """
        Convert text to speech
        
        Args:
            text: Text to convert to speech
            output_file: Optional file path to save audio
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Configure audio output
            if output_file:
                audio_config = speechsdk.audio.AudioOutputConfig(
                    filename=output_file
                )
            else:
                audio_config = speechsdk.audio.AudioOutputConfig(
                    use_default_speaker=True
                )
            
            # Create synthesizer
            speech_synthesizer = speechsdk.SpeechSynthesizer(
                speech_config=self.speech_config,
                audio_config=audio_config
            )
            
            # Customize voice with SSML for Cortana-like sound
            ssml = f"""
            <speak version='1.0' xml:lang='en-US' xmlns='http://www.w3.org/2001/10/synthesis' 
                   xmlns:mstts='http://www.w3.org/2001/mstts'>
                <voice name='en-US-JennyNeural'>
                    <mstts:express-as style="assistant" styledegree="2">
                        <prosody rate="0%" pitch="-5%">
                            {text}
                        </prosody>
                    </mstts:express-as>
                </voice>
            </speak>
            """
            
            # Synthesize
            result = speech_synthesizer.speak_ssml_async(ssml).get()
            
            if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
                logger.info("Speech synthesis completed")
                return True
            else:
                logger.error(f"Speech synthesis failed: {result.reason}")
                return False
                
        except Exception as e:
            logger.error(f"Error in text_to_speech: {e}")
            return False

# Test function
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv
    
    load_dotenv()
    
    speech_service = AzureSpeechService(
        speech_key=os.getenv("AZURE_SPEECH_KEY"),
        speech_region=os.getenv("AZURE_SPEECH_REGION")
    )
    
    # Test TTS
    speech_service.text_to_speech("Hello Chief, Cortana systems online and ready for orders.")
