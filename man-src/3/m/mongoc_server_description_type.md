---
title: "mongoc_server_description_type(3)"
name: "mongoc_server_description_type"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_description_type/"
description: "mongoc_server_description_type – This function returns a string, one of the server types defined in the Server Discovery And Monitoring Spec:"
---

<pre><code>const char *
mongoc_server_description_type (const mongoc_server_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_server_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns a string, one of the server types defined in the Server Discovery And Monitoring Spec:</p> <ul> <li>Standalone</li> <li>Mongos</li> <li>PossiblePrimary</li> <li>LoadBalancer</li> <li>RSPrimary</li> <li>RSSecondary</li> <li>RSArbiter</li> <li>RSOther</li> <li>RSGhost</li> <li>Unknown</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
