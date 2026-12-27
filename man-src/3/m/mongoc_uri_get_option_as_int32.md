---
title: "mongoc_uri_get_option_as_int32(3)"
name: "mongoc_uri_get_option_as_int32"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_option_as_int32/"
description: "mongoc_uri_get_option_as_int32 – Returns the value of the URI option if it is set and of the correct type (integer)."
---

<pre><code>int32_t
mongoc_uri_get_option_as_int32 (const mongoc_uri_t *uri,
                                const char *option,
                                int32_t fallback);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>option</b>: The name of an option, case insensitive.</li> <li><b>fallback</b>: A default value to return.</li>
</ul><h2>DESCRIPTION</h2>
<p>Returns the value of the URI option if it is set and of the correct type (integer). Returns <b>fallback</b> if the option is not set, set to an invalid type, or zero.</p>
<p>Zero is considered &quot;unset&quot;, so URIs can be constructed like so, and still accept default values:</p> 
<pre>bson_strdup_printf (&quot;mongodb://localhost/?connectTimeoutMS=%d&quot;, myvalue)
</pre>
<p>If <b>myvalue</b> is non-zero it is the connection timeout; if it is zero the driver uses the default timeout.</p>
<p>When reading an option that is an int64, this function will return the value as <b>int32_t</b>. If the value is outside the range of a 32-bit integer, a warning will be emitted and <b>fallback</b> is returned instead.</p>
<p><b>See also:</b></p> <pre>mongoc_uri_get_option_as_int64()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
