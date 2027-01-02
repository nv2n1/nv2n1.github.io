---
title: "Catmandu::FedoraCommons::Model::purgeObject(3)"
name: "catmandu-fedoracommons-model-purgeobject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-purgeobject/"
description: "Catmandu::FedoraCommons::Model::purgeObject – Perl model for the Fedora 'purgeObject' REST call"
---

<p>Catmandu::FedoraCommons::Model::purgeObject – Perl model for the Fedora 'purgeObject' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;purgeObject(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
    'date' =&gt; '2013-02-08T10:09:09.273Z'
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
