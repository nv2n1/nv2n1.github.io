---
title: "xdf_add_event(3)"
name: "xdf_add_event"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_add_event/"
description: "xdf_add_event – Appends an event to the data file"
---

<p>xdf_add_event – Appends an event to the data file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_add_event(struct xdf* xdf, int evttype,
double onset, double dur);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_add_event</b>() appends to the file referenced by the handle <i>xdf</i> opened for writing an event of type <i>evttype</i> at time <i>onset</i> lasting for a duration <i>dur</i> expressed in seconds. If the event has no notion of duration, <i>dur</i> should be set to 0. <i>evttype</i> should be a value returned by a successful call to <b>xdf_add_evttype</b>(3).</p> <h2>RETURN VALUE</h2>
<p><b>xdf_add_event</b>() returns 0 in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL or <i>evttype</i> has not been previously created by <b>xdf_add_evttype</b>(3)</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>The system is unable to allocate resources.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The file referenced by <i>xdf</i> has not been opened for writing or its file format does not support events.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_add_evttype</b>(3)</p>
