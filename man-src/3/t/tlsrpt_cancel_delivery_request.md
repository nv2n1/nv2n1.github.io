---
title: "tlsrpt_cancel_delivery_request(3)"
name: "tlsrpt_cancel_delivery_request"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_cancel_delivery_request/"
description: "tlsrpt_cancel_delivery_request – marks the delivery request as cancelled"
---

<p>tlsrpt_cancel_delivery_request – marks the delivery request as cancelled</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_cancel_delivery_request(struct tlsrpt_dr_t** pdr)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_cancel_delivery_request function marks the delivery request as cancelled. This is done by an internal library &quot;dummy error&quot; TLSRPT_ERR_TLSRPT_CANCELLED which, like all errors, will prevent the delivery request from being sent out. The function then calls tlsrpt_finish_delivery_request, which will do all the clean-up of used resources.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_cancel_delivery_request function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_init_delivery_request[3], man:tlsrpt_finish_delivery_request[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
