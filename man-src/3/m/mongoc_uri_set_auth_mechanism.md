---
title: "mongoc_uri_set_auth_mechanism(3)"
name: "mongoc_uri_set_auth_mechanism"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_auth_mechanism/"
description: "mongoc_uri_set_auth_mechanism – Sets the \"authMechanism\" URI option, such as \"SCRAM-SHA-1\" or \"GSSAPI\", after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_auth_mechanism (mongoc_uri_t *uri, const char *value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>value</b>: The new &quot;authMechanism&quot; value.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the &quot;authMechanism&quot; URI option, such as &quot;SCRAM-SHA-1&quot; or &quot;GSSAPI&quot;, after the URI has been parsed from a string.</p>
<p>Updates the option in-place if already set, otherwise appends it to the URI's <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; of options.</p> <h2>RETURNS</h2>
<p>Returns false if the option cannot be set, for example if <b>value</b> is not valid UTF-8.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
