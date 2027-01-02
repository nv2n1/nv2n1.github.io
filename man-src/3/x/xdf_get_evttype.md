---
title: "xdf_get_evttype(3)"
name: "xdf_get_evttype"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_get_evttype/"
description: "xdf_get_evttype – Get information about an event type"
---

<p>xdf_get_evttype – Get information about an event type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_get_evttype(struct xdf* xdf, unsigned int evttype,
int* code, const char** desc);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_get_evttype</b>() returns the information of the event type <i>evttype</i> of the XDF file referenced by <i>xdf</i>. The code and the description of the event type are returned respectively in the pointers <i>code</i> and <i>desc</i>.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i>, <i>code</i> or <i>desc</i> is NULL.</dd> 
<dt><b>ERANGE</b></dt> 
<dd><i>evttype</i> is an invalid event type of <i>xdf</i></dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_get_event</b>(3)</p>
