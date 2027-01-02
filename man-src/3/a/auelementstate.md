---
title: "AuElementState(3)"
name: "auelementstate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auelementstate/"
description: "AuElementState"
---

<h2><b>Name</b></h2>
<p><b>AuElementState</b> - element state structure</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef struct _AuElementState <br/> { <br/> <b>AuFlowID</b> <i>flow</i>; <br/> unsigned char <i>element_num</i>; <br/> unsigned char <i>state</i>; <br/> unsigned short <i>pad</i>; <br/> }<b>AuElementState</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>flow</i></dt> 
<dd>Specifies the flow.</dd> 
<dt><i>element_num</i></dt> 
<dd>Specifies the index of the element of interest. Use <b>AuElementAll</b> to access the state of the flow.</dd> 
<dt><i>state</i></dt> 
<dd>Specifies the state of the element (or flow) specified by <i>element_num</i>. This should be one of thses constants: <b>AuStateStop</b>, <b>AuStateStart</b>, or <b>AuStatePause</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p>The <b>AuElementState</b> structure is used to access the state of elements in a flow. Only flows and component elements (ExportBucket, ExportClient, ExportDevice, ImportClient, ImportDevice, ImportBucket, and ImportWaveForm) have state.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuGetElementStates</b>, <b>AuMakeElementState</b>, <b>AuGetElementStates</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
