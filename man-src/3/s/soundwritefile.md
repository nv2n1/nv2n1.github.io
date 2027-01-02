---
title: "SoundWriteFile(3)"
name: "soundwritefile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundwritefile/"
description: "SoundWriteFile"
---

<h2><b>Name</b></h2>
<p><b>SoundWriteFile</b> - write audio data to an audio file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundWriteFile(buffer, num_bytes, sound)
char *buffer;
int num_bytes;
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>buffer</i></dt> 
<dd>Specifies where the data should be written from.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the length of the data.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundWriteFile</b> writes <i>num_bytes</i> from <i>buffer</i> to the audio file described by <i>sound</i> and returns the number of bytes written.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundOpenFileForWriting</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
