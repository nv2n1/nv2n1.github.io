---
title: "nng_msg(5)"
name: "nng_msg"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_msg/"
description: "nng_msg – message"
---

<p>nng_msg – message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_msg nng_msg;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_msg represents a single message sent between Scalability Protocols peers. Messages internally have a body, containing the application supplied payload, and a header, containing protocol specific routing and similar related information.</p>

<p><br/>
<b>Tip</b></p><p>Using message-oriented functions is a good way to reduce the likelihood <br/> of data copies and improve application performance.</p>
 <p>Messages are allocated using the nng_msg_alloc() function, and are deallocated using the nng_msg_free() function.</p>
<p>In addition there are other functions used to access message contents, including adding data to either the beginning or end of the message, automatic data conversion, and removing data from the beginning or end. These functions are designed to try to avoid copying message contents by making use of scratch areas at the beginning and end of the message.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-nng_aio_get_msg/">nng_aio_get_msg</a>(3), <a href="/docs/linux/man/3-nng_aio_set_msg/">nng_aio_set_msg</a>(3), <a href="/docs/linux/man/3-nng_msg_alloc/">nng_msg_alloc</a>(3), <a href="/docs/linux/man/3-nng_msg_body/">nng_msg_body</a>(3), <a href="/docs/linux/man/3-nng_msg_dup/">nng_msg_dup</a>(3), <a href="/docs/linux/man/3-nng_msg_free/">nng_msg_free</a>(3), <a href="/docs/linux/man/3-nng_msg_header/">nng_msg_header</a>(3), <a href="/docs/linux/man/3-nng_msg_header_len/">nng_msg_header_len</a>(3), <a href="/docs/linux/man/3-nng_msg_len/">nng_msg_len</a>(3), nng_msg_capacity(3), nng_msg_reserve(3), <a href="/docs/linux/man/3-nng_msg_realloc/">nng_msg_realloc</a>(3), <a href="/docs/linux/man/3-nng_recvmsg/">nng_recvmsg</a>(3), <a href="/docs/linux/man/3-nng_sendmsg/">nng_sendmsg</a>(3), <a href="/docs/linux/man/3-nng_strerror/">nng_strerror</a>(3), nng(7)</p>
