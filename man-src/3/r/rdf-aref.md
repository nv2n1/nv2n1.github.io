---
title: "RDF::aREF(3)"
name: "rdf-aref"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-aref/"
description: "RDF::aREF – Another RDF Encoding Form"
---

<p>RDF::aREF – Another RDF Encoding Form</p> <h2>SYNOPSIS</h2>
<pre><code>    use RDF::aREF;
    my $rdf = {
      _id       =&gt; 'http://example.com/people#alice',
      foaf_name =&gt; 'Alice Smith',
      foaf_age  =&gt; '42^xsd_integer',
      foaf_homepage =&gt; [
         { 
           _id =&gt; 'http://personal.example.org/',
           dct_modified =&gt; '2010-05-29^xsd_date',
         },
        'http://work.example.com/asmith/',
      ],
      foaf_knows =&gt; {
        dct_description =&gt; 'a nice guy@en',
      },
    };
    decode_aref( $rdf,
        callback =&gt; sub {
            my ($subject, $predicate, $object, $language, $datatype) = @_;
            ...
        }
    );
    
    my @lastmod = aref_query $rdf, 'foaf_homepage.dct_modified^';
    my $model = RDF::Trine::Model-&gt;new;
    decode_aref( $rdf, callback =&gt; $model );
    print RDF::Trine::Serializer-&gt;new('Turtle')-&gt;serialize_model_to_string($model);
    my $model = RDF::Trine::Model-&gt;new;
    RDF::Trine::Parser-&gt;parse_url_into_model($url, $model);
    my $aref = encode_aref $model;</code></pre><h2>DESCRIPTION</h2>
<p><b>aREF</b> (another RDF Encoding Form &lt;http://gbv.github.io/aREF/&gt;) is an encoding of RDF graphs in form of arrays, hashes, and Unicode strings. This module provides methods for decoding from aREF data to RDF triples (RDF::aREF::Decoder), for encoding RDF data in aREF (RDF::aREF::Encoder), and for querying parts of an RDF graph (RDF::aREF::Query).</p> <h2>WARNING</h2>
<p><b>aREF</b> has been an attempt to solve problems that meanwhile have largely been solved by JSON-LD &lt;https://json-ld.org/&gt;. Despite aRef having its own benefits, please consider using a more established technology (JSON-LD) instead!</p> <h2>EXPORTED FUNCTIONS</h2>
<p>The following functions are exported by default.</p> <h3>decode_aref $aref [, %options ]</h3>
<p>Decodes an aREF document given as hash reference with RDF::aREF::Decoder. Equivalent to &quot;RDF::aREF::Decoder-&gt;new(%options)-&gt;decode($aref)&quot;.</p> <h3>encode_aref $graph [, %options ]</h3>
<p>Construct an aREF subject mapfrom an RDF graph. The RDF::aREF::Encoder for possible options. The $graph can be supplied as:</p>
<ul> <li>instance of RDF::Trine::Model</li> <li>instance of RDF::Trine::Model::Iterator</li> <li>an URL or a filename (only if RDF::Trine is installed)</li> <li>instance of Attean::API::TripleIterator (experimental)</li> <li>instance of Attean::API::TripleStore (experimental)</li> <li>hash reference with RDF/JSON &lt;http://www.w3.org/TR/rdf-json/&gt; format (as returned by method &quot;as_hashref&quot; in RDF::Trine::Model)</li>
</ul> <h3>aref_query $graph, [ $origin ], @queries</h3>
<p>Query parts of an aREF data structure by aREF query expressions &lt;http://gbv.github.io/aREF/aREF.html#aref-query&gt; and return a list. See RDF::aREF::Query for details.</p> <h3>aref_query_map( $graph, [ $origin ], $query_map )</h3>
<p>Map parts of an aREF data structure to a flat key-value structure.</p> <h2>SEE ALSO</h2>
<ul> <li>aREF is specified at &lt;http://github.com/gbv/aREF&gt;.</li> <li>See Catmandu::RDF for an application of this module.</li> <li>Usee RDF::Trine for more elaborated handling of RDF data in Perl.</li> <li>See RDF::YAML for a similar (outdated) RDF encoding in YAML.</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Jakob Voss, 2014-</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
