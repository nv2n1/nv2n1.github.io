---
title: "tlsrpt_add_policy_string(3)"
name: "tlsrpt_add_policy_string"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_add_policy_string/"
description: "tlsrpt_add_policy_string – adds a policy string to describe the current policy"
---

<p>tlsrpt_add_policy_string – adds a policy string to describe the current policy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_add_policy_string(struct tlsrpt_dr_t* dr, const char* policy_string)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_add_policy_string function adds a policy string to describe the current policy. Multiple policy strings can be added within one policy.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_add_policy_string function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
