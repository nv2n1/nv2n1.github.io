---
title: "AuBucketAttributes(3)"
name: "aubucketattributes"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aubucketattributes/"
description: "AuBucketAttributes"
---

<h2><b>Name</b></h2>
<p><b>AuBucketAttributes</b> - bucket attributes structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef struct _AuBucketAttributes <br/> { <br/> . . . <br/> }<b>AuBucketAttributes</b>;</p> <h2><b>Members</b></h2>
<p>Do not dereference the members of the <b>AuBucketAttributes</b> structure directly. Instead use the access macros.</p>
<p><i>ba</i> is a pointer to a <b>AuBucketAttributes</b> structure.</p>
<dl> 
<dt><b>AuBucketValueMask</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating which attributes are present. This is a bitwise inclusive OR of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCompCommonFormatMask</b>, <b>AuCompCommonNumTracksMask</b>, <b>AuCompCommonAccessMask</b>, <b>AuCompCommonDescriptionMask</b>, <b>AuCompBucketSampleRateMask</b>, and <b>AuCompBucketNumSamplesMask</b>.</dd> 
<dt><b>AuBucketChangableMask</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating which of the attributes can be changed. This is a bitwise inclusive OR of these constants: <b>AuCompCommonIDMask</b>, <b>AuCompCommonKindMask</b>, <b>AuCompCommonUseMask</b>, <b>AuCompCommonFormatMask</b>, <b>AuCompCommonNumTracksMask</b>, <b>AuCompCommonAccessMask</b>, <b>AuCompCommonDescriptionMask</b>, <b>AuCompBucketSampleRateMask</b>, and <b>AuCompBucketNumSamplesMask</b>.</dd> 
<dt><b>AuBucketIdentifier</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuBucketID</b> ID of the bucket.</dd> 
<dt><b>AuBucketKind</b>(<i>ba</i>)</dt> 
<dd>Accesses the int value indicating the kind of component. Buckets will always be <b>AuComponentKindBucket</b>.</dd> 
<dt><b>AuBucketUse</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating what uses of the bucket are permitted. This is a bitwise inclusive OR of these constants: <b>AuComponentUseImportMask</b> and <b>AuComponentUseExportMask</b>.</dd> 
<dt><b>AuBucketFormat</b>(<i>ba</i>)</dt> 
<dd>Accesses the int value indicating the audio data format the bucket uses. Currently, the following formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatLinearSigned16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><b>AuBucketNumTracks</b>(<i>ba</i>)</dt> 
<dd>Accesses the int value indicating the number of tracks the bucket supports.</dd> 
<dt><b>AuBucketAccess</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuMask</b> value indicating what kinds of access the bucket allows. This is a bitwise inclusive OR of these constants: <b>AuAccessImportMask</b>, <b>AuAccessExportMask</b>, <b>AuAccessDestroyMask</b>, and <b>AuAccessListMask</b>.</dd> 
<dt><b>AuBucketDescription</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuString</b> structure containing a textual description of the bucket.</dd> 
<dt><b>AuBucketSampleRate</b>(<i>ba</i>)</dt> 
<dd>Accesses the unsigned int value indicating the sample rate of the bucket.</dd> 
<dt><b>AuBucketNumSamples</b>(<i>ba</i>)</dt> 
<dd>Accesses the <b>AuUint32</b> value indicating the number of samples the bucket contains.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>AuBucketAttributes</b> structure describes the server-local storage of audio data.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetBucketAttributes</b>, <b>AuListBuckets</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
