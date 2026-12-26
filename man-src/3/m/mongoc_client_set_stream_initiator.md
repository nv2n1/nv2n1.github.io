---
title: "mongoc_client_set_stream_initiator(3)"
name: "mongoc_client_set_stream_initiator"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_stream_initiator/"
description: "mongoc_client_set_stream_initiator – The mongoc_client_set_stream_initiator() function shall associate a given mongoc_client_t with a new stream initiator."
---

<pre><code>void
mongoc_client_set_stream_initiator (mongoc_client_t *client,
                                    mongoc_stream_initiator_t initiator,
                                    void *user_data);</code></pre><p>The mongoc_client_set_stream_initiator() function shall associate a given mongoc_client_t with a new stream initiator. This will completely replace the default transport (buffered TCP, possibly with TLS). The initiator should fulfill the mongoc_stream_t contract. user_data is passed through to the initiator callback and may be used for whatever run time customization is necessary.</p><p>It is a programming error to call this function on a mongoc_client_t from a mongoc_client_pool_t.</p><p>Changed in version 2.0.0: This function logs an error and immediately returns if client is from a mongoc_client_pool_t. Previously this function unsafely applied the initiator to the pooled client.</p><p>If user_data is passed, it is the application's responsibility to ensure user_data remains valid for the lifetime of the client.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>initiator</b>: A mongoc_stream_initiator_t.</li> <li><b>user_data</b>: User supplied pointer for callback function.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
