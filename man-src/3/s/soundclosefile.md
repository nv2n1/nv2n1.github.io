---
title: "SoundCloseFile(3)"
name: "soundclosefile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundclosefile/"
description: "SoundCloseFile"
---

<h2><b>Name</b></h2>
<p><b>SoundCloseFile</b> - close an audio file description.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundCloseFile(sound)
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundCloseFile</b> closes the audio file described by <i>sound</i> and returns 0 if successfull or -1 if there was an error. Any unwritten data is written and the storage associated with <i>sound</i> is deallocated.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundOpenFileForReading</b>, <b>SoundOpenFileForWriting</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
