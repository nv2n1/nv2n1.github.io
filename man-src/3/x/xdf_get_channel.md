---
title: "xdf_get_channel(3)"
name: "xdf_get_channel"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xdf_get_channel/"
description: "xdf_get_channel – Get the channel descriptor handle of a particular index"
---

<p>xdf_get_channel – Get the channel descriptor handle of a particular index</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xdfio.h&gt;
struct xdfch* xdf_get_channel(const struct xdf* xdf,
unsigned int index);</code></pre><h2>DESCRIPTION</h2>
<p><b>xdf_get_channel</b>() gets the channel descriptor of the channel stored at index <i>index</i> in the XDF file referenced by the handle <i>xdf</i>.</p> <h2>RETURN VALUE</h2>
<p><b>xdf_get_channel</b>() returns the handle to requested channel descriptor in case of success, NULL otherwise.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>xdf</i> is NULL or <i>index</i> is bigger than the number of channel.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xdf_add_channel</b>(3)</p>
