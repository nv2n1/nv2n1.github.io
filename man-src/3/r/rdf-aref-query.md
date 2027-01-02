---
title: "RDF::aREF::Query(3)"
name: "rdf-aref-query"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-aref-query/"
description: "RDF::aREF::Query – aREF query expression"
---

<p>RDF::aREF::Query – aREF query expression</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rdf = {
        'http://example.org/book' =&gt; {
            dct_creator =&gt; [
                'http://example.org/alice', 
                'http://example.org/bob'
            ]
        },
        'http://example.org/alice' =&gt; {
            foaf_name =&gt; "Alice"
        },
        'http://example.org/bob' =&gt; {
            foaf_name =&gt; "Bob"
        }
    };
    my $getnames = RDF::aREF::Query-&gt;new( 
        query =&gt; 'dct_creator.foaf_name' 
    );
    my @names = $getnames-&gt;apply( $rdf, 'http://example.org/boo' );
    $getnames-&gt;query; # 'dct_creator.foaf_name'
    use RDF::aREF qw(aref_query_map);
    my $record = aref_query_map( $rdf, $publication, {
        'dct_creator@' =&gt; 'creator',
        'dct_creator.foaf_name' =&gt; 'creator',
    });</code></pre><h2>DESCRIPTION</h2>
<p>Implements aREF query &lt;http://gbv.github.io/aREF/aREF.html#aref-query&gt;, a query language to access strings and nodes from agiven RDF graph.</p>
<p>See also functions &quot;aref_query&quot; and &quot;aref_query_map&quot; in RDF::aREF for convenient application.</p> <h2>CONFIGURATION</h2>
<p>The constructor expects the following options:</p>
<dl> 
<dt>query</dt> 
<dd>aREF query &lt;http://gbv.github.io/aREF/aREF.html#aref-query&gt; expression</dd> 
<dt>decoder</dt> 
<dd>Instance of RDF::aREF::Decoder to map qNames to URIs. A new instance is created unless given.</dd> 
<dt>ns</dt> 
<dd>Optional namespace map (RDF::NS), passed to the constructor of RDF::aREF::Decoder if no decoder is given.</dd>
</dl>  <h2>apply( $graph [, $origin ] )</h2>
<p>Perform the query on a given RDF graph. The graph can be given as aREF structure (subject map or predicate map) or as instance of RDF::Trine::Model. An origin subject node must be provided unless the RDF graph is provided as predicate map &lt;http://gbv.github.io/aREF/aREF.html#predicate-maps&gt;.</p> <h2>query</h2>
<p>Returns the aREF query expression</p> <h2>SEE ALSO</h2>
<p>Use SPARQL for more complex queries, e.g. with RDF::Trine::Store::SPARQL.</p>
