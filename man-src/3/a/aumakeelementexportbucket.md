---
title: "AuMakeElementExportBucket(3)"
name: "aumakeelementexportbucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementexportbucket/"
description: "AuMakeElementExportBucket"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementExportBucket</b> - initialize an ExportBucket element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementExportBucket(element, input, bucket, num_samples, offset, num_actions, actions)
AuElement *element; /* RETURN */
unsigned short input;
AuBucketID bucket;
AuUint32 num_samples;
AuInt32 offset;
int num_actions;
AuElementAction *actions;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>input</i></dt> 
<dd>Specifies the index of the element to supply the audio data to this element.</dd> 
<dt><i>bucket</i></dt> 
<dd>Specifies the ID of the bucket to write the audio data to.</dd> 
<dt><i>num_samples</i></dt> 
<dd>Specifies the number of samples to write to the bucket.</dd> 
<dt><i>offset</i></dt> 
<dd>Specifies the offset into the bucket to begin writing at.</dd> 
<dt><i>num_actions</i></dt> 
<dd>Specifies the number of actions in <i>actions</i>.</dd> 
<dt><i>actions</i></dt> 
<dd>Specifies the list of actions to associate with this element. Entries in this list can be initialized with <b>AuMakeChangeStateAction</b>, <b>AuMakeSendNotifyAction</b>, and <b>AuMakeNoopAction</b>. May be NULL.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementExportBucket</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeExportBucket</b> and initializes the <i>exportbucket</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementExportBucket</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
