---
title: "selabel_digest(3)"
name: "selabel_digest"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_digest/"
description: "selabel_digest – Return digest of specfiles and list of files used"
---

<p>selabel_digest – Return digest of specfiles and list of files used</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
int selabel_digest(struct selabel_handle
    *hnd,
  
  unsigned char **digest, size_t
    *digest_len,
  
  char ***specfiles, size_t *num_specfiles);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_digest</b>() performs an operation on the handle <i>hnd</i>, returning the results of the SHA1 digest pointed to by <i>digest</i>, whose length will be <i>digest_len</i>. The list of specfiles used in the SHA1 digest calculation is returned in <i>specfiles</i> with the number of entries in <i>num_specfiles</i>.</p>
<p>To enable <b>selabel_digest</b>() to return this information the <b>SELABEL_OPT_DIGEST</b> option must be enable in <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3).</p>
<p>The result of <b>selabel_digest</b>() must not be used after <b><a href="/docs/linux/man/3-selabel_close/">selabel_close</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>No digest available (returned if <b>SELABEL_OPT_DIGEST</b> option not enabled).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>An attempt to allocate memory failed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
