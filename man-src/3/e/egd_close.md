---
title: "egd_close(3)"
name: "egd_close"
section: "3"
letter: "e"
url: "/docs/linux/man/3-egd_close/"
description: "egd_close – close a device"
---

<p>egd_close – close a device</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;eegdev.h&gt;
int egd_close(struct eegdev* dev);</code></pre><h2>DESCRIPTION</h2>
<p><b>egd_close</b>() frees all resources associated to the device referenced by <i>dev</i> and closes it. It stops also implicitely any running acquisition.</p>
<p>After a successful call to <b>egd_close</b>(), the reference <i>dev</i> cannot be used any longer.</p> <h2>RETURN VALUE</h2>
<p>The function returns 0 in case of succes. Otherwise, -1 is returned and <i>errno</i> is set accordingly.</p> <h2>ERRORS</h2>
<p><b>egd_close</b>() will fail if:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>dev</i> is NULL.</dd>
</dl>
