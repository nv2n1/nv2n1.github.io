---
title: "xdf_add_evttype(3)"
name: "xdf_add_evttype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_add_evttype/"
description: "xdf_add_evttype – Adds a type of event"
---

<p>xdf_add_evttype – Adds a type of event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_add_evttype(struct xdf* xdf, int code, const char* desc);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_add_evttype</b>() adds an event type specified by combination of <i>code</i> and the event description <i>desc</i> to the file referenced by the handle <i>xdf</i> opened for writing. If there is no description associated with the event type, <i>desc</i> should be set to NULL.</p>
<p>If an event type with the same combination has been already added, no new type will be added and the previous type will be returned.</p> <h2>RETURN VALUE</h2>
<p>The function returns the event type in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system is unable to allocate resources.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file referenced by <i>xdf</i> has not been opened for writing or its file format does not support events.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_add_event</b>(3)</p>
