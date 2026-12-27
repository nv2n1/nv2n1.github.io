---
title: "mongoc_uri_set_option_as_bool(3)"
name: "mongoc_uri_set_option_as_bool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_option_as_bool/"
description: "mongoc_uri_set_option_as_bool – Sets an individual URI option, after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_option_as_bool (const mongoc_uri_t *uri,
                               const char *option,
                               bool value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>option</b>: The name of an option, case insensitive.</li> <li><b>value</b>: The new value.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets an individual URI option, after the URI has been parsed from a string.</p>
<p>Only known options of type bool can be set.</p>
<p>Updates the option in-place if already set, otherwise appends it to the URI's <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; of options.</p> <h2>RETURNS</h2>
<p>True if successfully set (the named option is a known option of type bool).</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
