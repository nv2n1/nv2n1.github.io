---
title: "mongoc_server_api_version_from_string(3)"
name: "mongoc_server_api_version_from_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_version_from_string/"
description: "mongoc_server_api_version_from_string – Given a string version, populates out with the equivalent mongoc_server_api_version_t if version represents a valid API version."
---

<pre><code>bool
mongoc_server_api_version_from_string (const char *version,
                                       mongoc_server_api_version_t *out);</code></pre><p>Given a string version, populates out with the equivalent mongoc_server_api_version_t if version represents a valid API version.</p><h2>PARAMETERS</h2> <ul> <li><b>version</b>: A string representing the version identifier.</li> <li><b>out</b>: A pointer to a mongoc_server_api_version_t.</li>
</ul><h2>RETURNS</h2>
<p>True on success, false on failure. On success, <b>out</b> is populated with the converted version string. On failure, <b>out</b> is not altered.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
