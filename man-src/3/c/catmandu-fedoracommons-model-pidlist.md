---
title: "Catmandu::FedoraCommons::Model::pidList(3)"
name: "catmandu-fedoracommons-model-pidlist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-pidlist/"
description: "Catmandu::FedoraCommons::Model::pidList – Perl model for the Fedora 'getNextPID' REST call"
---

<p>Catmandu::FedoraCommons::Model::pidList – Perl model for the Fedora 'getNextPID' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;getNextPID()-&gt;parse_content;
  
  [
    'changeme:102'
  ]</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
