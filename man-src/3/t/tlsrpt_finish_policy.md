---
title: "tlsrpt_finish_policy(3)"
name: "tlsrpt_finish_policy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_finish_policy/"
description: "tlsrpt_finish_policy – finishes a policy within a delivery request"
---

<p>tlsrpt_finish_policy – finishes a policy within a delivery request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_finish_policy(struct tlsrpt_dr_t* dr, tlsrpt_final_result_t final_result)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_finish_policy function finishes a policy within a delivery request. It frees all the resources allocated by tlsrpt_init_policy. Every call to tlsrpt_init_policy must be matched by a call to tlsrpt_finish_policy!</p>

<p><br/>
<b>Note</b></p><p>No plausibility checks are done by the library regarding the number of failures added to this policy and the final result. <br/> It is just as well possible to finish a poliy as TLSRPT_FINAL_FAILURE with no failures added at all, as it is possible to finish a poliy as TLSRPT_FINAL_SUCCESS with one or more failures added.</p>
 <h2>RETURN VALUE</h2>
<p>The tlsrpt_finish_policy function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_init_policy[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
