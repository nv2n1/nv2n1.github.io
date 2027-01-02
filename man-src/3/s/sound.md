---
title: "Sound(3)"
name: "sound"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sound/"
description: "Sound"
---

<h2><b>Name</b></h2>
<p><b>Sound</b> - audio file description.</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt; <br/> #include &lt;audio/sound.h&gt;</p>
<p>typedef struct <br/> { <br/> . . . <br/> }<b>SoundRec</b>, *<b>Sound</b>;</p> <h2><b>Members</b></h2>
<p>Do not dereference the members of the <b>SoundRec</b> structure directly. Instead use the access macros.</p>
<p><i>sound</i> is a <b>Sound</b>, a pointer to a <b>SoundRec</b> structure.</p>
<dl> 
<dt><b>SoundFileFormat</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the int value giving the format of the sound file.</dd> 
<dt><b>SoundFileFormatString</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the string description of the format of the sound file.</dd> 
<dt><b>SoundDataFormat</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the int value giving the data format of the sound file.</dd> 
<dt><b>SoundDataFormatString</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the string description of the data format of the sound file.</dd> 
<dt><b>SoundNumTracks</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the int value giving the number of tracks in the audio data in the sound file.</dd> 
<dt><b>SoundSampleRate</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the int value giving the samples rate of the audio data in the sound file.</dd> 
<dt><b>SoundNumSamples</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the int value giving the total number of samples.</dd> 
<dt><b>SoundComment</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Accesses the string comment.</dd> 
<dt><b>SoundBytesPerSample</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Returns the bytes per sample of audio data.</dd> 
<dt><b>SoundNumBytes</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Returns the total number of bytes of audio data in the sound file.</dd> 
<dt><b>SoundValidateDataFormat</b><b>(</b><i>sound</i><b>)</b></dt> 
<dd>Returns true if the sound file format is a valid format.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>SoundRec</b> structure describes an audio file.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundCloseFile</b>, <b>SoundCreate</b>, <b>SoundFlushFile</b>, <b>SoundOpenFileForReading</b>, <b>SoundOpenFileWriting</b>, <b>SoundReadFile</b>, <b>SoundRewindFile</b>, <b>SoundSeekFile</b>, <b>SoundTellFile</b>, <b>SoundWriteFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
