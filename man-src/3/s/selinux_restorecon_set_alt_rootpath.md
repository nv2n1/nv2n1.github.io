---
title: "selinux_restorecon_set_alt_rootpath(3)"
name: "selinux_restorecon_set_alt_rootpath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon_set_alt_rootpath/"
description: "selinux_restorecon_set_alt_rootpath – set an alternate rootpath."
---

<p>selinux_restorecon_set_alt_rootpath – set an alternate rootpath.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
int selinux_restorecon_set_alt_rootpath(const char
    *alt_rootpath);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_restorecon_set_alt_rootpath</b>() passes to <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) a pointer containing an alternate rootpath <i>alt_rootpath</i>.</p>
<p><b>selinux_restorecon_set_alt_rootpath</b>() must be called prior to <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_default_handle/">selinux_restorecon_default_handle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_exclude_list/">selinux_restorecon_set_exclude_list</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3)</p>
