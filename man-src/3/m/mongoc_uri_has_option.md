---
title: "mongoc_uri_has_option(3)"
name: "mongoc_uri_has_option"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_has_option/"
description: "mongoc_uri_has_option – Returns true if the option was present in the initial MongoDB URI."
---

<pre><code>bool
mongoc_uri_has_option (const mongoc_uri_t *uri, const char *option);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>option</b>: The name of an option, case insensitive.</li>
</ul><h2>DESCRIPTION</h2>
<p>Returns true if the option was present in the initial MongoDB URI.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
