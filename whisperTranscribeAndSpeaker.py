
###############################################################################################3
#
# RUN THIS IN VS CODE WITH RIGHT CLICK, run python. I need to add an input for a didfferent fuilename!!!!
#
################################################################################################




print(".... model loaded. Continue");


try: 
    import whisper
    import sys, os
    import time, math
    import logging
    import datetime
    from pathlib import Path



    logging.basicConfig(level=logging.DEBUG)
    logger = logging.getLogger(__name__)
    logger.debug("This is a debug message")


    start_time = time.time()

    logger.debug("1. Load whisper mode - may take a fe minutes l")
    print("Load whisper model - this may take a few minutes");

    model = whisper.load_model("tiny") #tiny, base, small, medium, or large
    print(".... model loaded. Continue");

    #strFileNameBase = "184 for Trinity Sunday John 16"
    #strFileNameBase = "D:\\AKProgramming\\DontSpeakUnlessSpokenTo"
    strFolderLocation = "D:\\Users\\akendrick451\\Documents\\LankyGuys\\"
    strFolderLocation = "E:\\Users\\akendrick451\\Downloads"

    ##strFolderLocatoin = "D:\\AKProgramming\\Transcription-WhisperAI\\"
    strFileNameBase = strFolderLocation + "AkTiggy10MinutesAKTherapist"
    ##strFileNameBase = strFolderLocation + "assessment"
    strExtension = "mp3"
  #  strExtension = "mp4"
    #strExtension = "m4a"
    #strExtension = "m4v" # m4v is video 
    strAudioExtension = "mp4"

    print("Current file to convert is  " +   strFileNameBase + strExtension  + " Enter a ne filename if you want something different" );

    strUserFilePathAndName  = input("Enter file path and name: ")
    print(strUserFilePathAndName);
    if strUserFilePathAndName != "" :
        strFileNameBase, strExtension = os.path.splitext(strUserFilePathAndName)
        print("Current file to convert is now  " +   strFileNameBase    )
         #remove . from extension
        strExtension = strExtension.replace(".","")
        print ("Current extension is " + strExtension)
       



except OSError as err:
    print("OS error:", err)
except ValueError:
    print("Could not convert data to an integer.")
except Exception as err:
    print(f"Unexpected {err=}, {type(err)=}")
    raise

except:  # This must be the last except block
    print("An unexpected error occurred.")


################################################################
# 1 convert from video to audio if needed
################################################################
#from moviepy.editor import *
#video = VideoFileClip(os.path.join("path","to","movie.mp4"))
#video.audio.write_audiofile(os.path.join("path","to","movie_sound.mp3"))
import subprocess

if strExtension != strAudioExtension: # if the file is NOT audio, try to convert to audio
    try: 

        def convert_video_to_audio(video_file_path, audio_file_path):
            command = "ffmpeg -i {} -vn -ar 44100 -ac 2 -b:a 192k {}".format(video_file_path, audio_file_path)
            subprocess.call(command, shell=True)

        if strExtension == "m4v":
            print("Convert from video to audio ... Using filename of " + strFileNameBase)
            video_file = strFileNameBase + "."  + strExtension
            audio_file = strFileNameBase + "." + "mp3"
            print("Convert from video to audio ... from " +video_file + " to " + audio_file )
            convert_video_to_audio(video_file, audio_file)
   


        if strExtension == "mp4":
            print("Convert from video to audio ... Using filename of " + strFileNameBase)
            video_file = strFileNameBase + "."  + strExtension
            audio_file = strFileNameBase + "." + "mp3"
            print("Convert from video to audio ... from " +video_file + " to " + audio_file )
            convert_video_to_audio(video_file, audio_file)
    except:
        print("Error converting video to audio ... exception occurred")



#strNewFileNameBase = input("Enter a new filename, or leave black for " + strFileNameBase)


################################################################
# 2 convert audio to text
################################################################
try:


    import pvfalcon
    print("2a. Trying to get txt from audio... Using filename of " + strFileNameBase)

    result = model.transcribe(strFileNameBase + "." +  strExtension, verbose=False) #verbose=False shows output on screen
    print("2b. Transcription completed")
 #result = model.transcribe(strFileNameBase + ".mp3")

    #print("2c. Writing to standout output")
   # print(result["text"])
    print("2c. Try to find identify speakers")

    transcript_segments = result["segments"]

    falcon = pvfalcon.create(access_key="wI0fnyqq8D2Z0PfJ6iiXIZj06E/4X+LEiRrVD+Ze1RtknG5aFGOzcg==")
    speaker_segments = falcon.process_file(strFileNameBase + "." +  strExtension)

    strCurrentPythonNameAndPath = os.path.abspath(__file__)
    print("File Path:", strCurrentPythonNameAndPath)

    print("2d. Writing to file")
    textDateTimeForFile = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    fBasic = open(strFileNameBase + textDateTimeForFile + 'Basic.txt', 'a') # a for append mode for multiple write statements
    fTranscribed = open(strFileNameBase + textDateTimeForFile + 'Transcribed.txt', 'a') # a for append mode for multiple write statements

    fBasic.write("Created by ATk from python code @ " + strCurrentPythonNameAndPath  + "\n"  )
    fTranscribed.write("Created by ATk from python code @ " + strCurrentPythonNameAndPath  + "\n"  )

    fBasic.write(".... source file " + strFileNameBase + "." +  strExtension  + "\n\n\n"  )

    fBasic.write(result["text"])
    fBasic.close()
    print("2e. Basic file written")

    print("2f. Try to write speakers and transcription")

    def segment_score(transcript_segment, speaker_segment):
        transcript_segment_start = transcript_segment["start"]
        transcript_segment_end = transcript_segment["end"]
        speaker_segment_start = speaker_segment.start_sec
        speaker_segment_end = speaker_segment.end_sec

        overlap = min(transcript_segment_end, speaker_segment_end) - max(transcript_segment_start, speaker_segment_start)
        overlap_ratio = overlap / (transcript_segment_end - transcript_segment_start)
        return overlap_ratio


    for t_segment in transcript_segments:
        max_score = 0
        best_s_segment = None
        for s_segment in speaker_segments:
            score = segment_score(t_segment, s_segment)
            if score > max_score:
                max_score = score
                best_s_segment = s_segment

        if (best_s_segment is not None) :
            print(f"Speaker {best_s_segment.speaker_tag}: {t_segment['text']}")
            fTranscribed.write(f"Speaker  {best_s_segment.speaker_tag}: {t_segment['text']}")
        else:
            print(f"{t_segment['text']}")
            fTranscribed.write(f"{t_segment['text']}")

    fTranscribed.close()
    
    print("2e. Printing filename")
    print (strFileNameBase+ 'Basic and Transcribed.txt')

    print("2f. Trying to open folder")
    import os
    path = strFolderLocation
    path = os.path.realpath(path)
    os.startfile(path)

    print("2x. Completely finished")


    # Print out the elapsed time in minutes
    intElapsedSeconds = time.time()-start_time
    # over 3600 seconds is hours
    # over 60 seconds is minutes
    intElapsedMinutes = 0
    intExtraSeconds = intElapsedSeconds

    if intElapsedSeconds > 60:
        intElapsedMinutes = math.floor(intElapsedSeconds/60)        
        intExtraSeconds = intElapsedSeconds - (intElapsedMinutes*60)

    print("--- %s seconds ---" % (time.time() - start_time))
    print("Run time was " + intElapsedMinutes + " minutes and " + intExtraSeconds + " seconds " )
except Exception as e:
    print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
    print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$Error converting audio to text An exception occurred")
    print("$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$")
    print(f"Unexpected {e=}, {type(e)=}")
    #print (e)
    exc_type, exc_obj, exc_tb = sys.exc_info()
    fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]   
    print()  #blank line
    print(exc_type, fname, exc_tb.tb_lineno)
    print("Error converting audio to text An exception occurred")
    print("--- %s seconds ---" % (time.time() - start_time))    
