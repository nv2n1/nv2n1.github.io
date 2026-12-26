---
title: "security_check_context_raw(3)"
name: "security_check_context_raw"
section: "3"
letter: "s"
url: "/docs/linux/man/3-security_check_context_raw/"
description: "security_check_context – check the validity of a SELinux context"
---

<p>security_check_context – check the validity of a SELinux context</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/selinux.h&gt;
int security_check_context(const char
  *con);
int security_check_context_raw(const char
    *con);</code></pre><h2>DESCRIPTION</h2>
<p><b>security_check_context</b>() returns 0 if SELinux is running and the context is valid, otherwise it returns -1.</p>
<p><b>security_check_context_raw</b>() behaves identically to <b>security_check_context</b>() but does not perform context translation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
