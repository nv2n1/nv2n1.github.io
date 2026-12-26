---
title: "selinux_lsetfilecon_default(3)"
name: "selinux_lsetfilecon_default"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_lsetfilecon_default/"
description: "selinux_lsetfilecon_default – set the file context to the system defaults"
---

<p>selinux_lsetfilecon_default – set the file context to the system defaults</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int selinux_lsetfilecon_default(const char
    *path);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_lsetfilecon_default</b>() sets the file context to the system defaults.</p> <h2>RETURN VALUE</h2>
<p>Returns zero on success or -1 otherwise.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/3-selinux_file_context_cmp/">selinux_file_context_cmp</a></b>(3), <b><a href="/docs/linux/man/3-selinux_file_context_verify/">selinux_file_context_verify</a></b>(3), <b><a href="/docs/linux/man/3-matchpathcon/">matchpathcon</a></b>(3), <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3), <b><a href="/docs/linux/man/3-setfilecon/">setfilecon</a></b>(3), <b><a href="/docs/linux/man/3-setfscreatecon/">setfscreatecon</a></b>(3)</p>
