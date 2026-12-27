---
title: "mongoc_client_pool_append_metadata(3)"
name: "mongoc_client_pool_append_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_pool_append_metadata/"
description: "mongoc_client_pool_append_metadata – This function is identical to mongoc_client_append_metadata() except for client pools."
---

<pre><code>bool
mongoc_client_pool_append_metadata (mongoc_client_pool_t *pool,
                                    const char *name,
                                    const char *version,
                                    const char *platform)</code></pre><p>This function is identical to mongoc_client_append_metadata() except for client pools.</p><p>See mongoc_client_append_metadata() and mongoc_handshake_data_append() for more details.</p><p>The updated handshake command applies to the given pool object for connections established after the append took place.</p><p>Also note that mongoc_client_append_metadata() cannot be called on a client retrieved from a client pool.</p><h2>PARAMETERS</h2> <ul> <li><b>pool</b>: A mongoc_client_pool_t.</li> <li><b>name</b>: The name of the wrapping driver. Must not be null or an empty string.</li> <li><b>version</b>: The optional version of the wrapping driver.</li> <li><b>platform</b>: The optional information about the current platform, for example configure options or compile flags.</li>
</ul><p>No string argument may contain the substring &quot; / &quot;, which is used as the delimiter between metadata field values.</p> <h2>RETURNS</h2>
<p>This function will log an error and return <b>false</b> when one of the following occurs:</p> <dl> 
<dt>•</dt> 
<dd>The resulting handshake document would exceed the size limit.</dd>
</dl><p>Otherwise, <b>true</b> if the given fields are set successfully.</p> <h2>THREAD SAFETY</h2>
<p>This function is safe to call from multiple threads.</p>
<p><b>See also:</b></p> <pre>mongoc_client_append_metadata()</pre>

<pre>mongoc_handshake_data_append()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
