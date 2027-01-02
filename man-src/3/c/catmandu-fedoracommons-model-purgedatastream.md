---
title: "Catmandu::FedoraCommons::Model::purgeDatastream(3)"
name: "catmandu-fedoracommons-model-purgedatastream"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-purgedatastream/"
description: "Catmandu::FedoraCommons::Model::purgeDatastream – Perl model for the Fedora 'purgeDatastream' REST call"
---

<p>Catmandu::FedoraCommons::Model::purgeDatastream – Perl model for the Fedora 'purgeDatastream' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;purgeDatastream(pid =&gt; 'demo:29', dsID =&gt; 'TEST')-&gt;parse_content;
  
  [
            '2013-02-08T10:18:21.019Z'
  ];</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
