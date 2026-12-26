---
title: "selabel_partial_match(3)"
name: "selabel_partial_match"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selabel_partial_match/"
description: "selabel_partial_match – determine whether a direct or partial match is possible on a file path - Only supported on file backend."
---

<p>selabel_partial_match – determine whether a direct or partial match is possible on a file path - Only supported on file backend.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
  
  #include &lt;selinux/selinux.h&gt;
  
  #include &lt;selinux/label.h&gt;
bool selabel_partial_match(struct selabel_handle
    *hnd,
  
  const char *key);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selabel_partial_match</b>() performs a partial match operation on the handle <i>hnd</i>, returning TRUE or FALSE. The <i>key</i> parameter is a file path to check for a direct or partial match.</p>
 <h2>RETURN VALUE</h2>
<p>TRUE is returned if a direct or partial match is found, FALSE if not.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3), <b><a href="/docs/linux/man/3-selabel_stats/">selabel_stats</a></b>(3), <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3), <b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/5-selabel_file/">selabel_file</a></b>(5)</p>
