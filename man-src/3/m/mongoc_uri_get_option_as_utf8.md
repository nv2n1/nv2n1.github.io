---
title: "mongoc_uri_get_option_as_utf8(3)"
name: "mongoc_uri_get_option_as_utf8"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_option_as_utf8/"
description: "mongoc_uri_get_option_as_utf8 – Returns the value of the URI option if it is set and of the correct type (string)."
---

<pre><code>const char *
mongoc_uri_get_option_as_utf8 (const mongoc_uri_t *uri,
                               const char *option,
                               const char *fallback);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>option</b>: The name of an option, case insensitive.</li> <li><b>fallback</b>: A default value to return.</li>
</ul><h2>DESCRIPTION</h2>
<p>Returns the value of the URI option if it is set and of the correct type (string). This value is a pointer into the URI's internal buffer, and is only valid until the URI is modified or freed. If the option is not set, or set to an invalid type, returns <b>fallback</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
