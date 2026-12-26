---
title: "selinux_restorecon_default_handle(3)"
name: "selinux_restorecon_default_handle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon_default_handle/"
description: "selinux_restorecon_default_handle – sets default parameters for selinux_restorecon(3)"
---

<p>selinux_restorecon_default_handle – sets default parameters for <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
  
  #include &lt;selinux/label.h&gt;
struct selabel_handle
    *selinux_restorecon_default_handle(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_restorecon_default_handle</b>() sets default parameters for <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) by calling <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3) with the <b>SELABEL_OPT_DIGEST</b> option only. This will enable a digest to be calculated on the currently loaded policy <b><a href="/docs/linux/man/5-file_contexts/">file_contexts</a></b>(5) set of files as described in the <b>NOTES</b> section of <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p>
<p>Calling <b>selinux_restorecon_default_handle</b>() is optional, however if used then <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3) should be called with the returned handle to set this for use by <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p>
<p><b>selinux_restorecon_default_handle</b>() is optional as <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) will automatically call this and <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3) provided a handle has not already been set, for example by <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3) to set customised <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3) parameters.</p> <h2>RETURN VALUE</h2>
<p>A non-NULL handle value is returned on success. On error, NULL is returned and <i>errno</i> is set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_exclude_list/">selinux_restorecon_set_exclude_list</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_alt_rootpath/">selinux_restorecon_set_alt_rootpath</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3)</p>
