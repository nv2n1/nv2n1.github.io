---
title: "audit_flag_to_name(3)"
name: "audit_flag_to_name"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_flag_to_name/"
description: "audit_flag_to_name – Convert the numeric rule-matching filter value to the rule-matching filter name"
---

<p>audit_flag_to_name – Convert the numeric rule-matching filter value to the rule-matching filter name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
const char *audit_flag_to_name(int flag);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_flag_to_name</b>() converts the numeric rule-matching filter value (AUDIT_FILTER_TASK, AUDIT_FILTER_EXIT, AUDIT_FILTER_USER, AUDIT_FILTER_EXCLUDE, AUDIT_FILTER_FS) to the rule-matching filter name (&quot;task&quot;, &quot;exit&quot;, &quot;user&quot;, &quot;exclude&quot;, &quot;filesystem&quot;). <i>flag</i> is the numeric rule-matching filter value.</p>
 <h2>RETURN VALUE</h2>
<p>Returns NULL if an error occurs; otherwise, the return value is the rule-matching filter name.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_name_to_flag</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
