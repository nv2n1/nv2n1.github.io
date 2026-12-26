---
title: "sepol_check_context(3)"
name: "sepol_check_context"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sepol_check_context/"
description: "sepol_check_context – Check the validity of a security context against a binary policy."
---

<p>sepol_check_context – Check the validity of a security context against a binary policy.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sepol/sepol.h&gt;
int sepol_check_context(const char
  *context);
int sepol_set_policydb_from_file(FILE
  *fp);</code></pre><h2>DESCRIPTION</h2>
<p><b>sepol_check_context</b> checks the validity of a security context against a binary policy previously loaded from a file via <b>sepol_set_policydb_from_file.</b> It is used by <b>setfiles -c</b> to validate a file contexts configuration against the binary policy upon policy builds. For validating a context against the active policy on a SELinux system, use <b>security_check_context</b> from libselinux instead.</p>
 <h2>RETURN VALUE</h2>
<p>Returns 0 on success or -1 with errno set otherwise.</p>
