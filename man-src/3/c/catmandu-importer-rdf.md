---
title: "Catmandu::Importer::RDF(3)"
name: "catmandu-importer-rdf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-rdf/"
description: "Catmandu::Importer::RDF – parse RDF data"
---

<p>Catmandu::Importer::RDF – parse RDF data</p> <h2>SYNOPSIS</h2>
<p>Command line client "catmandu":</p><pre><code>  catmandu convert RDF --url http://d-nb.info/gnd/4151473-7 to YAML
  catmandu convert RDF --file rdfdump.ttl to JSON
  # Parse the input into on JSON document per triplet. This is the
  # most memory efficient (and fastest) way to parse RDF input.
  catmandu convert RDF --triples 1 --file rdfdump.ttl to JSON
  # Transform back into NTriples (conversions to and from triples is the
  # most efficient way to process RDF)
  catmandu convert RDF --triples 1 --file rdfdump.ttl to RDF --type NTriples
  # Query a SPARQL endpoint
  catmandu convert RDF --url http://dbpedia.org/sparql
                       --sparql "SELECT ?film WHERE { ?film dct:subject &lt;http://dbpedia.org/resource/Category:French_films&gt; }"
  catmandu convert RDF --url http://example.org/sparql --sparql query.rq
  # Query a Linked Data Fragment endpoint
  catmandu convert RDF --url http://fragments.dbpedia.org/2014/en
                       --sparql "SELECT ?film WHERE { ?film dct:subject &lt;http://dbpedia.org/resource/Category:French_films&gt; }"</code></pre><p>In Perl code:</p><pre><code>    use Catmandu::Importer::RDF;
    my $url = "http://dx.doi.org/10.2474/trol.7.147";
    my $rdf = Catmandu::Importer::RDF-&gt;new( url =&gt; $url )-&gt;first;</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer can be use to import RDF data from URLs, files or input streams, SPARQL endpoints, and Linked Data Fragment endpoints.</p>
<p>By default an RDF graph is imported as single item in aREF format (see RDF::aREF).</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>url</dt> 
<dd>URL to retrieve RDF from.</dd> 
<dt>type</dt> 
<dd>RDF serialization type (e.g. &quot;ttl&quot; for RDF/Turtle).</dd> 
<dt>base</dt> 
<dd>Base URL. By default derived from the URL or file name.</dd> 
<dt>ns</dt> 
<dd>Use default namespace prefixes as provided by RDF::NS to abbreviate predicate and datatype URIs. Set to 0 to disable abbreviating URIs. Set to a specific date to get stable namespace prefix mappings.</dd> 
<dt>triples</dt> 
<dd>Import each RDF triple as one aREF subject map (default) or predicate map (option &quot;predicate_map&quot;), if enabled. This is the most efficient way to process large input files. All the processing can be streamed.</dd> 
<dt>predicate_map</dt> 
<dd>Import RDF as aREF predicate map, if possible.</dd> 
<dt>file</dt> 
 
<dt>fh</dt> 
 
<dt>encoding</dt> 
 
<dt>fix</dt> 
<dd>Default configuration options of Catmandu::Importer.</dd> 
<dt>sparql</dt> 
<dd>The SPARQL query to be executed on the URL endpoint (currectly only SELECT is supported). The query can be supplied as string or as filename. The importer tries to automatically add missing PREFIX statements from the default namespace prefixes.</dd> 
<dt>sparql_result</dt> 
<dd>Encoding of SPARQL result values. With &quot;aref&quot;, query results are encoded in aREF format, with URIs in &quot;&lt;&quot; and &quot;&gt;&quot; (no qNames) and literal nodes appended by &quot;@&quot; and optional language code. By default (value &quot;simple&quot;), all RDF nodes are simplfied to their literal form.</dd> 
<dt>cache</dt> 
<dd>Set to a true value to cache repeated URL responses in a CHI based backend.</dd> 
<dt>cache_options</dt> 
<dd>Provide the CHI based options for caching result sets. By default a memory store of 1MB size is used. This is equal to:  <pre>    Catamandu::Importer::RDF-&gt;new( ...,
        cache =&gt; 1,
        cache_options =&gt; {
            driver =&gt; 'Memory',
            global =&gt; 1,
            max_size =&gt; 1024*1024
        });
    </pre> </dd> 
<dt>speed</dt> 
<dd>If set to a true value, then write RDF file processing speed on the STDERR as number of triples parsed per second.</dd>
</dl> <h2>METHODS</h2>
<p>See Catmandu::Importer.</p> <h2>SEE ALSO</h2>
<p>RDF::Trine::Store, RDF::Trine::Parser</p>
