import pyttsx3 
import os
import sys


def main() ->None:
    try:
        # create output directory if not exists
        output_dir = "output"
        os.makedirs(output_dir , exist_ok=True)


        #initialize engine 
        engine = pyttsx3.init()

        #get available voices
        voices = engine.getProperty("voices")

        #select voice (0 = Hazel UK) , 1 = Zira US)
        if len(voices) > 1 :
           engine.setProperty("voices" , voices[1].id)
        else:
            engine.setProperty("voices" , voices[0].id)

        # set speech rate (default ~200)
        engine.setProperty("rate" , 170)

        # set volume (0.0 to 1.0)
        engine.setProperty("volume" , 1.0)

        # test to convert 
        text = "Hello ronak , this audio is saved offline using pyttsx3"

        # output file path
        output_path = os.path.join (output_dir, "pyttsx3_output.mp3")

        # save to file 
        engine.save_to_file(text , output_path)

        # execute speech engine 
        engine.runAndWait()

        print(f"file saved successfully at : {output_path}")


    except Exception as e:
        print("error occured:" , e)
        sys.exit(1)

if __name__ == "__main__":
    main()

# is tts model ko fastapi ke through iska ek end point bnana h 
# or usko swagger ui pe test krna h swagger ui means swagger ui ke andar screen ke andr
# jb aap execute ka button dbaoge fir vha pe aap apni screen ke andr 
# text likhoge or fir jese hi aap execute kroge to automatically output
# folder me mp3 file store ho jani chahiye 
# ye kaam edgetts or gtts ke liye krna h 

