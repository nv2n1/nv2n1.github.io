---
title: "AuSetBucketAttributes(3)"
name: "ausetbucketattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ausetbucketattributes/"
description: "AuSetBucketAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuSetBucketAttributes</b> - set bucket attributes</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuSetBucketAttributes(server, bucket, valuemask, attributes, status) AuServer *server; AuBucketID bucket; AuMask valuemask; AuBucketAttributes *attributes; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the audio bucket.</dd> 
<dt><i>valuemask</i></dt> 
<dd>Specifies which bucket attributes are defined in the attributes argument. This must be a bitwise inclusive OR of one or more of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCommonFormatMask</b>, <b>AuCommonNumTracksMask</b>, <b>AuCommonAccessMask</b>, <b>AuCommonDescriptionMask</b>, <b>AuCompBucketSampleRateMask</b>, or <b>AuCompBucketSamplesMask</b>.</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure from which the values (as specified by the value mask) are to be taken.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuSetBucketAttributes</b> sets the attributes of <i>bucket</i> using only those values in <i>attributes</i> specified by <i>valuemask</i>.</p> <h2>BUGS</h2>
<p>This is not implemented in the server. Expect an <b>AuBadImplementation</b> error if used in a client application.</p> <h2><b>Errors</b></h2>
<p><b>AuBadImplementation</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetBucketAttributes</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
