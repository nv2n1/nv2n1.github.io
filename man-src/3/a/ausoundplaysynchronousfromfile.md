---
title: "AuSoundPlaySynchronousFromFile(3)"
name: "ausoundplaysynchronousfromfile"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundplaysynchronousfromfile/"
description: "AuSoundPlaySynchronousFromFile"
---

<h2><b>Name</b></h2>
<p><b>AuSoundPlaySynchronousFromFile</b> - play a file.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;
AuBool AuSoundPlaySynchronousFromFile(server, filename, volume)
AuServer *server;
char *filename;
int volume;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>filename</i></dt> 
<dd>Specifies the name of the audio data file.</dd> 
<dt><i>volume</i></dt> 
<dd>Specifies the volume level.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundPlaySynchronousFromFile</b> plays <i>filename</i> and returns <b>AuTrue</b> when done or <b>AuFalse</b> if there was an error.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundPlay</b>, <b>AuSoundPlayFromBucket</b>, <b>AuSoundPlayFromData</b>, <b>AuSoundPlayFromFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
