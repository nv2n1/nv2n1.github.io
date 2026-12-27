---
title: "mongoc_uri_set_mechanism_properties(3)"
name: "mongoc_uri_set_mechanism_properties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_mechanism_properties/"
description: "mongoc_uri_set_mechanism_properties – Replaces all the options in URI's \"authMechanismProperties\" after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_mechanism_properties (mongoc_uri_t *uri,
                                     const bson_t *properties);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>properties</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; .</li>
</ul><h2>DESCRIPTION</h2>
<p>Replaces all the options in URI's &quot;authMechanismProperties&quot; after the URI has been parsed from a string.</p> <h2>RETURNS</h2>
<p>Returns false if the option cannot be set, for example if <b>properties</b> is not valid BSON data.</p> <h2>EXAMPLE</h2> 
<pre>mongoc_uri_t *uri;
bson_t props = BSON_INITIALIZER;
uri = mongoc_uri_new (
   &quot;mongodb://user%40DOMAIN.COM:password@localhost/?authMechanism=GSSAPI&quot;
   &quot;&amp;authMechanismProperties=SERVICE_NAME:other,CANONICALIZE_HOST_NAME:true&quot;);
/* replace all options: replace service name &quot;other&quot; with &quot;my_service&quot;, unset
 * &quot;CANONICALIZE_HOST_NAME&quot; and accept its default.
 */
BSON_APPEND_UTF8 (&amp;props, &quot;SERVICE_NAME&quot;, &quot;my_service&quot;);
mongoc_uri_set_mechanism_properties (uri, &amp;props);
bson_destroy (&amp;props);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
