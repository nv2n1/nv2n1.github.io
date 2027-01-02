---
title: "Catmandu::FedoraCommons::Model::getDatastreamDissemination(3)"
name: "catmandu-fedoracommons-model-getdatastreamdissemination"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-getdatastreamdissemination/"
description: "Catmandu::FedoraCommons::Model::getDatastreamDissemination – Perl model for the Fedora 'getDatastreamDissemination' or 'getDissemination' REST call"
---

<p>Catmandu::FedoraCommons::Model::getDatastreamDissemination – Perl model for the Fedora 'getDatastreamDissemination' or 'getDissemination' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;purgeDatastream(pid =&gt; 'demo:29', dsID =&gt; 'TEST')-&gt;parse_content;
  
  Returns the bytes returned.</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
