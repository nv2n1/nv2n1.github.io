---
title: "audit_name_to_fstype(3)"
name: "audit_name_to_fstype"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_name_to_fstype/"
description: "audit_name_to_fstype – Convert the fstype name to the numeric fstype value"
---

<p>audit_name_to_fstype – Convert the fstype name to the numeric fstype value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_name_to_fstype(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_name_to_fstype</b>() converts the fstype name (&quot;debugfs&quot; or &quot;tracefs&quot;) to the numeric fstype value (0x64626720 or 0x74726163). <i>name</i> is the fstype name.</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an name occurs; otherwise, the return value is the numeric fstype value.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_fstype_to_name</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
