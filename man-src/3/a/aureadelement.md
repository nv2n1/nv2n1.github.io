---
title: "AuReadElement(3)"
name: "aureadelement"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aureadelement/"
description: "AuReadElement"
---

<h2><b>Name</b></h2>
<p><b>AuReadElement</b> - read data from an ExportClient element in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuReadElement(server, flow, element, num_bytes, data, status) AuServer *server; AuFlowID flow; int element; AuUint32 num_bytes; AuPointer data; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow.</dd> 
<dt><i>element</i></dt> 
<dd>Specifies the index of the ExportClient element to read the data from.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes of audio data to read.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the buffer to read the audio data into.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuReadElement</b> transfers audio data from the server to the client application, reading <i>num_bytes</i> from the ExportClient specified by <i>element</i> in audio flow <i>flow</i> into <i>data</i>.</p> <h2><b>Note</b></h2>
<p>If the flow is &quot;trivial&quot; (consisting only of an ExportClient and an ImportBucket), the <i>num_samples</i> fields in the ExportClient and ImportBucket are ignored.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadElement</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuWriteElement</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
