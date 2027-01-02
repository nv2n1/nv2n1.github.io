---
title: "AuGetScratchFlowFromBucket(3)"
name: "augetscratchflowfrombucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetscratchflowfrombucket/"
description: "AuGetScratchFlowFromBucket"
---

<h2><b>Name</b></h2>
<p><b>AuGetScratchFlowFromBucket</b> - use a scratch flow to create an import from a bucket.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuFlowID AuGetScratchFlowFromBucket(server, bucket, export, status) AuServer *server; AuBucketID bucket; int *export; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the ID of the bucket to use.</dd> 
<dt><i>import</i></dt> 
<dd>Returns the index of the ExportClient element.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetScratchFlowFromBucket</b> uses a scratch flow to create an import from <i>bucket</i> and returns the flow ID or AuNone<i> if there was an error.</i></p> <h2><b>Errors</b></h2>
<p><b>AuBadAlloc</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCreateFlow</b>, <b>AuGetScratchFlow</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
