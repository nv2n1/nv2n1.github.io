---
title: "Catmandu::Importer::CrossRef(3)"
name: "catmandu-importer-crossref"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-crossref/"
description: "Catmandu::Importer::CrossRef – Package that imports data form CrossRef API"
---

<p>Catmandu::Importer::CrossRef – Package that imports data form CrossRef API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::Importer::CrossRef;
  my %attrs = (
    doi =&gt; '&lt;doi&gt;',
    usr =&gt; '&lt;your-crossref-username&gt;',
    pwd =&gt; '&lt;your-crossref-password&gt;',
    fmt =&gt; '&lt;xsd_xml | unixref | unixsd | info&gt;'
  );
  my $importer = Catmandu::Importer::CrossRef-&gt;new(%attrs);
  my $n = $importer-&gt;each(sub {
    my $hashref = $_[0];
    # do something here
  });</code></pre><h2>DESCRIPTION</h2>
<p>This Catmandu::Importer imports data from the CrossRef API given a DOI.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>base</dt> 
<dd>Base url of the API. Default is to &lt;http://doi.crossref.org/search/doi&gt;.</dd> 
<dt>doi</dt> 
<dd>Required. The DOI you want data about.</dd> 
<dt>usr</dt> 
<dd>Required. Your CrossRef username. Register first!</dd> 
<dt>fmt</dt> 
<dd>The optional output format. Default is unixref &lt;http://help.crossref.org/unixref-query-result-format&gt;. Other possible values are unixsd &lt;http://help.crossref.org/unixsd&gt;, and xsd_xml &lt;http://help.crossref.org/deprecated_q&gt; (deprecated).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Importer::DOI is an older version of this module.</p>
<p>CrossRef also provides DOI data in RDF, which can be imported with Catmandu::RDF:</p>

<pre>    use Catmandu::Importer::RDF;
    my $doi = &quot;10.2474/trol.7.147&quot;;
    my $url = &quot;http://dx.doi.org/$doi&quot;; 
    my $rdf = Catmandu::Importer::RDF-&gt;new( url =&gt; $url )-&gt;first;
</pre>
