---
title: "Catmandu::FedoraCommons::Model::getObjectHistory(3)"
name: "catmandu-fedoracommons-model-getobjecthistory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-getobjecthistory/"
description: "Catmandu::FedoraCommons::Model::getObjectHistory – Perl model for the Fedora 'getObjectHistory' REST call"
---

<p>Catmandu::FedoraCommons::Model::getObjectHistory – Perl model for the Fedora 'getObjectHistory' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;getObjectHistory(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
    'pid'     =&gt; 'demo:29' ,
    'objectChangeDate' =&gt; [
        '2008-07-02T05:09:43.234Z' ,
        '2013-02-07T18:42:24.672Z' ,
    ] ,
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
