---
title: "tlsrpt_finish_delivery_request(3)"
name: "tlsrpt_finish_delivery_request"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_finish_delivery_request/"
description: "tlsrpt_finish_delivery_request – finishes the delivery request"
---

<p>tlsrpt_finish_delivery_request – finishes the delivery request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
int tlsrpt_finish_delivery_request(struct tlsrpt_dr_t** pdr)</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_finish_delivery_request function finishes the delivery request. tlsrpt_finish_delivery_request cleans up the resources used by the delivery request dr and if no errors have occurred sends it as a datagram to the TLSRPT collectd. It deallocates the struct tlsrpt_dr_t and sets *pdr to NULL.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_finish_delivery_request function returns 0 on success and a combined error code on failure. The combined error code can be analyzed with the <i>tlsrpt_strerror</i> function.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_init_delivery_request[3], man:tlsrpt_cancel_delivery_request[3], man:tlsrpt_strerror[3], man:tlsrpt_error_code_is_internal[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
