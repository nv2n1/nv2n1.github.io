---
title: "AuCreateBucket(3)"
name: "aucreatebucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aucreatebucket/"
description: "AuCreateBucket"
---

<h2><b>Name</b></h2>
<p><b>AuCreateBucket</b> - create a bucket</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>AuBucketID AuCreateBucket(server, format, tracks, access, sample_rate, nsamples, description, status) AuServer *server; AuUint32 format; AuUint32 tracks; AuUint32 access; AuUint32 sample_rate; AuUint32 num_samples; AuString *description; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies the data format of the audio data. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>tracks</i></dt> 
<dd>Specifies the number of tracks of the audio data.</dd> 
<dt><i>access</i></dt> 
<dd>Specifies the types of operations permitted on this bucket. This must be a bitwise inclusive OR of zero or more of these constants: <b>AuAccessImportMask</b>, <b>AuAccessExportMask</b>, <b>AuAccessDestroyMask</b>, and <b>AuAccessListMask</b>.</dd> 
<dt><i>sample_rate</i></dt> 
<dd>Specifies the sample rate of the audio data.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples the bucket will contain.</dd> 
<dt><i>description</i></dt> 
<dd>Specifies a textual description of the bucket. This may be NULL.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuCreateBucket</b> creates a bucket with the specified attributes, and returns the bucket ID, or <b>AuNone</b> if there was an error. The initial contents of the bucket are undefined.</p> <h2><b>Errors</b></h2>
<p><b>AuBadValue</b>, <b>AuBadLength</b>, <b>AuBadAlloc</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuDestroyBucket</b>, <b>AuSetBucketAttributes</b>, <b>AuListBuckets</b>, <b>AuFreeBucketAttributes</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
