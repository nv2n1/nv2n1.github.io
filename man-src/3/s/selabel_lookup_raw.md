---
title: "selabel_lookup_raw(3)"
name: "selabel_lookup_raw"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_lookup_raw/"
description: "selabel_lookup – obtain SELinux security context from a string label"
---

<p>selabel_lookup – obtain SELinux security context from a string label</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
int selabel_lookup(struct selabel_handle
    *hnd,
  
  char **context,
  
  const char *key, int type);
  
int selabel_lookup_raw(struct selabel_handle
    *hnd,
  
  char **context,
  
  const char *key, int type);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_lookup</b>() performs a lookup operation on the handle <i>hnd</i>, returning the result in the memory pointed to by <i>context</i>, which must be freed by the caller using <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3). The <i>key</i> and <i>type</i> parameters are the inputs to the lookup operation and are interpreted according to the specific backend that <i>handle</i> is open on.</p>
<p><b>selabel_lookup_raw</b>() behaves identically to <b>selabel_lookup</b>() but does not perform context translation.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>No context corresponding to the input <i>key</i> and <i>type</i> was found.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>key</i> and/or <i>type</i> inputs are invalid, or the context being returned failed validation, or a regular expression in the database failed to compile.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Eamon Walsh &lt;ewalsh@tycho.nsa.gov&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/3-selabel_stats/">selabel_stats</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
