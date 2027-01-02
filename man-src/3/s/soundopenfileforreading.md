---
title: "SoundOpenFileForReading(3)"
name: "soundopenfileforreading"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundopenfileforreading/"
description: "SoundOpenFileForReading"
---

<h2><b>Name</b></h2>
<p><b>SoundOpenFileForReading</b> - open an audio file for reading.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
Sound SoundOpenFileForReading(filename)
char *filename;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>filename</i></dt> 
<dd>Specifies the name of the audio file to open.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundOpenFileForReading</b> opens <i>filename</i> for reading and returns a <b>Sound</b>, a pointer to the <b>SoundRec</b> structure describing the file or NULL if there was an error.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundReadFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
