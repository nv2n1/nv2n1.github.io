---
title: "selabel_get_digests_all_partial_matches(3)"
name: "selabel_get_digests_all_partial_matches"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_get_digests_all_partial_matches/"
description: "selabel_get_digests_all_partial_matches – retrieve the partial matches digest and the xattr digest that applies to the supplied path - Only supported on file backend."
---

<p>selabel_get_digests_all_partial_matches – retrieve the partial matches digest and the xattr digest that applies to the supplied path - Only supported on file backend.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
  
  #include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
bool selabel_get_digests_all_partial_matches(
  
  struct selabel_handle *hnd,
  
  const char *key,
  
  uint8_t **calculated_digest,
  
  uint8_t **xattr_digest,
  
  size_t *digest_len);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_get_digests_all_partial_matches</b>() retrieves the file_contexts partial matches digest and the xattr digest that applies to the supplied path on the handle <i>hnd</i>. <br/> The <i>key</i> parameter is the path to retrieve the digests. <br/> The <i>calculated_digest</i> is a pointer to the <i>key</i> calculated file_contexts digest of all applicable partial matches, or NULL if none exist. The caller must <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the buffer. <br/> The <i>xattr_digest</i> is a pointer to the <i>key</i> <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7) stored digest, or NULL if it does not exist. The caller must <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the buffer. <br/> The <i>digest_len</i> is the length of the digests that will always be returned (even if both are NULL). Note that if both digests are returned, they will always be the same length.</p>
 <h2>RETURN VALUE</h2>
<p>TRUE if the digests match or FALSE if they do not or either or both are missing.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), <b><a href="/docs/linux/man/3-selabel_partial_match/">selabel_partial_match</a></b>(3), <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/5-selabel_file/">selabel_file</a></b>(5)</p>
