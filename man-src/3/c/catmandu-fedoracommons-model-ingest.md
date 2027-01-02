---
title: "Catmandu::FedoraCommons::Model::ingest(3)"
name: "catmandu-fedoracommons-model-ingest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-ingest/"
description: "Catmandu::FedoraCommons::Model::ingest – Perl model for the Fedora 'ingest' REST call"
---

<p>Catmandu::FedoraCommons::Model::ingest – Perl model for the Fedora 'ingest' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;ingest(pid =&gt; 'demo:40', file =&gt; 't/obj_demo_40.zip', format =&gt; 'info:fedora/fedora-system:ATOMZip-1.1')-&gt;parse_content;
  
  {
    'pid' =&gt; 'demo:40'
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
