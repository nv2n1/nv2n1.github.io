---
title: "Catmandu::RDF(3)"
name: "catmandu-rdf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-rdf/"
description: "Catmandu::RDF – Modules for handling RDF data within the Catmandu framework"
---

<p>Catmandu::RDF – Modules for handling RDF data within the Catmandu framework</p> <h2>SYNOPSIS</h2>
<p>Command line client "catmandu":</p><pre><code>  catmandu convert RDF --url http://dx.doi.org/10.2474/trol.7.147
                       --fix 'aref_query(dct_title,title)' to YAML
  catmandu convert RDF --file rdfdump.ttl to RDF --type turtle
  # For big file the only efficient option to convert RDF is by
  # transforming the input stream into triples and writing to NTriples
  # in the output
  catmandu convert convert RDF --triples 1 --type ttl to RDF --type NTriples &lt; rdfdump.ttl</code></pre><p>See documentation of modules for more examples.</p><h2>DESCRIPTION</h2>
<p>Catmandu::RDF contains modules for handling RDF data within the Catmandu framework. RDF data is encoded/decoded in aREF &lt;http://gbv.github.io/aREF/&gt; as implemented with RDF::aREF. Please keep in mind that RDF is a graph-based data structuring format with specialized technologies such as SPARQL and triple stores. Using Catmandu::RDF to transform RDF to RDF (e.g. conversion from one RDF serialization to another) is possible but probably less performant than decent RDF tools. Catmandu::RDF, however, is more conventient to convert between RDF and other data formats.</p> <h2>AVAILABLE MODULES</h2>
<dl> 
<dt>Catmandu::Exporter::RDF</dt> 
<dd>Serialize RDF data (as RDF/XML, RDF/JSON, Turtle, NTriples, RDFa...)</dd> 
<dt>Catmandu::Importer::RDF</dt> 
<dd>Parse RDF data (RDF/XML, RDF/JSON, Turtle, NTriples...) or import from a SPARQL endpoint</dd> 
<dt>Catmandu::Fix::aref_query</dt> 
<dd>Copy values of RDF data in aREF format to a new field</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is based on Catmandu, RDF::aREF, RDF::Trine, and RDF::NS.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Jakob Voß, 2014-</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<p>Jakob Voß, Patrick Hochstenbach</p>
