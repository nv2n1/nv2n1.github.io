---
title: "mongoc_uri_set_password(3)"
name: "mongoc_uri_set_password"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_password/"
description: "mongoc_uri_set_password – Sets the URI's password, after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_password (mongoc_uri_t *uri, const char *password);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>password</b>: The new password.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the URI's password, after the URI has been parsed from a string. The driver authenticates with this password if the username is also set.</p> <h2>RETURNS</h2>
<p>Returns false if the option cannot be set, for example if <b>password</b> is not valid UTF-8.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
