---
title: "mongoc_server_api_deprecation_errors(3)"
name: "mongoc_server_api_deprecation_errors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_deprecation_errors/"
description: "mongoc_server_api_deprecation_errors – Set whether or not to error on commands that are deprecated in this API version."
---

<pre><code>void
mongoc_server_api_deprecation_errors (mongoc_server_api_t *api,
                                      bool deprecation_errors);</code></pre><p>Set whether or not to error on commands that are deprecated in this API version.</p><h2>PARAMETERS</h2> <ul> <li><b>api</b>: A mongoc_server_api_t.</li> <li><b>deprecation_errors</b>: Whether or not to error on commands that are deprecated.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
