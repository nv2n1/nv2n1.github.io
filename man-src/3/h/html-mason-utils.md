---
title: "HTML::Mason::Utils(3)"
name: "html-mason-utils"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-mason-utils/"
description: "HTML::Mason::Utils – Publicly available functions useful outside of Mason"
---

<p>HTML::Mason::Utils – Publicly available functions useful outside of Mason</p> <h2>DESCRIPTION</h2>
<p>The functions in this module are useful when you need to interface code you have written with Mason.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>data_cache_namespace ($comp_id)</dt> 
<dd>Given a component id, this method returns its default &quot;Cache::Cache&quot; namespace. This can be useful if you want to access the cached data outside of Mason. <p>With a single component root, the component id is just the component path. With multiple component roots, the component id is &quot;key&quot;/&quot;path&quot;, where &quot;key&quot; is the key corresponding to the root that the component falls under.</p> </dd> 
<dt>cgi_request_args ($cgi, $method)</dt> 
<dd>This function expects to receive a &quot;CGI.pm&quot; object and the request method (GET, POST, etc). Given these two things, it will return a hash in list context or a hashref in scalar context. The hash(ref) will contain all the arguments passed via the CGI request. The keys will be argument names and the values will be either scalars or array references.</dd>
</dl>
