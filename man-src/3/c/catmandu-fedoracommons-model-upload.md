---
title: "Catmandu::FedoraCommons::Model::upload(3)"
name: "catmandu-fedoracommons-model-upload"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-upload/"
description: "Catmandu::FedoraCommons::Model::upload – Perl model for the Fedora 'upload' REST call"
---

<p>Catmandu::FedoraCommons::Model::upload – Perl model for the Fedora 'upload' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;upload(file =&gt; 't/marc.xml')-&gt;parse_content;
  
  {
    'id' =&gt; 'upload://11'
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
