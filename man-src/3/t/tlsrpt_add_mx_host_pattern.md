---
title: "tlsrpt_add_mx_host_pattern(3)"
name: "tlsrpt_add_mx_host_pattern"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_add_mx_host_pattern/"
description: "tlsrpt_add_mx_host_pattern – adds a MX host pattern to the current policy"
---

<p>tlsrpt_add_mx_host_pattern – adds a MX host pattern to the current policy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_add_mx_host_pattern(struct tlsrpt_dr_t* dr, const char* mx_host_pattern)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_add_mx_host_pattern function adds a MX host pattern to the current policy. Multiple MX host patterns can be added within a policy.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_add_mx_host_pattern function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
