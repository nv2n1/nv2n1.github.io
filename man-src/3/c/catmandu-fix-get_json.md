---
title: "Catmandu::Fix::get_json(3)"
name: "catmandu-fix-get_json"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-get_json/"
description: "Catmandu::Fix::get_json – get JSON data from an URL as fix function"
---

<p>Catmandu::Fix::get_json – get JSON data from an URL as fix function</p> <h2>SYNOPSIS</h2>
<pre><code>        # fetches a hash or array
        get_json("http://example.com/json")
        # stores it in path.key
        get_json("http://example.com/json", path: path.key)
    # add URL query parameters or URL path from config
        get_json("http://example.com/", vars: config)
    # fill URL template fields from config
        get_json("http://example.com/{name}.json", vars: config)
        # get URL or URL template from a field
        get_json(field.name)</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix provides a method to fetch JSON data from an URL. The response is added as new item or to a field of the current item.</p> <h2>OPTIONS</h2>
<p>The first argument must be an URL, an URL template, or a field where to take an URL or URL template from. Additional options include:</p>
<dl> 
<dt>path</dt> 
<dd>Field to store result JSON in. If not given or set to the empty string, the whole item is replaced by the fetched JSON response. If the first argument is a field, the same field is used as &quot;path&quot; by default.</dd> 
<dt>vars</dt> 
<dd>Field to get URL template variables, URL query parameters or an URL path expression from. This option is required if the first argument is an URL template.</dd>
</dl>
<p>The fix function also supports options &quot;dry&quot;, &quot;cache&quot;, &quot;timeout&quot;, &quot;agent&quot;, &quot;proxy&quot;, and &quot;wait&quot; as documented in Catmandu::Importer::getJSON. Options &quot;client&quot;, &quot;headers&quot;, and &quot;warn&quot; are not supported.</p>
