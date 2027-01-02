---
title: "AuGetScratchFlowToBucket(3)"
name: "augetscratchflowtobucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-augetscratchflowtobucket/"
description: "AuGetScratchFlowToBucket"
---

<h2><b>Name</b></h2>
<p><b>AuGetScratchFlowToBucket</b> - use a scratch flow to create an export to a bucket.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuFlowID AuGetScratchFlowToBucket(server, bucket, import, status) AuServer *server; AuBucketID bucket; int *import; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the ID of the bucket to use.</dd> 
<dt><i>import</i></dt> 
<dd>Returns the index of the ImportClient element.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuGetScratchFlowToBucket</b> uses a scratch flow to create an export to <i>bucket</i>.</p> <h2><b>Errors</b></h2>
<p><b>AuBadAlloc</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuCreateFlow</b>, <b>AuGetScratchFlow</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
