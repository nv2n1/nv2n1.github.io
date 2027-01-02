---
title: "tlsrpt_add_delivery_request_failure(3)"
name: "tlsrpt_add_delivery_request_failure"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_add_delivery_request_failure/"
description: "tlsrpt_add_delivery_request_failure – adds a failure to the current policy"
---

<p>tlsrpt_add_delivery_request_failure – adds a failure to the current policy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_add_delivery_request_failure(struct tlsrpt_dr_t* dr, tlsrpt_failure_t failure_code, const char* sending_mta_ip, const char* receiving_mx_hostname, const char* receiving_mx_helo, const char* receiving_ip, const char* additional_information, const char* failure_reason_code)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_add_delivery_request_failure function adds a failure to the current policy. Multiple failures can be added within a policy.</p>
<p>Some of the parameters may be NULL and in this case will be omitted in the datagram.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_add_delivery_request_failure function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
