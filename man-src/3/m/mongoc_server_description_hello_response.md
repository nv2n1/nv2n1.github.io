---
title: "mongoc_server_description_hello_response(3)"
name: "mongoc_server_description_hello_response"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_description_hello_response/"
description: "mongoc_server_description_hello_response – The client or client pool periodically runs a \"hello\" <https://www.mongodb.com/docs/manual/reference/command/hello/> command on each server, to update its view of the MongoDB..."
---

<pre><code>const bson_t *
mongoc_server_description_hello_response (
   const mongoc_server_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_server_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The client or client pool periodically runs a &quot;hello&quot; &lt;https://www.mongodb.com/docs/manual/reference/command/hello/&gt; command on each server, to update its view of the MongoDB deployment. Use mongoc_client_get_server_descriptions() and <b>mongoc_server_description_hello_response()</b> to get the most recent &quot;hello&quot; response.</p> <h2>RETURNS</h2>
<p>A reference to a BSON document, owned by the server description. The document is empty if the driver is not connected to the server.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
