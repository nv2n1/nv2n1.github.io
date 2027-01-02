---
title: "Catmandu::Fix::rdf_ldf_statements(3)"
name: "catmandu-fix-rdf_ldf_statements"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-rdf_ldf_statements/"
description: "Catmandu::Fix::rdf_ldf_statements – lookup an object into a LDF endpoint"
---

<p>Catmandu::Fix::rdf_ldf_statements – lookup an object into a LDF endpoint</p> <h2>SYNOPSIS</h2>
<pre><code>    # Replace a name with an array of matching VIAF records
    # name: "\"Einstein, Albert, 1879-1955\""
    rdf_ldf_statements(name,url:"http://data.linkedatafragments.org/viaf",predicate:"http://schema.org/alternateName")
    # name:
    #   - http://viaf.org/viaf/75121530</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix can be used to find at a Linked Data Fragments endpoint all subject URIs for which the object has a specific value found at a path. E.g.</p>

<pre>   rdf_ldf_statements(name,url:&quot;http://data.linkedatafragments.org/viaf&quot;)
 means, search at the endpoint http://data.linkedatafragments.org/viaf all the
 subjects for which the object is the value found in 'name', and replace the name value
 with all the found subjects.
</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt>subject</dt> 
<dd>Optional subject URI to be used in the LDF query</dd> 
<dt>predicate</dt> 
<dd>Optional predicate URI to be used in the LDF query</dd> 
<dt>url</dt> 
<dd>Required URL to the Linked Data Fragments endpoint</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
