---
title: "SoundTellFile(3)"
name: "soundtellfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundtellfile/"
description: "SoundTellFile"
---

<h2><b>Name</b></h2>
<p><b>SoundTellFile</b> - return the position of an audio file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundTellFile(sound)
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundTellFile</b> returns the offset (in bytes) of the next byte to be read, relative to the beginning of the audio. It can only be used on files open for reading.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundSeekFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
