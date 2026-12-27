---
title: "audit_name_to_flag(3)"
name: "audit_name_to_flag"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audit_name_to_flag/"
description: "audit_name_to_flag – Convert the rule-matching filter name to the numeric rule-matching filter value"
---

<p>audit_name_to_flag – Convert the rule-matching filter name to the numeric rule-matching filter value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libaudit.h&gt;
int audit_name_to_flag(const char *flag);</code></pre><h2>DESCRIPTION</h2>
<p><b>audit_name_to_flag</b>() converts the rule-matching filter name (&quot;task&quot;, &quot;exit&quot;, &quot;user&quot;, &quot;exclude&quot;, &quot;filesystem&quot;) to the numeric rule-matching filter value (AUDIT_FILTER_TASK, AUDIT_FILTER_EXIT, AUDIT_FILTER_USER, AUDIT_FILTER_EXCLUDE, AUDIT_FILTER_FS). <i>flag</i> is the rule-matching filter name.</p>
 <h2>RETURN VALUE</h2>
<p>Returns -1 if an error occurs; otherwise, the return value is the numeric rule-matching filter value.</p>
 <h2>SEE ALSO</h2>
<p><b>audit_flag_to_name</b>(3),</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
