---
title: "AuMakeElementBundle(3)"
name: "aumakeelementbundle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementbundle/"
description: "AuMakeElementBundle"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementBundle</b> - initialize a Bundle element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementBundle(element, num_inputs, inputs)
AuElement *element; /* RETURN */
unsigned short num_inputs;
AuInputTrack *inputs;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>num_inputs</i></dt> 
<dd>Specifies the number of input tracks to be bundled.</dd> 
<dt><i>inputs</i></dt> 
<dd>Specifies the list of input tracks to bundle. Entries in this list can be initialized with <b>AuMakeInputTrack</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementBundle</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeBundle</b> and initializes the <i>bundle</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementBundle</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
