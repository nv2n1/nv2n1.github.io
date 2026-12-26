---
title: "selabel_stats(3)"
name: "selabel_stats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_stats/"
description: "selabel_stats – obtain SELinux labeling statistics"
---

<p>selabel_stats – obtain SELinux labeling statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
void selabel_stats(struct selabel_handle
    *hnd);</code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_stats</b>() causes zero or more messages to be printed containing backend-specific information about number of queries performed, number of unused entries, or other operational information.</p>
<p>The messages are printed to standard error by default; a custom logging function can be provided via <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/3-selabel_lookup/">selabel_lookup</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
