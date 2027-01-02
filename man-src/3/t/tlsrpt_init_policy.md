---
title: "tlsrpt_init_policy(3)"
name: "tlsrpt_init_policy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_init_policy/"
description: "tlsrpt_init_policy – initializes a new policy within an existing delivery request"
---

<p>tlsrpt_init_policy – initializes a new policy within an existing delivery request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_init_policy(struct tlsrpt_dr_t* dr, tlsrpt_policy_type_t policy_type, * const char* policydomainname)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_init_policy function initializes a new policy within an existing delivery request. A delivery request must contain at least one policy.</p>
<p>The policy must be properly completed by calls to some of the following functions and a final call to tlsrpt_finish_policy.</p>

<p><br/>
<b>Note</b></p><p>An unfinished policy after some properly finished policies will result in the whole delivery request datagram to fail and not being sent out at all, so the other already completed policies won´t be reported either!</p>
 <h2>RETURN VALUE</h2>
<p>The tlsrpt_init_policy function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_finish_policy[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
