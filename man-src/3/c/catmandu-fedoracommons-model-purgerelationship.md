---
title: "Catmandu::FedoraCommons::Model::purgeRelationship(3)"
name: "catmandu-fedoracommons-model-purgerelationship"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-purgerelationship/"
description: "Catmandu::FedoraCommons::Model::purgeRelationship – Perl model for the Fedora 'purgeRelationship' REST call"
---

<p>Catmandu::FedoraCommons::Model::purgeRelationship – Perl model for the Fedora 'purgeRelationship' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;purgeRelationship(pid =&gt; 'demo:29' , relation =&gt; [ 'info:fedora/demo:29' , 'http://my.org/name' , 'Peter'])-&gt;parse_content;
  
  {
    'purged' =&gt; 'upload://11'
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
