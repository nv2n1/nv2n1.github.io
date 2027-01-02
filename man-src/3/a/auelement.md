---
title: "AuElement(3)"
name: "auelement"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auelement/"
description: "AuElement"
---

<h2><b>Name</b></h2>
<p><b>AuElement</b> - AuElement union</p> <h2><b>Structures</b></h2>
<p>#include &lt;audio/audiolib.h&gt;</p>
<p>typedef union _AuElement <br/> { <br/> unsigned short <i>type</i>; <br/> <b>AuElementImportClient</b> <i>importclient</i>; <br/> <b>AuElementImportDevice</b> <i>importdevice</i>; <br/> <b>AuElementImportBucket</b> <i>importbucket</i>; <br/> <b>AuElementImportWaveForm</b> <i>importwaveform</i>; <br/> <b>AuElementBundle</b> <i>bundle</i>; <br/> <b>AuElementMultiplyConstant</b> <i>multiplyconstant</i>; <br/> <b>AuElementAddConstant</b> <i>addconstant</i>; <br/> <b>AuElementSum</b> <i>sum</i>; <br/> <b>AuElementExportClient</b> <i>exportclient</i>; <br/> <b>AuElementExportDevice</b> <i>exportdevice</i>; <br/> <b>AuElementExportBucket</b> <i>exportbucket</i>; <br/> <b>AuElementExportMonitor</b> <i>exportmonitor</i>; <br/> }<b>AuElement</b>;</p> <h2><b>Members</b></h2>
<dl> 
<dt><i>type</i></dt> 
<dd>Specifies the element type. Currently, one of these constants: <b>AuElementTypeAddConstant</b>, <b>AuElementTypeBundle</b>, <b>AuElementTypeExportBucket</b>, <b>AuElementTypeExportClient</b>, <b>AuElementTypeExportDevice</b>, <b>AuElementTypeExportMonitor</b>, <b>AuElementTypeImportClient</b>, <b>AuElementTypeImportDevice</b>, <b>AuElementTypeImportBucket</b>, <b>AuElementTypeImportWaveForm</b>, <b>AuElementTypeMultiplyConstant</b>, or <b>AuElementTypeSum</b>.</dd> 
<dt><i>importclient</i></dt> 
<dd>Used to read audio data from a client application.</dd> 
<dt><i>importdevice</i></dt> 
<dd>Used to read audio data from a device.</dd> 
<dt><i>importbucket</i></dt> 
<dd>Used to read audio data from a bucket.</dd> 
<dt><i>importwaveform</i></dt> 
<dd>Used to read audio data from a waveform generator.</dd> 
<dt><i>bundle</i></dt> 
<dd>Used to access tracks in audio data.</dd> 
<dt><i>multiplyconstant</i></dt> 
<dd>Used to scale the value of samples in audio data.</dd> 
<dt><i>addconstant</i></dt> 
<dd>Used to offset the value of samples in audio data.</dd> 
<dt><i>sum</i></dt> 
<dd>Used to merge together samples from different inputs.</dd> 
<dt><i>exportclient</i></dt> 
<dd>Used to write audio data to a client application.</dd> 
<dt><i>exportdevice</i></dt> 
<dd>Used to write audio data to a device.</dd> 
<dt><i>exportbucket</i></dt> 
<dd>Used to write audio data to a bucket.</dd> 
<dt><i>exportmonitor</i></dt> 
<dd>Used to write monitor data to a client application.</dd>
</dl> <h2><b>Description</b></h2>
<p>Elements are instructions to the server on how to handle the audio data in a flow.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>, <b>AuReadElement</b>, <b>AuSetElements</b>, <b>AuSetElementParameters</b>, <b>AuWriteElement</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
