---
title: "selabel_lookup_best_match_raw(3)"
name: "selabel_lookup_best_match_raw"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_lookup_best_match_raw/"
description: "selabel_lookup_best_match – obtain a best match SELinux security context – Only supported on file backend."
---

<p>selabel_lookup_best_match – obtain a best match SELinux security context - Only supported on file backend.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
int selabel_lookup_best_match(struct selabel_handle
    *hnd,
  
  char **context,
  
  const char *key,
  
  const char **links,
  
  int type);
  
int selabel_lookup_best_match_raw(struct selabel_handle
    *hnd,
  
  char **context,
  
  const char *key,
  
  const char **links,
  
  int type);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_lookup_best_match</b>() performs a best match lookup operation on the handle <i>hnd</i>, returning the result in the memory pointed to by <i>context</i>, which must be freed by the caller using <b><a href="/docs/linux/man/3-freecon/">freecon</a></b>(3). The <i>key</i> parameter is a file path to check for best match using zero or more <i>link</i> (aliases) parameters. The order of precedence for best match is:</p> <dl> 
<dt>1.</dt> 
<dd>An exact match for the real path (<i>key</i>) or</dd> 
<dt>2.</dt> 
<dd>An exact match for any of the <i>link</i>s (aliases), or</dd> 
<dt>3.</dt> 
<dd>The longest fixed prefix match.</dd>
</dl> <p>The <i>type</i> parameter is an optional file <i>mode</i> argument that should be set to the mode bits of the file, as determined by <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2). <i>mode</i> may be zero, however full matching may not occur.</p>
<p><b>selabel_lookup_best_match_raw</b>() behaves identically to <b>selabel_lookup_best_match</b>() but does not perform context translation.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>No context corresponding to the input <i>key</i> and <i>type</i> was found.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>key</i> and/or <i>type</i> inputs are invalid, or the context being returned failed validation, or a regular expression in the database failed to compile.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.  </dd>
</dl> <h2>NOTES</h2>
<p>Example usage - When a service creates a device node, it may also create one or more symlinks to the device node. These symlinks may be the only stable name for the device, e.g. if the partition is dynamically assigned. The file label backend supports this by looking up the &quot;best match&quot; for a device node based on its real path (<i>key</i>) and any <i>link</i>s to it (aliases). The order of precedence for best match is described above.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/3-selabel_stats/">selabel_stats</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2), <b><a href="/docs/linux/man/5-selabel_file/">selabel_file</a></b>(5)</p>
