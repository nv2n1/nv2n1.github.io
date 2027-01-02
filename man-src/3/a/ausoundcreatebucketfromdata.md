---
title: "AuSoundCreateBucketFromData(3)"
name: "ausoundcreatebucketfromdata"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausoundcreatebucketfromdata/"
description: "AuSoundCreateBucketFromData"
---

<h2><b>Name</b></h2>
<p><b>AuSoundCreateBucketFromData</b> - create a bucket and initialize its contents.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
#include &lt;audio/soundlib.h&gt;</code></pre><p>AuBucketID AuSoundCreateBucketFromData(server, sound, data, access, attributes, status) AuServer *server; Sound sound; AuPointer data; AuUint32 access; AuBucketAttributes **attributes; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>sound</i></dt> 
<dd>Specifies the audio data description.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the audio data for the bucket.</dd> 
<dt><i>access</i></dt> 
<dd>Specifies the access restrictions the bucket should have.</dd> 
<dt><i>attributes</i></dt> 
<dd>If non-NULL, returns the attributes of the created bucket.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSoundCreateBucketFromData</b> creates a bucket, initializing the contents with the audio data from <i>data</i>, and returns the bucket ID or <b>AuNone</b> if there was error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadValue</b>, <b>AuBadLength</b>, <b>AuBadAlloc</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSoundCreateBucketFromFile</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
