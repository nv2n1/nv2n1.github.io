---
title: "Catmandu::Fix::aref_query(3)"
name: "catmandu-fix-aref_query"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-aref_query/"
description: "Catmandu::Fix::aref_query – copy values of RDF in aREF to a new field"
---

<p>Catmandu::Fix::aref_query – copy values of RDF in aREF to a new field</p> <h2>SYNOPSIS</h2>
<p>In Catmandu Fix language</p><pre><code>    aref_query( dc_title =&gt; title )
    aref_query( query =&gt; 'dc_title', field =&gt; 'title' )
    aref_query( 'http://example.org/subject', dc_title =&gt; title )</code></pre><p>In Perl code</p><pre><code>    use Catmandu::Fix::aref_query as =&gt; 'my_query';
    use RDF::aREF;
    
    my $rdf = encode_aref("example.ttl"); 
    my_query( $rdf, dc_title =&gt; 'title' );</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Fix can be used to map values of imported RDF, given in aREF &lt;http://gbv.github.io/aREF/&gt; structure</p> <h2>ARGUMENTS</h2>
<dl> 
<dt>subject</dt> 
<dd>Optional subject URI (first argument). By default, the fields &quot;_uri&quot; and &quot;_uri&quot; are used.</dd> 
<dt>query</dt> 
<dd>aREF query expression (first or second argument)</dd> 
<dt>path</dt> 
<dd>Field name to map RDF data to (last argument). Existing values are also kept.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Function &quot;aref_query&quot; in RDF::aREF</p>
