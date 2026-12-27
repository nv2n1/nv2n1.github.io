---
title: "mongoc_client_set_sockettimeoutms(3)"
name: "mongoc_client_set_sockettimeoutms"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_sockettimeoutms/"
description: "mongoc_client_set_sockettimeoutms – Change the sockettimeoutms of the mongoc_client_t."
---

<pre><code>void
mongoc_client_set_sockettimeoutms (mongoc_client_t *client, int32_t timeoutms);</code></pre><p>Change the sockettimeoutms of the mongoc_client_t.</p><p>If client was obtained from a mongoc_client_pool_t, the socket timeout is restored to the previous value when calling mongoc_client_pool_push().</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>timeoutms</b>: The requested timeout value in milliseconds.</li>
</ul><p><b>See also:</b></p> <pre>URI Connection Options</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
