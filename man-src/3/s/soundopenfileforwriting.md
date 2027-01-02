---
title: "SoundOpenFileForWriting(3)"
name: "soundopenfileforwriting"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soundopenfileforwriting/"
description: "SoundOpenFileForWriting"
---

<h2><b>Name</b></h2>
<p><b>SoundOpenFileForWriting</b> - open an audio file for writing.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
Sound SoundOpenFileForWriting(filename, sound)
char *filename;
Sound sound;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>filename</i></dt> 
<dd>Specifies the name of the file.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio file description.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>SoundOpenFileForWriting</b> opens <i>filename</i> for writing and returns <i>sound</i> or NULL if there was an error.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>SoundWriteFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
