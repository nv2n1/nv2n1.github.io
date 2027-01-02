---
title: "AuSoundCreateDataFromBucket(3)"
name: "ausoundcreatedatafrombucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundcreatedatafrombucket/"
description: "AuSoundCreateDataFromBucket"
---

<h2><b>Name</b></h2>
<p><b>AuSoundCreateDataFromBucket</b> - copy the data from a bucket into local memory.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;</code></pre><p>AuPointer AuSoundCreateDataFromBucket(server, bucket, sound, status) AuServer *server; AuBucketID bucket; Sound *sound; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the bucket to get the data from.</dd> 
<dt><i>sound</i></dt> 
<dd>Returns the description of the audio data.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundCreateDataFromBucket</b> reads the audio data from <i>bucket</i> and returns a pointer to data or NULL if there was an error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadBucket</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundCreateFileFromBucket</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
