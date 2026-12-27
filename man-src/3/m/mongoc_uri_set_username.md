---
title: "mongoc_uri_set_username(3)"
name: "mongoc_uri_set_username"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_username/"
description: "mongoc_uri_set_username – Sets the URI's username, after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_username (mongoc_uri_t *uri, const char *username);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>username</b>: The new username.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the URI's username, after the URI has been parsed from a string. The driver authenticates with this username if the password is also set.</p> <h2>RETURNS</h2>
<p>Returns false if the option cannot be set, for example if <b>username</b> is not valid UTF-8.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
