---
title: "AuWriteElement(3)"
name: "auwriteelement"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auwriteelement/"
description: "AuWriteElement"
---

<h2><b>Name</b></h2>
<p><b>AuWriteElement</b> - write data to an ImportClient element in a flow</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>void AuWriteElement(server, flow, element, num_bytes, data, end_of_data, status) AuServer *server; AuFlowID flow; int element; AuUint32 num_bytes; AuPointer data; AuBool end_of_data; AuStatus *status; /* RETURN */</p><h2><b>Arguments</b></h2>
<dl> 
<dt><i>server</i></dt> 
<dd>Specifies the connection to the audio server.</dd> 
<dt><i>flow</i></dt> 
<dd>Specifies the ID of the flow.</dd> 
<dt><i>element</i></dt> 
<dd>Specifies the index of the ImportClient element to write the data to.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes of audio data to write.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the buffer to get the audio data from.</dd> 
<dt><i>end_of_data</i></dt> 
<dd>Specifies if this is the last write for this import.</dd> 
<dt><i>status</i></dt> 
<dd>If non-NULL, flush the output buffer and return the status from the server.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuWriteElement</b> transfers audio data from the client application to the server, writing <i>num_bytes</i> from <i>data</i> to the ImportClient specified by <i>element</i> in the audio flow <i>flow</i>. If <i>end_of_data</i> is <b>AuTrue</b>, the ImportClient's eof flag will be set when the write is completed.</p> <h2><b>Note</b></h2>
<p>If the flow is &quot;trivial&quot; (consisting only of an ImportClient and an ExportBucket), the <i>num_samples</i> fields in the ImportClient and ExportBucket are ignored and a write past the end of the bucket will result in an <b>AuBadLength</b> error.</p> <h2><b>Errors</b></h2>
<p><b>AuBadFlow</b>, <b>AuBadElement</b>, <b>AuBadValue</b>, <b>AuBadLength</b>.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuReadElement</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
