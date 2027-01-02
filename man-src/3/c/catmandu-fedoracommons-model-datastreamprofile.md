---
title: "Catmandu::FedoraCommons::Model::datastreamProfile(3)"
name: "catmandu-fedoracommons-model-datastreamprofile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-datastreamprofile/"
description: "Catmandu::FedoraCommons::Model::datastreamProfile – Perl model for the Fedora 'addDatastream', 'getDatastream', 'modifyDatastream','setDatastreamState' and 'setDatastreamVersionable' REST call"
---

<p>Catmandu::FedoraCommons::Model::datastreamProfile – Perl model for the Fedora 'addDatastream', 'getDatastream', 'modifyDatastream','setDatastreamState' and 'setDatastreamVersionable' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;getDatastream(pid =&gt; 'demo:29', dsID =&gt; 'DC')-&gt;parse_content;
  
  {
     'pid'  =&gt; 'demo:29' ,
     'dsID' =&gt; 'DC',
     'dateTime' =&gt; '2008-07-02T05:09:43.234Z' ,
     'profile' =&gt; {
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
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
