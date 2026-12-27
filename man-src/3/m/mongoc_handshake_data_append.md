---
title: "mongoc_handshake_data_append(3)"
name: "mongoc_handshake_data_append"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_handshake_data_append/"
description: "mongoc_handshake_data_append – This function is intended for use by drivers which wrap the C Driver."
---

<pre><code>bool
mongoc_handshake_data_append (const char *driver_name,
                              const char *driver_version,
                              const char *platform);</code></pre><p>Appends the given strings to the handshake data for the underlying C Driver.</p><h2>DESCRIPTION</h2>
<p>This function is intended for use by drivers which wrap the C Driver. Calling this function will store the given strings as handshake data about the system and driver by appending them to the handshake data for the underlying C Driver. These values, along with other handshake data collected during mongoc_init will be sent to the server as part of the initial connection handshake in the &quot;client&quot; document. This function must not be called more than once, or after server monitoring begins. For a single-threaded mongoc_client_t, server monitoring begins on the first operation requiring a server. For a mongoc_client_pool_t, server monitoring begins on the first call to :symbol:`mongoc_client_pool_pop.</p>
<p>The passed in strings are copied, and don't have to remain valid after the call to mongoc_handshake_data_append(). The driver may store truncated versions of the passed in strings.</p>
<p><b>Note:</b></p> <p>This function allocates memory, and therefore caution should be used when using this in conjunction with <b>bson_mem_set_vtable()</b> &lt;https://www.mongoc.org/libbson/current/bson_mem_set_vtable.html&gt;. If this function is called before <b>bson_mem_set_vtable()</b> &lt;https://www.mongoc.org/libbson/current/bson_mem_set_vtable.html&gt;, then <b>bson_mem_restore_vtable()</b> &lt;https://www.mongoc.org/libbson/current/bson_mem_restore_vtable.html&gt; must be called before calling mongoc_cleanup(). Failure to do so will result in memory being freed by the wrong allocator.</p><h2>PARAMETERS</h2> <ul> <li><b>driver_name</b>: An optional string storing the name of the wrapping driver</li> <li><b>driver_version</b>: An optional string storing the version of the wrapping driver.</li> <li><b>platform</b>: An optional string storing any information about the current platform, for example configure options or compile flags.</li>
</ul><h2>RETURNS</h2>
<p><b>true</b> if the given fields are set successfully. Otherwise, it returns <b>false</b> and logs an error.</p>
<p>The default handshake data the driver sends with &quot;hello&quot; looks something like:</p> 
<pre>client: {
  driver: {
    name: &quot;mongoc&quot;,
    version: &quot;1.5.0&quot;
  },
  os: {...},
  platform: &quot;CC=gcc CFLAGS=-Wall -pedantic&quot;
}
</pre>
<p>If we call mongoc_handshake_data_append() (&quot;phongo&quot;, &quot;1.1.8&quot;, &quot;CC=clang / &quot;) and it returns true, the driver sends handshake data like:</p> 
<pre>client: {
  driver: {
    name: &quot;mongoc / phongo&quot;,
    version: &quot;1.5.0 / 1.1.8&quot;
  },
  os: {...},
  platform: &quot;CC=clang / gcc CFLAGS=-Wall -pedantic&quot;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
