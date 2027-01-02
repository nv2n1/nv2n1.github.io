---
title: "SoundCreate(3)"
name: "soundcreate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundcreate/"
description: "SoundCreate"
---

<h2><b>Name</b></h2>
<p><b>SoundCreate</b> - create a description of an audio file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
Sound SoundCreate(file_format, data_format, num_tracks, sample_rate, num_samples, comment)
int file_format;
int data_format;
int num_tracks;
int sample_rate;
int num_samples;
char *comment;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>file_format</i></dt> 
<dd>Specifies the format of the audio file. Currently, the following file formats are supported: <b>SoundFileFormatSnd</b>, <b>SoundFileFormatVoc</b>, <b>SoundFileFormatWave</b>, <b>SoundFileFormatAiff</b>, and <b>SoundFileFormatSvx</b>.</dd> 
<dt><i>data_format</i></dt> 
<dd>Specifies the format of the audio data. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>num_tracks</i></dt> 
<dd>Specifies the number of tracks in the audio data.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the audio data.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples in the audio data.</dd> 
<dt><i>comment</i></dt> 

</dl> <h2><b>Description</b></h2>
<p><b>SoundCreate</b> creates a <b>SoundRec</b> structure, initializes it with the specified values and returns a <b>Sound</b> (a pointer to the <b>SoundRec</b> structure) or NULL if there was an error.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundCloseFile</b>, <b>SoundOpenFileForReading</b>, <b>SoundOpenFileWriting</b>,</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
