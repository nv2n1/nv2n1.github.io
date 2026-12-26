---
title: "selinux_restorecon_set_sehandle(3)"
name: "selinux_restorecon_set_sehandle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon_set_sehandle/"
description: "selinux_restorecon_set_sehandle – set a labeling handle for use by selinux_restorecon(3)"
---

<p>selinux_restorecon_set_sehandle – set a labeling handle for use by <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
  
  #include &lt;selinux/label.h&gt;
void selinux_restorecon_set_sehandle(struct selabel_handle
    *handle);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_restorecon_set_sehandle</b>() sets the <i>handle</i> to be use by <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) when relabeling files.</p>
<p><b>selinux_restorecon_set_sehandle</b>() is generally used when customised <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3) parameters are required to perform relabeling operations with <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_exclude_list/">selinux_restorecon_set_exclude_list</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_default_handle/">selinux_restorecon_default_handle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_alt_rootpath/">selinux_restorecon_set_alt_rootpath</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3)</p>
