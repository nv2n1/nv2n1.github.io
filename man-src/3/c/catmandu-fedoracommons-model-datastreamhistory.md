---
title: "Catmandu::FedoraCommons::Model::datastreamHistory(3)"
name: "catmandu-fedoracommons-model-datastreamhistory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-datastreamhistory/"
description: "Catmandu::FedoraCommons::Model::datastreamHistory – Perl model for the Fedora 'getDatastreamHistory' REST call"
---

<p>Catmandu::FedoraCommons::Model::datastreamHistory – Perl model for the Fedora 'getDatastreamHistory' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;getDatastreamHistory(pid =&gt; 'demo:29', dsID =&gt; 'DC')-&gt;parse_content;
  
  {
     'pid'  =&gt; 'demo:29' ,
     'dsID' =&gt; 'DC',
     'profile' =&gt; [
        {
        'dsLabel' =&gt; 'Dublin Core Record for this object' ,
        'dsVersionID' =&gt; 'DC1.0' ,
        'dsCreateDate' =&gt; '2008-07-02T05:09:43.234Z' ,
        'dsState' =&gt; 'A' ,
        'dsMIME' =&gt; 'text/xml' ,
        'dsFormatURI' =&gt; 'http://www.openarchives.org/OAI/2.0/oai_dc/' ,
        'dsControlGroup' =&gt; 'X' ,
        'dsSize' =&gt; 626,
        'dsVersionable' =&gt; 'true' ,
        'dsInfoType' =&gt; '' ,
        'dsLocation' =&gt; 'demo:29+DC+DC1.0' ,
        'dsLocationType' =&gt; '' ,
        'dsChecksumType' =&gt; 'DISABLED' ,
        'dsChecksum' =&gt; 'none' ,
        }
     ]
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
