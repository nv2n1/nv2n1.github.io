---
title: "AuDestroyBucket(3)"
name: "audestroybucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audestroybucket/"
description: "AuDestroyBucket"
---

<h2><b>Name</b></h2>
<p><b>AuDestroyBucket</b> - destroy bucket</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuDestroyBucket(server, bucket, status) AuServer *server; AuBucketID bucket; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the ID of the bucket to be destroyed.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuDestroyBucket</b> destroys the specified bucket, releasing the resources used by the bucket. If the bucket is currently in use, the resources will not be released until the bucket is nolonger in use.</p> <h2><b>Errors</b></h2>
<p><b>AuBadBucket</b>, <b>AuBadAccess</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCreateBucket</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
