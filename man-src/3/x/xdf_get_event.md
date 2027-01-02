---
title: "xdf_get_event(3)"
name: "xdf_get_event"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_get_event/"
description: "xdf_get_event – Get details of an event of a data file"
---

<p>xdf_get_event – Get details of an event of a data file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
int xdf_get_event(struct xdf* xdf, unsigned int index,
int* evttype, double* onset, double* dur);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_get_event</b>() returns the information of the <i>index</i>-th event of the file referenced by the handle <i>xdf</i>. The event type, start (in seconds) and duration (in seconds) of the event are returned respectively to the pointers <i>evttype</i>, <i>onset</i> and <i>dur</i>.</p> <h2>RETURN VALUE</h2>
<p><b>xdf_get_event</b>() returns 0 in case of success. Otherwise -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i>, <i>evttype</i>, <i>onset</i> or <i>dur</i> is NULL.</dd> 
<dt><b>ERANGE</b></dt> 
<dd><i>index</i> is bigger than the number event in the file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_add_evttype</b>(3)</p>
