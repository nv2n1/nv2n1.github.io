---
title: "Catmandu::FedoraCommons::Model::addRelationship(3)"
name: "catmandu-fedoracommons-model-addrelationship"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-addrelationship/"
description: "Catmandu::FedoraCommons::Model::addRelationship – Perl model for the Fedora 'addRelationship' REST call"
---

<p>Catmandu::FedoraCommons::Model::addRelationship – Perl model for the Fedora 'addRelationship' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;addRelationship(pid =&gt; 'demo:29' , relation =&gt; [ 'info:fedora/demo:29' , 'http://my.org/name' , 'Peter'])-&gt;parse_content;
  
  Returns 1 on success.</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
