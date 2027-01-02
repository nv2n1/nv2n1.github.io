---
title: "RDF::aREF::Encoder(3)"
name: "rdf-aref-encoder"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-aref-encoder/"
description: "RDF::aREF::Encoder – encode RDF to another RDF Encoding Form"
---

<p>RDF::aREF::Encoder – encode RDF to another RDF Encoding Form</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::aREF::Encoder;
    my $encoder = RDF::aREF::Encoder-&gt;new;
    
    # encode parts of aREF
    my $qname  = $encoder-&gt;qname('http://schema.org/Review'); # 'schema_Review'
    my $predicate = $encoder-&gt;predicate({
        type  =&gt; 'uri',
        value =&gt; 'http://www.w3.org/1999/02/22-rdf-syntax-ns#type'
    }); # 'a'
    my $object = $encoder-&gt;object({
        type  =&gt; 'literal',
        value =&gt; 'hello, world!',
        lang  =&gt; 'en'
    }); # 'hello, world!@en'
    # method also accepts RDF::Trine::Node instances
    my $object = $encoder-&gt;object( RDF::Trine::Resource-&gt;new($iri) );
    # encode RDF graphs (see also function 'encode_aref' in RDF::aREF)
    use RDF::Trine::Parser;
    my $aref = { };
    RDF::Trine::Parser-&gt;parse_file ( $base_uri, $fh, sub {
        my $s = shift;
        $encoder-&gt;triple( $s-&gt;subject, $s-&gt;predicate, $s-&gt;object, $aref );
    } );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods to encode RDF data in another RDF Encoding Form (aREF). As aREF was designed to facilitate creation of RDF data, it may be easier to create aREF &quot;by hand&quot; instead of using this module!</p> <h2>OPTIONS</h2> <h3>ns</h3>
<p>A default namespace map, given as version string of module RDF::NS for stable qNames or as instance of RDF::NS. The most recent installed version of RDF::NS is used by default. The value 0 can be used to only use required namespace mappings (rdf, rdfs, owl and xsd).</p> <h3>subject_map</h3>
<p>By default RDF graphs with common subject are encoded as aREF predicate map:</p>

<pre>   {
      _id =&gt; $subject, $predicate =&gt; $object
   }
</pre>
<p>Enable this option to always encode as aREF subject map:</p>

<pre>   {
       $subject =&gt; { $predicate =&gt; $object }
   }
</pre> <h2>METHODS</h2>
<p>Note that no syntax checking is applied, e.g. whether a given URI is a valid URI or whether a given language is a valid language tag!</p> <h3>qname( $uri )</h3>
<p>Abbreviate an URI as qName or return &quot;undef&quot;. For instance &quot;http://purl.org/dc/terms/title&quot; is abbreviated to &quot;&quot;dct_title&quot;&quot;.</p> <h3>uri( $uri )</h3>
<p>Abbreviate an URI or as qName or enclose it in angular brackets.</p> <h3>literal( $value, $language_tag, $datatype_uri )</h3>
<p>Encode a literal RDF node by either appending &quot;&quot;@&quot;&quot; and an optional language tag, or &quot;&quot;^&quot;&quot; and an datatype URI.</p> <h3>bnode( $identifier )</h3>
<p>Encode a blank node by prepending &quot;&quot;_:&quot;&quot; to its identifier.</p> <h3>subject( $subject )</h3> <h3>predicate( $predicate )</h3> <h3>object( $object )</h3>
<p>Encode an RDF subject, predicate, or object respectively. The argument must either be given as hash reference, as defined in RDF/JSON &lt;http://www.w3.org/TR/rdf-json/&gt; format (see also method &quot;as_hashref&quot; of RDF::Trine::Model), or as array reference as internally used by RDF::Trine.</p>
<p>A hash reference is expected to have the following fields:</p>
<dl> 
<dt>type</dt> 
<dd>one of &quot;uri&quot;, &quot;literal&quot; or &quot;bnode&quot; (required)</dd> 
<dt>value</dt> 
<dd>the URI of the object, its lexical value or a blank node label depending on whether the object is a uri, literal or bnode</dd> 
<dt>lang</dt> 
<dd>the language of a literal value (optional but if supplied it must not be empty)</dd> 
<dt>datatype</dt> 
<dd>the datatype URI of the literal value (optional)</dd>
</dl>
<p>An array reference is expected to consists of</p>
<ul> <li>three elements (value, language tag, and datatype uri) for literal nodes,</li> <li>two elements &quot;&quot;URI&quot;&quot; and the URI for URI nodes,</li> <li>two elements &quot;&quot;BLANK&quot;&quot; and the blank node identifier for blank nodes.</li>
</ul> <h3>triple( $subject, $predicate, $object, [, $aref ] )</h3>
<p>Encode an RDF triple, its elements given as explained for method &quot;subject&quot;, &quot;predicate&quot;, and &quot;object&quot;. If an aREF data structure is given as fourth argument, the triple is added to this structure, possibly changing an aREF predicate map to an aRef subject map. Returns &quot;undef&quot; on failure.</p> <h3>add_hashref( $aref, $rdf )</h3>
<p>Add RDF given in RDF/JSON &lt;http://www.w3.org/TR/rdf-json/&gt; format (as returned by method &quot;as_hashref&quot; in RDF::Trine::Model).</p> <h3>add_iterator( $aref, $iterator )</h3>
<p>Add a RDF::Trine::Iterator to an aREF subject map.</p>
<p><i>experimental</i></p> <h2>SEE ALSO</h2>
<p>RDF::aREF::Decoder, RDF::Trine::Node</p>
