#-*- coding: utf-8 -*-
#
# AcaDLL.py
# Acapela TTS engine conversion to ctypes
#
# Version 1.1
# 2010-02-22
#

from ctypes import *
import os.path
from logHandler import log
#import ConfigParser


# Utility function to set a bit, shifting 1 right x bits.
def SETBIT(x):
  return 1 << x

# Standard type mapping from C to ctypes  
LONG = c_int
DWORD = c_uint  

BABTTSSAPI4_IBUF_SIZE=8192

# defines a default value
BABTTS_USEDEFAULT=0xffffffff

#
#Speak modes
#
BABTTS_SYNC=0x00000000
BABTTS_ASYNC=0x40000000
BABTTS_TEXT=0x00000000
BABTTS_FILE=0x00000001
BABTTS_TXT_ANSI=0x00000000
BABTTS_TXT_OEM=0x00000002
BABTTS_TXT_UC2=0x00000004
BABTTS_TXT_UTF8=0x00000008
BABTTS_TXT_MACROMAN=0x00000010
BABTTS_TAG_NO=0x00000000
BABTTS_TAG_SAPI=0x00000040
BABTTS_FILE_RAW=0x00008000
BABTTS_FILE_WAV=0x00010000
BABTTS_FILE_AU=0x00020000
BABTTS_FILE_VOX=0x00040000
BABTTS_FILE_AIFF=0x00080000
BABTTS_READ_DEFAULT=0x00000000 
BABTTS_READ_TEXT=0x00400000
BABTTS_READ_WORD=0x00800000 #letter by letter
BABTTS_READ_LETTER=0x01000000 #word by word

#Open mode
BABTTS_USEDEFDICT=0x00000004l

#
# Dialog types
#
# Open a dialog for editing the user lexicon
BABTTS_DLG_LEXICON=0x00000002l
BABTTS_DLG_PROPERTIES=0x00000003l

#
# Wave format accepted by BabTTS
#
# 8 bits linear 
BABTTS_FORMAT_PCM8=0x0000
# 16 bits linear
BABTTS_FORMAT_PCM=0x0001
# A-law
BABTTS_FORMAT_ALAW=0x0006
# Mu-law
BABTTS_FORMAT_MULAW=0x0007
# ADPCM (dialogic)
BABTTS_FORMAT_OKI_ADPCM=0x000A
#}BabTtsFormat;


BABTTS_PAUSE_DEFAULT=0
BABTTS_PAUSE_VERYSHORT=1
BABTTS_PAUSE_SHORT=2
BABTTS_PAUSE_MEDIUM=3
BABTTS_PAUSE_LONG=4
BABTTS_PAUSE_VERYLONG=5

#
# The last known status of engine
#
# Non initialized
BABTTS_STATUS_UNINIT=0x00000000
#  Wait a command
BABTTS_STATUS_IDLE=0x00000001
#  Data are in the queue
BABTTS_STATUS_QUEUED=0x00000002
#  User is working with object
BABTTS_STATUS_PLAYING=0x00000004
#  We are leaving the playing mode
BABTTS_STATUS_UNCLAIM=0x00000008
#  Pause mode
BABTTS_STATUS_PAUSED=0x00000010
#  The object is beeing destructed
BABTTS_STATUS_CLOSING=0x00000020
#  Some data are still in the object
BABTTS_STATUS_PENDING=0x00000040

#
# Dictionaries
#
# Grammatical type of word for the user dictionary
#
BABTTS_WORDTYPE_UNKNOWN=0x00000000      # UNKNOWN
BABTTS_WORDTYPE_NOUN=0x00000001         # NOUN
BABTTS_WORDTYPE_VERB=0x00000002         # VERB
BABTTS_WORDTYPE_ADVERB=0x00000004       # ADVERB
BABTTS_WORDTYPE_ADJECTIVE=0x00000008    # ADJECTIVE
BABTTS_WORDTYPE_PROPERNOUN=0x00000010   # PROPERNOUN
BABTTS_WORDTYPE_PRONOUN=0x00000020      # PRONOUN
BABTTS_WORDTYPE_CONJUNCTION=0x00000040  # CONJUNCTION
BABTTS_WORDTYPE_CARDINAL=0x00000080     # CARDINAL
BABTTS_WORDTYPE_ORDINAL=0x00000100      # ORDINAL
BABTTS_WORDTYPE_DETERMINER=0x00000200   # DETERMINER
BABTTS_WORDTYPE_QUANTIFIER=0x00000400   # QUANTIFIER
BABTTS_WORDTYPE_PUNCTUATION=0x00000800  # PUNCTUATION
BABTTS_WORDTYPE_CONTRACTION=0x00001000  # CONTRACTION
BABTTS_WORDTYPE_INTERJECTION=0x00002000 # INTERJECTION
BABTTS_WORDTYPE_ABBREVIATION=0x00004000 # ABBREVIATION
BABTTS_WORDTYPE_PREPOSITION=0x00008000  # PREPOSITION

#
# Properties of a dictionary
#
#  The dictionary is enabled
BABTTS_DICT_ENABLED=SETBIT(0)
#  User cannot see the content of dictionary
BABTTS_DICT_READ=SETBIT(1)
#  User cannot edit the dictionary
BABTTS_DICT_WRITE=SETBIT(2)
#  Dictionary not enumerated
BABTTS_DICT_SYSTEM=SETBIT(3)
#  Password protected
BABTTS_DICT_PASSWORD=SETBIT(4)
#  Dictionary has been modified
BABTTS_DICT_MODIFIED=SETBIT(5)

# This structure gives information about a dictionary (from the header)
class BABTTSDICTINFO(Structure):
    _fields_ = [
            #  The corresponding filename
            ("szFilename", c_char * 256),
            #  The language for which the dictionary is
            ("szLanguage", c_char * 50),
            #  Internal version for version check.
            ("szVersion", c_char*20),
            #  The number of entries
            ("dwNumEntries", DWORD),
            #  The revision of the dictionary (number of "save" made by user)
            ("dwRevision", DWORD),
            #  time_t equivalent of the creation date 
            ("tCreated", LONG),
            #  time_t equivalent of the last modification date 
            ("tModified", LONG),
            # Indicates if the dictionary can be edited by user
            # @remarks combination of BABTTS_DICTPROPERTIES flag
            ("dwProperties", DWORD),
            #  User Description for the dictionary
            ("szDescription", c_char*256),
            # User Name for the dictionary
            ("szDiconame", c_char * 256)]


# Pointer to a DictInfo structure
LPBABTTSDICTINFO=POINTER(BABTTSDICTINFO)

# A dictionary instance
LPBABTTSDICT=c_void_p

# events associated with Phonemes (bit field)
BABTTS_EVENT_WORD=SETBIT(0)      # The phoneme is a word boundary
BABTTS_EVENT_SENTENCE=SETBIT(1)  # The phoneme is a sentence boundary (generally the first silence)
BABTTS_EVENT_USERMRK=SETBIT(2)   # The phoneme position is synchronized with the SAPI \Mrk=XXXX\ tag (User tag)
BABTTS_EVENT_TEXTBEGIN=SETBIT(3) # First phoneme of a text
BABTTS_EVENT_VOLUME=SETBIT(4)    # Actually not used (Must correspond to the SAPI \VOL=XXX\ tag)
BABTTS_EVENT_TEXTEND=SETBIT(6)   # Last phoneme of a text
BABTTS_EVENT_RESERVED1=SETBIT(24)# Internal
BABTTS_EVENT_PHONE=SETBIT(31)    # This is a phoneme 

# Errors and warnings allowed in Babil
E_BABTTS_SELECTOR_BADVERSION=-27 # Uncompatible seletor data version
E_BABTTS_DICT_BADVERSION=-26 # The dictionary version is too old ... Use the conversion tool
E_BABTTS_LIBNOTINITIALIZED =-25
E_BABTTS_NOTVALIDLICENSE=-24 # The license key is not valid for the requested function
E_BABTTS_NODICT=-23 # No dictionary 
E_BABTTS_NODBA=-22 # A data file is missing
E_BABTTS_NOTIMPLEMENTED=-21 # The function is not yet implemented
E_BABTTS_DICT_NOENTRY=-20 # The user lexicon is empty
E_BABTTS_DICT_READ=-19 # Error reading the lexicon file
E_BABTTS_DICT_WRITE=-18 # Error when attempting to write to the file.
E_BABTTS_DICT_OPEN=-17 # The specified dictionary doesn't exist
E_BABTTS_BADPHO=-16 # An incorrect phoneme was introduced
E_BABTTS_FILEOPEN=-15 # Error when opening a file
E_BABTTS_FILEWRITE=-14 # Error when attempting to write to a file
E_BABTTS_INVALIDTAG=-13 # The inserted tag is invalid (obsolette)
E_BABTTS_NONLP=-12 # The NLP object is invalid/doesn't exist
E_BABTTS_THREADERROR=-11 # Error when attempting to start a new thread
E_BABTTS_NOTVALIDPARAMETER=-10 # A parameter/argument is not valid
E_BABTTS_NOREGISTRY=-9 # The required registry keys are not valid / do not exist 
E_BABTTS_REGISTRYERROR=-8 # Bad information in the registry
E_BABTTS_PROCESSERROR=-7 # "Generic"/unhandled error	
E_BABTTS_WAVEOUTNOTFREE=-6 # Can't open the output device 
E_BABTTS_WAVEOUTWRITE=-5 # Can't write to the output device
E_BABTTS_SPEAKERROR=-4 # Error while Speaking or processing text
E_BABTTS_ISPLAYING=-3 # Already in play mode or currently processing text (obsolete)
E_BABTTS_MEMFREE=-2 # Problem when freeing memory
E_BABTTS_NOMEM=-1 # No memory for allocation
E_BABTTS_NOERROR=0 # No error
W_BABTTS_NOTPROCESSED=1 # The processing was not done
W_BABTTS_NOTFULLYPROCESSED=2 # The processing was not fully processed. Need to call the function one more time to complete the process.
W_BABTTS_NOMOREDATA=3


#/*
#BABTTS_READ_SENTENCE=0
#BABTTS_READ_WORD=1
#BABTTS_READ_LETTER=2
#*/

# Parameters
BABTTS_PARAM_VOICE=1
BABTTS_PARAM_PITCH=2
BABTTS_PARAM_SPEED=3
BABTTS_PARAM_WAVEFORMAT=4
BABTTS_PARAM_VOLUME=5
BABTTS_PARAM_MAXPITCH=9
BABTTS_PARAM_MINPITCH=10
BABTTS_PARAM_VOLUMERATIO=11
BABTTS_PARAM_CBINSTANCE=12
BABTTS_PARAM_LEADINGSILENCE=13
BABTTS_PARAM_TRAILINGSILENCE=15
BABTTS_PARAM_DEVICE=16
BABTTS_PARAM_MSGMASK=17
BABTTS_PARAM_READINGMODE=18
BABTTS_PARAM_PAUSEPUNCT=19
BABTTS_PARAM_PAUSESEMICOLON=20
BABTTS_PARAM_PAUSECOMMA=21
BABTTS_PARAM_PAUSEBRACKET=22
BABTTS_PARAM_PAUSESPELL=23
BABTTS_PARAM_USEFILTER=24
BABTTS_PARAM_FILTERVALUE1=25
BABTTS_PARAM_FILTERVALUE2=26
BABTTS_PARAM_FILTERVALUE3=27
BABTTS_PARAM_FILTERVALUE4=28
BABTTS_PARAM_VOCALTRACT=29
BABTTS_PARAM_PROMPTMANFILE=30
BABTTS_PARAM_LASTPARAM=BABTTS_PARAM_PROMPTMANFILE

#
# Wnd messages
#
BABTTS_MSG_SPEAK=(0x2000)
BABTTS_MSG_END=(0x2001)
BABTTS_MSG_PAUSE=(0x2002)
BABTTS_MSG_RESUME=(0x2003)
BABTTS_MSG_TEXTBEGIN=(0x2008)
BABTTS_MSG_TEXTEND=(0x2009)
BABTTS_MSG_WORD=(0x2004)
BABTTS_MSG_SENTENCE=(0x2005)
BABTTS_MSG_PHONE=(0x2006)
BABTTS_MSG_USERMRK=(0x2007)


# Defines the type of typical use for this speechfont 
#  The speechfont is global for all user
BABTTS_TYPE_GLOBAL=0
#  The speechfont is specific for this user
BABTTS_TYPE_USER=1


# Defines the synthesizer technology used
#  Babil 4.x SpeechFont 
BABTTS_SYNTH_BABIL=0
#  BrightSpeech 1.x SpeechFont
BABTTS_SYNTH_BRIGHT=1
BABTTS_SYNTH_BRIGHTSPEECH=BABTTS_SYNTH_BRIGHT
BABTTS_SYNTH_SELECTOR=2
BABTTS_SYNTH_UNKNOWN=0xFFFFFFFF

# Defines possible sampling rate of the speechfont
#  6 kHz (reserved)
BABTTS_SAMP_6KHZ=6
#  8 kHz (for telephony)
BABTTS_SAMP_8KHZ=8
#  11 kHz (for telephony)
BABTTS_SAMP_11KHZ=11
#  16 kHz (for multimedia)
BABTTS_SAMP_16KHZ=16
#  22 kHz (for multimedia)
BABTTS_SAMP_22KHZ=22
#  32 kHz (reserved)
BABTTS_SAMP_32KHZ=32
#  44 kHz (reserved)
BABTTS_SAMP_44KHZ=44
# unknown
BABTTS_SAMP_UNKNOWN=0xFFFFFFFF

# Gender of the spechfont
#  No information
BABTTS_GENDER_NEUTRAL=0
#  Female
BABTTS_GENDER_FEMALE=1                 
#  Male
BABTTS_GENDER_MALE=2

# Information about the age of the speechfont
BABTTS_BABY=1
BABTTS_TODDLER=3
BABTTS_CHILD=6
BABTTS_ADOLESCENT=14
BABTTS_ADULT=30
BABTTS_ELDERLY=70

# A structured information about SpeechFonts 
class BABTTSINFO(Structure):
    _fields_ = [
                #  The name of the SpeechFont
                ("szName",c_char * 32),
                #  The name of the speaker
                ("szSpeaker", c_char * 32),
                #  The Language
                ("szLanguage",c_char * 32),
                #  The Version of the Engine (Major, Minor, reserved)
                ("szVersion",c_char * 32),
                #  The sampling rate
                ("Freq",c_int),
                #  User or Global   
                ("Type",c_int),
                #  The synthesizer used
                ("Synth", c_int),
                #  The Gender of the speechfont 
                ("Gender", c_int),
                #  The age of the speechfont
                ("Age", c_int)
                ]

LIC_TYPE_NONE=0
LIC_TYPE_SOFT=1
LIC_TYPE_DONGLE=2
LIC_TYPE_BUNDLING=3
LIC_TYPE_BUNDLING2=4
#LIC_TYPE_BUNDLINGFULL=4//no limit
#LIC_TYPE_SERVER=5
LIC_TYPE_USB=6


LIC_RIGHT_NOLIC=1
LIC_RIGHT_COM=2
LIC_RIGHT_EVAL=4
LIC_RIGHT_UNAVAILABLE=64

LIC_FEAT_SAPI4=1
LIC_FEAT_SAPI5=2
LIC_FEAT_REALTIME=4
LIC_FEAT_BUFFER=8
#	//LIC_FEAT_ENUM=16
LIC_FEAT_PHONETIC=32
#	LIC_FEAT_NETWORK=64

class BABTTSLICINFO(Structure):
    _fields_ = [
                #  The Type of license (commercial, eval, demo)
                ("Right", c_int),
                #  The Type of protection (software, dongle, bundling)
                ("Type",c_int),
                #  The Max number of channels allowed
                ("dwMaxChannels",DWORD),
                #  The Actual number of channels
                ("dwCurrentChannels", DWORD),
                #  Allowed features (see LicFeatures enum)
                ("dwFeatures", LONG),
                # Remaining Days
                ("dwRemainingDays", LONG)
               ]

BABTTS_CB_NONE=0x00000000l
BABTTS_CB_WINDOW=0x00000001l		#   callback  HWND 
BABTTS_CB_FUNCTION=0x00000002l		#  callback  function


# stucture sent when sentence/word
class BABTTSUNITINFO(Structure):
    _fields_ = [
                	("dwPos", DWORD),
                	("dwLength", DWORD),
                	("dwTimeStamp", DWORD),
                	("dwDuration", DWORD)
                ]


# This structure describes mouth position (similart as the SAPI MOUTH struct)
class BABTTSMOUTH(Structure):
    _fields_ = [
                ("bMouthHeight", c_ubyte),# Height of the mouth or lips. This is a linear range from 0xFF for the maximum possible height for the mouth to 0x00 for the minimum height (that is, the mouth or lips are closed).
                ("bMouthWidth", c_ubyte), # Width of the mouth or lips. This is a linear range from 0xFF for the maximum possible width for the face to 0x00 for the minimum width (that is, the mouth or lips are puckered).
                ("bMouthUpturn", c_ubyte),# Extent to which the mouth turns up at the corners (that is, how much it smiles). This is a linear range from 0xFF for the maximum upturn (that is, the mouth is fully smiling) to 0x00 if the corners of the mouth turn down. If this member is 0x80, the mouth is neutral.
                ("bJawOpen", c_ubyte),    # Angle to which the jaw is open. This is a linear range from 0xFF for completely open to 0x00 for completely closed.
                ("bTeethUpperVisible", c_ubyte), # Extent to which the upper teeth are visible. This is a linear range from 0xFF for the maximum extent (that is, the upper teeth and gums are completely exposed) to 0x00 for the minimum (the upper teeth are completely hidden). If this member is 0x80, only the teeth are visible.
                ("bTeethLowerVisible", c_ubyte), # Extent to which the lower teeth are visible. This is a linear range from 0xFF for the maximum extent (that is, the lower teeth and gums are completely exposed) to 0x00 for the minimum (the lower teeth are completely hidden.) If this member is 0x80, only the teeth are visible.
                ("bTonguePosn", c_ubyte), # Tongue position. This a linear range from 0xFF if the tongue is against the upper teeth, to 0x00 if it is relaxed. If this member is 0x80, the tongue is visible.
                ("bLipTension", c_ubyte)  # Lip tension. This is a linear range from 0xFF if the lips are very tense to 0x00 if they are completely relaxed.
               ]

def simple_ini_parser(filename, section, item):
  f = open(filename,"r")
  s = False
  section = "[%s]" % section
  for l in f.readlines():
      if l.startswith("["):
        if l.strip() == section:
            s = True
      else:
        try:
          k,v = l.split("=")
          if k.strip() == item and s == True:
              f.close()
              return v.strip()
        except:
          pass
  f.close()
  return None
        
        

# Loads the AcaTTS DLL, returning a handle to it
def get_library():
  #config = ConfigParser.RawConfigParser()
  #config.read('AcaTTS.ini')
  #driver_dll = config.get("Driver","DLL")  
  driver_dll = simple_ini_parser("userConfig\\synthDrivers\\AcaTTS.ini", "Driver", "DLL")  
  log.info("AcaDLL: loading dll from: %s" % driver_dll)
  return windll.LoadLibrary(driver_dll)

# Generates a modifiable buffer
def get_buffer(size):    
  return create_string_buffer("\0"*size)

#
# Test
#
#print simple_ini_parser("AcaTTS.ini", "Driver" , "DLL")