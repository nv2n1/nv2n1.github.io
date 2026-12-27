---
title: "mongoc_uri_get_option_as_bool(3)"
name: "mongoc_uri_get_option_as_bool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_option_as_bool/"
description: "mongoc_uri_get_option_as_bool – Returns the value of the URI option if it is set and of the correct type (bool)."
---

<pre><code>bool
mongoc_uri_get_option_as_bool (const mongoc_uri_t *uri,
                               const char *option,
                               bool fallback);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>option</b>: The name of an option, case insensitive.</li> <li><b>fallback</b>: A default value to return.</li>
</ul><h2>DESCRIPTION</h2>
<p>Returns the value of the URI option if it is set and of the correct type (bool). If not set, or set to an invalid type, returns <b>fallback</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
