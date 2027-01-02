---
title: "egd_start(3)"
name: "egd_start"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_start/"
description: "egd_start, egd_stop – start and stop buffered acquisition"
---

<p>egd_start, egd_stop – start and stop buffered acquisition</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_start(struct eegdev* dev);
int egd_stop(struct eegdev* dev);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_start</b>() marks the beginning of buffered acquisition from the device referenced by <i>dev</i>. This means that the data starts getting accumulated in an internal ringbuffer and this buffered data can be sequentially obtained by successive calls to <b>egd_get_data</b>(3). A buffered acquisition started implies that the user has to get the data often enough to prevent the situation of a full ringbuffer.</p>
<p><b>egd_stop</b>() halts the buffered acquisition of the device referenced by <i>dev</i>, relieving the user from the obligation to get data regularly.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of succes. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_start</b>() and <b>egd_stop</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_get_data</b>(3), <b>egd_get_available</b>(3)</p>
