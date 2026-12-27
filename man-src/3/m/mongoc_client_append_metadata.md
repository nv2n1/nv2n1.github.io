---
title: "mongoc_client_append_metadata(3)"
name: "mongoc_client_append_metadata"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_append_metadata/"
description: "mongoc_client_append_metadata – Append metadata to the handshake command sent as part of the initial connection handshake (\"hello\" <https://www.mongodb.com/docs/manual/reference/command/hello/>)."
---

<pre><code>bool
mongoc_client_append_metadata (mongoc_client_t *client,
                               const char *name,
                               const char *version,
                               const char *platform)</code></pre><p>Append metadata to the handshake command sent as part of the initial connection handshake ("hello" &lt;https://www.mongodb.com/docs/manual/reference/command/hello/&gt;).</p><p>See mongoc_handshake_data_append() for more details.</p><p>The updated handshake command applies only to the given client object for connections established after the append took place.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>name</b>: The name of the wrapping driver. Must not be null or an empty string.</li> <li><b>version</b>: The optional version of the wrapping driver.</li> <li><b>platform</b>: The optional information about the current platform, for example configure options or compile flags.</li>
</ul><p>No string argument may contain the substring &quot; / &quot;, which is used as the delimiter between metadata field values.</p> <h2>RETURNS</h2>
<p>This function will log an error and return <b>false</b> when one of the following occurs:</p> <ul> <li><b>client</b> is from a mongoc_client_pool_t: use mongoc_client_pool_append_metadata() instead.</li> <li>The resulting handshake document would exceed the size limit.</li>
</ul><p>Otherwise, <b>true</b> if the given fields are set successfully.</p>
<p><b>See also:</b></p> <pre>mongoc_client_pool_append_metadata()</pre>

<pre>mongoc_handshake_data_append()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
