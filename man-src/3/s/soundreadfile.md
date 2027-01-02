---
title: "SoundReadFile(3)"
name: "soundreadfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundreadfile/"
description: "SoundReadFile"
---

<h2><b>Name</b></h2>
<p><b>SoundReadFile</b> - read audio data from an audio file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundReadFile(buffer, num_bytes, sound)
char *buffer;
int num_bytes;
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>buffer</i></dt> 
<dd>Specifies where the data should be read into.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the length of the data to read.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundReadFile</b> reads <i>num_bytes</i> into <i>buffer</i> from the audio file described by <i>sound</i>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundOpenFileForReading</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
