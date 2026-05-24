#synthDrivers/_AcaTTS.py
#A part of NonVisual Desktop Access (NVDA)
#This file is covered by the GNU General Public License.
#See the file COPYING for more details.
#Copyright (C) 2011 Gianluca Casalino <gianluca@spazioausili.net>

from collections import OrderedDict
from synthDriverHandler import SynthDriver,VoiceInfo
import traceback
import ctypes
from logHandler import log
import speech
import _AcaDLL
from collections import OrderedDict

lastIndex = None

#callback definition
callbackType =ctypes.WINFUNCTYPE(None,ctypes.c_int, _AcaDLL.DWORD, ctypes.POINTER(_AcaDLL.DWORD), _AcaDLL.DWORD)

@callbackType
def callback(babtts, msg, dwCallbackInstance, dwMsgInfo):
  global lastIndex
  if msg == _AcaDLL.BABTTS_MSG_USERMRK: 
   lastIndex = dwMsgInfo

class SynthDriver(SynthDriver):
  """Acapela TTS Driver.
  """
  # Driver name 
  name="AcaTTS"
  # Driver description
  description=_("PortableTts Driver by ahmedstar")
  # This class attributes are used by NVDA to inform driver capabilities.

  supportedSettings=(SynthDriver.VoiceSetting(), SynthDriver.RateSetting(),SynthDriver.VolumeSetting())

  @classmethod
  def check(cls):
    return True
  
   # Driver initialization
  # * Loads the AcaDLL
  # * Initializes the engine
  
  def __init__(self):
    self.AcaTTS = _AcaDLL.get_library()
    self.AcaTTS.BabTTS_Init()
    self.babtts = None
    self.voiceList = None
    self.loadAvailableVoices()
    self.actualVoice = u"0"

  # Method used to speak a text parameter using the actual voice.
  
  def speakText(self,text,index=None):
	#log.debugWarning("SpeakText")
	self.AcaTTS.BabTTS_Speak(self.babtts, text, 
                                     _AcaDLL.BABTTS_TEXT + 
                                     _AcaDLL.BABTTS_ASYNC + 
                                     _AcaDLL.BABTTS_TXT_UC2)

  def speak(self,speechSequence):
   #log.debugWarning("Speak")
   textList = []
   for item in speechSequence:
    if isinstance(item,basestring):
     s=unicode(item)
     textList.append(s)
    elif isinstance(item,speech.IndexCommand):
     textList.append("\\mrk=%d\\"%item.index)
   text = "".join(textList)
   self.AcaTTS.BabTTS_Speak(self.babtts, text, 
                     _AcaDLL.BABTTS_TEXT + 
                                      _AcaDLL.BABTTS_ASYNC + 
                                      _AcaDLL.BABTTS_TXT_UC2 +_AcaDLL.BABTTS_TAG_SAPI)



  def _get_lastIndex(self):
    global lastIndex
    return lastIndex
  
  # Interrupts the text being spoken.
  def cancel(self):
    self.AcaTTS.BabTTS_Reset(self.babtts)  

  # Pauses the text being spoken.
  def pause(self, switch):
    if switch:
        self.AcaTTS.BabTTS_Pause(self.babtts)
    else:
        self.AcaTTS.BabTTS_Resume(self.babtts) 
                                            
  # Object clean up sequence
  #                              
  def terminate(self):
    self.AcaTTS.BabTTS_Close(self.babtts)
    self.AcaTTS.BabTTS_Uninit()
    del self.AcaTTS   


  # Method used to get a list of available voices.
  # It caches the voice list on voiceList
  #
  def loadAvailableVoices(self):
    #log.info("AcaTTS: Loading voice list")
    self.voiceList = OrderedDict()
    self.nVoices = self.AcaTTS.BabTTS_GetNumVoices()    
    for x in range(self.nVoices):
        buff = _AcaDLL.get_buffer(50)
        self.AcaTTS.BabTTS_EnumVoices(x, buff)
        #log.warning(" %d %s %s"% (x, buff.value, type(buff.value)))
        self.voiceList[buff.value] = VoiceInfo(buff.value, buff.value)

  #
  # Enumerates available voices with ID and Name in a VoiceInfo structure.
  #         
  def _getAvailableVoices(self):
    if self.voiceList == None:
          self.loadAvailableVoices()    
    return self.voiceList  

  



          

  # Returns the actual voice
  def _get_voice(self):
    return self.actualVoice

  # Changes the actual voice
  def _set_voice(self, value):
    #log.info("Voice index is %s" % (value))
    #if type(value) != unicode:
        #value = unicode(value) 
    #voice = self.getVoiceInfoByID(value)
    if value in self.voiceList:
        #log.info("Setting voice")
        self.actualVoice=value
        voiceName = self.voiceList[value].name
    else:
        #log.info("Setting default voice index")
        availableIndices = self.voiceList.keys()
        firstIndex = availableIndices[0]
        self.actualVoice=firstIndex
        voiceName = self.voiceList[firstIndex].name
    if self.babtts:
        self.AcaTTS.BabTTS_Close(self.babtts)            
    self.babtts = self.AcaTTS.BabTTS_Create()
    self.AcaTTS.BabTTS_Open(self.babtts, voiceName, _AcaDLL.BABTTS_USEDEFDICT)    
    self._get_voice()
    self.AcaTTS.BabTTS_SetCallback(self.babtts, callback, _AcaDLL.BABTTS_CB_FUNCTION)

    
  # Gets actual voice volume in %
  def _get_volume(self):
    volume = _AcaDLL.DWORD(0)
    self.AcaTTS.BabTTS_GetSettings(self.babtts, _AcaDLL.BABTTS_PARAM_VOLUMERATIO, ctypes.pointer(volume))    
    return self._paramToPercent(volume.value,0,150)

  # Sets actual voice volume in %
  def _set_volume(self, value):
    volume = _AcaDLL.DWORD(self._percentToParam(value,0,150))
    self.AcaTTS.BabTTS_SetSettings(self.babtts, _AcaDLL.BABTTS_PARAM_VOLUMERATIO, volume)

  # Gets actual voice rate in %
  def _get_rate(self):
    rate = _AcaDLL.DWORD(0)
    self.AcaTTS.BabTTS_GetSettings(self.babtts, _AcaDLL.BABTTS_PARAM_SPEED, ctypes.pointer(rate))
    return self._paramToPercent(rate.value,30,300)

  # Sets actual voice rate in %
  def _set_rate(self, value):
    rate = _AcaDLL.DWORD(self._percentToParam(value,30,300))
    self.AcaTTS.BabTTS_SetSettings(self.babtts, _AcaDLL.BABTTS_PARAM_SPEED, rate)
  
#
  # Gets actual voice pitch in %
  #
  def _get_pitch(self):
    pitch = _AcaDLL.DWORD(0)
    self.AcaTTS.BabTTS_GetSettings(self.babtts, _AcaDLL.BABTTS_PARAM_PITCH, ctypes.pointer(pitch))
    return get_porcent(30,500, pitch.value)

  #
  # Sets actual voice pitch in %
  #  
  def _set_pitch(self, value):
    pitch = _AcaDLL.DWORD(get_range(30,500, value))
    self.AcaTTS.BabTTS_SetSettings(self.babtts, _AcaDLL.BABTTS_PARAM_PITCH, pitch)
    
    