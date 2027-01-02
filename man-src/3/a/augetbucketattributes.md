---
title: "AuGetBucketAttributes(3)"
name: "augetbucketattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetbucketattributes/"
description: "AuGetBucketAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuGetBucketAttributes</b> - get bucket attributes</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuBucketAttributes *AuGetBucketAttributes(server, bucket, status) AuServer *server; AuBucketID bucket; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the ID of the bucket.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetBucketAttributes</b> returns the current attributes for the specified bucket, or NULL if there was an error. Use <b>AuFreeBucketAttributes</b> to free this structure when no longer needed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadBucket</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuSetBucketAttributes</b>, <b>AuListBuckets</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
