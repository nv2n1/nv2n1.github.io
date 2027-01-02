---
title: "tlsrpt_init_delivery_request(3)"
name: "tlsrpt_init_delivery_request"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_init_delivery_request/"
description: "tlsrpt_init_delivery_request – allocates and initializes the `struct tlsrpt_dr_t` object"
---

<p>tlsrpt_init_delivery_request – allocates and initializes the `struct tlsrpt_dr_t` object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_init_delivery_request(struct tlsrpt_dr_t** pdr, struct tlsrpt_connection_t* con, const char* domainname, const char* policyrecord)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_init_delivery_request function allocates and initializes the struct tlsrpt_dr_t object. The resources it allocates must be freed by calling either tlsrpt_finish_delivery_request or tlsrpt_cancel_delivery_request.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_init_delivery_request function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_cancel_delivery_request[3], man:tlsrpt_finish_delivery_request[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
