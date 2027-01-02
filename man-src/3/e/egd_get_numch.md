---
title: "egd_get_numch(3)"
name: "egd_get_numch"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_get_numch/"
description: "egd_get_numch – Get the number of channels sampled by type"
---

<p>egd_get_numch – Get the number of channels sampled by type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_get_numch(const struct eegdev* dev, int stype);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_get_numch</b>() returns the number of channels of type <i>stype</i> sampled by the recording device referenced by <i>dev</i>. <i>stype</i> must be one of the values returned by <b>egd_sensor_type</b>(3).</p> <h2>RETURN VALUE</h2>
<p>In case of success, the function returns a non negative value corresponding to the number of channels of type <i>stype</i> (possibly 0 if the device does not sample this type of data). Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_get_numch</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL or <i>stype</i> is not valid value.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>egd_get_cap</b>(3), <b>egd_sensor_type</b>(3)</p>
