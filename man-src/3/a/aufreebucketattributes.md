---
title: "AuFreeBucketAttributes(3)"
name: "aufreebucketattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufreebucketattributes/"
description: "AuFreeBucketAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuFreeBucketAttributes</b> - free memory used by lists of bucket attributes</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
void AuFreeBucketAttributes(server, nattributes, attributes)
AuServer *server;
int nattributes;
AuBucketAttributes *attributes;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>nattributes</i></dt> 
<dd>Specifies the number of bucket attributes to free.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies a single bucket attribute structure returned by <b>AuGetBucketAttributes</b> or a list of bucket attributes returned by <b>AuListBuckets</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuFreeBucketAttributes</b> frees the memory allocated by <b>AuGetBucketAttributes</b> or <b>AuListBuckets</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
