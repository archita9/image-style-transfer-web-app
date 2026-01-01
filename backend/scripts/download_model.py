import os
import tensorflow as tf
import tensorflow_hub as hub

# Define the model URL
MODEL_URL = 'https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2'

# Define export path
EXPORT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'models', 'style_transfer', '1')

class StyleTransferWrapper(tf.Module):
    def __init__(self):
        self.model = hub.load(MODEL_URL)

    @tf.function(input_signature=[
        tf.TensorSpec(shape=(None, None, None, 3), dtype=tf.float32, name='content_image'),
        tf.TensorSpec(shape=(None, None, None, 3), dtype=tf.float32, name='style_image')
    ])
    def serve(self, content_image, style_image):
        return self.model(content_image, style_image)

def download_and_save_model():
    print(f"Downloading model from {MODEL_URL}...")
    try:
        # Create the wrapper
        wrapper = StyleTransferWrapper()
        print("Model downloaded and wrapped successfully.")
        
        # Save the model
        print(f"Saving model to {EXPORT_PATH}...")
        tf.saved_model.save(wrapper, EXPORT_PATH, signatures={'serving_default': wrapper.serve})
        print("Model saved successfully.")
        
    except Exception as e:
        print(f"Error downloading/saving model: {e}")

if __name__ == "__main__":
    download_and_save_model()
