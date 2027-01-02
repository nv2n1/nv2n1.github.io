---
title: "SoundRewindFile(3)"
name: "soundrewindfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundrewindfile/"
description: "SoundRewindFile"
---

<h2><b>Name</b></h2>
<p><b>SoundRewindFile</b> - rewind an audio file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundRewindFile(sound)
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundRewindFile</b> resets the position of read/write of the audio file to the beginning.</p> <h2><b>See</b> <b>Also</b></h2>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
