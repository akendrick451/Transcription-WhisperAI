import whisper
import sys, os
import time, math
start_time = time.time()




print("Load whisper model - this may take a few minutes");

model = whisper.load_model("large") #tiny, base, small, medium, or large
print(".... model loaded. Continue");

#strFileNameBase = "184 for Trinity Sunday John 16"
#strFileNameBase = "D:\\AKProgramming\\DontSpeakUnlessSpokenTo"
strFolderLocation = "D:\\Users\\akendrick451\\Documents\\LankyGuys\\"
##strFolderLocatoin = "D:\\AKProgramming\\Transcription-WhisperAI\\"
strFileNameBase = strFolderLocation + "78LankyGuys-Latin1stAfterAscension"
##strFileNameBase = strFolderLocation + "assessment"
strExtension = "mp3"
#strExtension = "m4a"
#strExtension = "m4v" # m4v is video 


print("Convert from " + strFileNameBase + strExtension );


################################################################
# 1 convert from video to audio if needed
################################################################
#from moviepy.editor import *
#video = VideoFileClip(os.path.join("path","to","movie.mp4"))
#video.audio.write_audiofile(os.path.join("path","to","movie_sound.mp3"))
import subprocess

if strExtension != strExtension: # if the file is NOT audio, try to convert to audio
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
    except:
        print("Error converting video to audio ... exception occurred")



#strNewFileNameBase = input("Enter a new filename, or leave black for " + strFileNameBase)


################################################################
# 2 convert audio to text
################################################################
try:
      
    print("2a. Trying to get txt from audio... Using filename of " + strFileNameBase)

    result = model.transcribe(strFileNameBase + "." +  strExtension, verbose=False) #verbose=False shows output on screen
    print("2b. Transcribe completed")
    #result = model.transcribe(strFileNameBase + ".mp3")

    print("2c. Writing to standout output")
    print(result["text"])

    print("2d. Writing to file")
    f = open(strFileNameBase + '.txt', 'w')
    f.write(result["text"])
    f.close()
    
    print("2e. Printing filename")
    print (strFileNameBase+ '.txt')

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
