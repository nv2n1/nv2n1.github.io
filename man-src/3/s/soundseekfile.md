---
title: "SoundSeekFile(3)"
name: "soundseekfile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundseekfile/"
description: "SoundSeekFile"
---

<h2><b>Name</b></h2>
<p><b>SoundSeekFile</b> - seek to a position in an audio file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int SoundSeekFile(n, sound)
int n;
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>n</i></dt> 
<dd>Specifies the offset (in bytes), relative to the beginning of the audio.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundSeekFile</b> sets the position of the next read to a specific offset. It can only be used on files open for reading.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundTellFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
