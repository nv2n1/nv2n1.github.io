---
title: "selinux_restorecon_set_exclude_list(3)"
name: "selinux_restorecon_set_exclude_list"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon_set_exclude_list/"
description: "selinux_restorecon_set_exclude_list – set list of directories to be excluded from relabeling."
---

<p>selinux_restorecon_set_exclude_list – set list of directories to be excluded from relabeling.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
void selinux_restorecon_set_exclude_list(const char
    **exclude_list);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_restorecon_set_exclude_list</b>() passes to <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) a pointer containing a <b>NULL</b> terminated list of one or more directories that are not to be relabeled in <i>exclude_list</i>.</p>
<p><b>selinux_restorecon_set_exclude_list</b>() must be called prior to <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_default_handle/">selinux_restorecon_default_handle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_alt_rootpath/">selinux_restorecon_set_alt_rootpath</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3)</p>
