---
title: "AuListBuckets(3)"
name: "aulistbuckets"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aulistbuckets/"
description: "AuListBuckets"
---

<h2><b>Name</b></h2>
<p><b>AuListBuckets</b> - list buckets</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuBucketAttributes *AuListBuckets(server, valuemask, attributes, nbuckets, status) AuServer *server; AuMask valuemask; AuBucketAttributes *attributes; int *nbuckets; /* RETURN */ AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>valuemask</i></dt> 
<dd>Specifies which bucket attributes are defined in <i>attributes</i>. This must be a bitwise inclusive OR of zero or more of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCommonFormatMask</b>, <b>AuCommonNumTracksMask</b>, <b>AuCommonAccessMask</b>, <b>AuCommonDescriptionMask</b>, <b>AuCompBucketSampleRateMask</b>, or <b>AuCompBucketNumSamplesMask</b>. If valuemask is zero, the attributes are ignored and are not referenced.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure from which the values (as specified by the value mask) are to be taken.</dd> 
<dt><i>nbuckets</i></dt> 
<dd>Returns the number of buckets in the returned list.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuListBuckets</b> returns a list of buckets whose attributes match those values in <i>attributes</i> specified by <i>valuemask</i>, or NULL, with <i>nbuckets</i> set to 0, if there was an error. Use <b>AuFreeBucketAttributes</b> to free the list when its nolonger needed.</p> <h2><b>Errors</b></h2>
<p><b>AuBadLength</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetBucketAttributes</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
