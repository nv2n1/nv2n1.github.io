---
title: "Catmandu::FedoraCommons::Model::getRelationships(3)"
name: "catmandu-fedoracommons-model-getrelationships"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-getrelationships/"
description: "Catmandu::FedoraCommons::Model::getRelationships – Perl model for the Fedora 'getRelationships' REST call"
---

<p>Catmandu::FedoraCommons::Model::getRelationships – Perl model for the Fedora 'getRelationships' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;getRelationships(pid =&gt; 'demo:29')-&gt;parse_content;
  
  Returns a RDF::Trine::Model model</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons RDF::Trine::Model</p>
