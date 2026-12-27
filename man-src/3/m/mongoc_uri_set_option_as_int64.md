---
title: "mongoc_uri_set_option_as_int64(3)"
name: "mongoc_uri_set_option_as_int64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_option_as_int64/"
description: "mongoc_uri_set_option_as_int64 – Sets an individual URI option, after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_option_as_int64 (const mongoc_uri_t *uri,
                                const char *option,
                                int64_t value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>option</b>: The name of an option, case insensitive.</li> <li><b>value</b>: The new value.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets an individual URI option, after the URI has been parsed from a string.</p>
<p>Only known options of type int32 or int64 can be set. For 32-bit integer options, the function returns <b>false</b> when trying to set a 64-bit value that exceeds the range of an <b>int32_t</b>. Values that fit into an <b>int32_t</b> will be set correctly. In both cases, a warning will be emitted.</p>
<p>Updates the option in-place if already set, otherwise appends it to the URI's <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; of options.</p> <h2>RETURNS</h2>
<p>True if successfully set (the named option is a known option of type int64).</p>
<p><b>See also:</b></p> <pre>mongoc_uri_option_is_int64()</pre>

<pre>mongoc_uri_set_option_as_int32()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
