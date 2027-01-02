---
title: "Catmandu::FedoraCommons::Model::modifyObject(3)"
name: "catmandu-fedoracommons-model-modifyobject"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-modifyobject/"
description: "Catmandu::FedoraCommons::Model::modifyObject – Perl model for the Fedora 'modifyObject' REST call"
---

<p>Catmandu::FedoraCommons::Model::modifyObject – Perl model for the Fedora 'modifyObject' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;modifyObject(pid =&gt; 'demo:29' , state =&gt; 'I')-&gt;parse_content;
  
  {
    'date' =&gt; '2013-02-08T10:09:09.273Z'
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
