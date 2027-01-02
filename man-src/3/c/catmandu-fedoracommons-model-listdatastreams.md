---
title: "Catmandu::FedoraCommons::Model::listDatastreams(3)"
name: "catmandu-fedoracommons-model-listdatastreams"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-listdatastreams/"
description: "Catmandu::FedoraCommons::Model::listDatastreams – Perl model for the Fedora 'listDatastreams' REST call"
---

<p>Catmandu::FedoraCommons::Model::listDatastreams – Perl model for the Fedora 'listDatastreams' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;listDatastreams(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
    'pid'     =&gt; 'demo:29' ,
    'baseURL' =&gt; 'http://localhost:8080/fedora/' ,
    'datastream' =&gt; [
        {
          'dsid'  =&gt; 'DC' ,
          'label' =&gt; 'Dublin Core Record for this object' ,
          'mimeType' =&gt; 'text/xml' ,
        }, 
        {
          'dsid'  =&gt; 'RELS-EXT' ,
          'label' =&gt; 'RDF Statements about this object' ,
          'mimeType' =&gt; 'application/rdf+xml' ,
        },
        {
          'dsid'  =&gt; 'url' ,
          'label' =&gt; 'Thorny\'s Coliseum high jpg image' ,
          'mimeType' =&gt; 'text/xml' ,
        },
    ] ,
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
