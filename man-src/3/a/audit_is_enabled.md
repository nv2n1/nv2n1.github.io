---
title: "audit_is_enabled(3)"
name: "audit_is_enabled"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_is_enabled/"
description: "audit_is_enabled – judge whether auditing is enabled or not"
---

<p>audit_is_enabled – judge whether auditing is enabled or not</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_is_enabled(int fd);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_is_enabled</b>() judges whether auditing is enabled or not. <i>fd</i> must have been returned by <b><a href="/docs/linux/man/3-audit_open/">audit_open</a></b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>This function will return 0 if auditing is NOT enabled and 1 if enabled, and -1 on error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-audit_set_enabled/">audit_set_enabled</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
