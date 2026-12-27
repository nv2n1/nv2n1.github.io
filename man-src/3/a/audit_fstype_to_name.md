---
title: "audit_fstype_to_name(3)"
name: "audit_fstype_to_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_fstype_to_name/"
description: "audit_fstype_to_name – Convert the numeric fstype value to the fstype name"
---

<p>audit_fstype_to_name – Convert the numeric fstype value to the fstype name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
const char *audit_fstype_to_name(int fstype);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_fstype_to_name</b>() converts the numeric fstype value (0x64626720 or 0x74726163) to the fstype name (&quot;debugfs&quot; or &quot;tracefs&quot;). <i>fstype</i> is the numeric fstype value.</p>
 <h2>RETURN VALUE</h2>
<p>Returns NULL if an error occurs; otherwise, the return value is the fstype name.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_name_to_fstype</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
