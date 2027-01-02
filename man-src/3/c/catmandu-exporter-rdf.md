---
title: "Catmandu::Exporter::RDF(3)"
name: "catmandu-exporter-rdf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-exporter-rdf/"
description: "Catmandu::Exporter::RDF – serialize RDF data"
---

<p>Catmandu::Exporter::RDF – serialize RDF data</p> <h2>SYNOPSIS</h2>
<p>In Perl code:</p><pre><code>    use Catmandu -all;
    my $exporter = exporter('RDF',
        file =&gt; 'export.rdf',
        type =&gt; 'XML',
        fix  =&gt; 'rdf.fix'
    );
    $exporter-&gt;add( $aref ); # pass RDF data in aREF encoding
    $exporter-&gt;commit;</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Exporter exports RDF data in different RDF serializations.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>file</dt> 
 
<dt>fh</dt> 
 
<dt>encoding</dt> 
 
<dt>fix</dt> 
<dd>Default configuration options of Catmandu::Exporter. The option &quot;fix&quot; is supported as derived from Catmandu::Fixable. For every &quot;add&quot; or for every item in &quot;add_many&quot; the given fixes will be applied first.</dd> 
<dt>type</dt> 
<dd>A serialization form can be set with option &quot;type&quot; with default value &quot;NTriples&quot;. The option must refer to a subclass of RDF::Trine::Serializer, for instance &quot;Turtle&quot; for RDF/Turtle with RDF::Trine::Serializer::Turtle. The first letter is transformed uppercase, so &quot;format =&gt; 'turtle'&quot; will work as well. In addition there are aliases &quot;ttl&quot; for &quot;Turtle&quot;, &quot;n3&quot; for &quot;Notation3&quot;, &quot;xml&quot; and &quot;XML&quot; for &quot;RDFXML&quot;, &quot;json&quot; for &quot;RDFJSON&quot;. <p>When the option &quot;type&quot; is set to 'NTriples' the export can be streamed in all other cases the results are exported in bulk after commit().</p> </dd> 
<dt>ns</dt> 
<dd>The option &quot;ns&quot; can refer to an instance of or to a constructor argument of RDF::NS. Use a fixed date, such as &quot;20130816&quot; to make sure your URI namespace prefixes are stable.</dd>
</dl> <h2>METHODS</h2>
<p>See also Catmandu::Exporter.</p> <h3>add( ... )</h3>
<p>RDF data is added given in <b>another RDF Encoding Form (aREF)</b> as implemented with RDF::aREF and defined at &lt;http://github.com/gbv/aref&gt;.</p> <h3>count</h3>
<p>Returns the number of times &quot;add&quot; has been called. In contrast to other Catmandu exporters, this does not reflect the number of exporter records because RDF data is always merged to one RDF graph.</p> <h3>uri( $uri )</h3>
<p>Expand and abbreviated with RDF::NS. For instance &quot;&quot;dc:title&quot;&quot; is expanded to &quot;&quot;http://purl.org/dc/elements/1.1/title&quot;&quot;.</p> <h2>SEE ALSO</h2>
<p>Serialization is based on RDF::Trine::Serializer.</p>
