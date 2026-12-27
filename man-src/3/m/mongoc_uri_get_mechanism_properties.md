---
title: "mongoc_uri_get_mechanism_properties(3)"
name: "mongoc_uri_get_mechanism_properties"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_mechanism_properties/"
description: "mongoc_uri_get_mechanism_properties – Fetches the \"authMechanismProperties\" options set on this mongoc_uri_t."
---

<pre><code>bool
mongoc_uri_get_mechanism_properties (const mongoc_uri_t *uri,
                                     bson_t *properties /* OUT */);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>properties</b>: An uninitialized <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>Fetches the &quot;authMechanismProperties&quot; options set on this mongoc_uri_t. The out-parameter <b>properties</b> should be an uninitialized, stack-allocated <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;. It is statically initialized with <b>bson_init_static()</b> &lt;https://www.mongoc.org/libbson/current/bson_init_static.html&gt; to point to the internal data of <b>uri</b>, so its contents must not be modified and it becomes invalid after <b>uri</b> is destroyed.</p> <h2>RETURNS</h2>
<p>If no &quot;authMechanismProperties&quot; have been set on <b>uri</b>, this functions returns false and <b>properties</b> remains uninitialized.</p> <h2>EXAMPLE</h2> 
<pre>mongoc_uri_t *uri;
bson_t props;
uri = mongoc_uri_new (
   &quot;mongodb://user%40DOMAIN.COM:password@localhost/?authMechanism=GSSAPI&quot;
   &quot;&amp;authMechanismProperties=SERVICE_NAME:other,CANONICALIZE_HOST_NAME:true&quot;);
if (mongoc_uri_get_mechanism_properties (uri, &amp;props)) {
   char *json = bson_as_canonical_extended_json (&amp;props, NULL);
   printf (&quot;%s\n&quot;, json);
   bson_free (json);
} else {
   printf (&quot;No authMechanismProperties.\n&quot;);
}
</pre>
<p>This code produces the output:</p> 
<pre>{ &quot;SERVICE_NAME&quot; : &quot;other&quot;, &quot;CANONICALIZE_HOST_NAME&quot; : &quot;true&quot; }
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
