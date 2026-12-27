---
title: "audit_name_to_errno(3)"
name: "audit_name_to_errno"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_name_to_errno/"
description: "audit_name_to_errno, audit_errno_to_name – Convert the errno name and the numeric errno value to each other"
---

<p>audit_name_to_errno, audit_errno_to_name – Convert the errno name and the numeric errno value to each other</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_name_to_errno(const char *error);
const char *audit_errno_to_name(int error);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_name_to_errno</b>() converts the errno name (&quot;EPERM&quot;, &quot;ENOENT&quot;, &quot;ESRCH&quot;, etc.) to the numeric errno value (EPERM, ENOENT, ESRCH, etc.). <i>error</i> is the errno name.</p>
<p><b>audit_errno_to_name</b>() converts the numeric errno value (EPERM, ENOENT, ESRCH, etc.) to the errno name (&quot;EPERM&quot;, &quot;ENOENT&quot;, &quot;ESRCH&quot;, etc.). <i>error</i> is the numeric errno value.</p>
 <h2>RETURN VALUE</h2>
<p><b>audit_name_to_errno</b>() returns 0 if an error occurs; otherwise, the return value is the numeric errno value.</p>
<p><b>audit_errno_to_name</b>() returns NULL if an error occurs; otherwise, the return value is the errno name.</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
