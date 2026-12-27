---
title: "mongoc_uri_new_with_error(3)"
name: "mongoc_uri_new_with_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_new_with_error/"
description: "mongoc_uri_new_with_error – Parses a string containing a MongoDB style URI connection string."
---

<pre><code>mongoc_uri_t *
mongoc_uri_new_with_error (const char *uri_string,
                           bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri_string</b>: A string containing a URI.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Parses a string containing a MongoDB style URI connection string.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_uri_t if successful. Otherwise <b>NULL</b> populating <b>error</b> with the error description.</p>
<p><b>Warning:</b></p> <p>Failure to handle the result of this function is a programming error.</p><h2>EXAMPLES</h2>
<p>Examples of some valid MongoDB connection strings can be seen below.</p>
<p><b>&quot;mongodb://localhost/&quot;</b></p>
<p><b>&quot;mongodb://localhost/?replicaSet=myreplset&quot;</b></p>
<p><b>&quot;mongodb://myuser:mypass@localhost/&quot;</b></p>
<p><b>&quot;mongodb://kerberosuser%40EXAMPLE.COM@example.com/?authMechanism=GSSAPI&quot;</b></p>
<p><b>&quot;mongodb://[::1]:27017/&quot;</b></p>
<p><b>&quot;mongodb://10.0.0.1:27017,10.0.0.1:27018,[::1]:27019/?tls=true&quot;</b></p>
<p><b>&quot;mongodb://%2Ftmp%2Fmongodb-27017.sock&quot;</b></p>
<p><b>&quot;mongodb://user:pass@%2Ftmp%2Fmongodb-27017.sock&quot;</b></p>
<p><b>&quot;mongodb://localhost,[::1]/mydb?authSource=mydb&quot;</b></p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
