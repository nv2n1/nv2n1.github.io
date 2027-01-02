---
title: "semanage_set_root(3)"
name: "semanage_set_root"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_set_root/"
description: "semanage_set_root, semanage_root – SELinux Management API"
---

<p>semanage_set_root, semanage_root – SELinux Management API</p>
 <h2>SYNOPSIS</h2>
<p>Set/get the alternate root directory for SELinux configuration directory.</p><pre><code>#include &lt;semanage/handle.h&gt;
extern int semanage_set_root(const char *path);
extern const char *semanage_root(void);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>The function semanage_set_root() sets an alternate root directory for SELinux configuration paths to be used by the semanage library.</dt> 

</dl> <h2>RETURN VALUE</h2>
<p>The function semanage_set_root() returns -1 in case of failure. Otherwise, 0 is returned.</p>
<p>The function semanage_root() returns the semanage root. The returned value should not be modified by the caller.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_connect</b>(3), </p>
