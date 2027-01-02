---
title: "Catmandu::FedoraCommons::Model::export(3)"
name: "catmandu-fedoracommons-model-export"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-export/"
description: "Catmandu::FedoraCommons::Model::export – Perl model for the Fedora 'export' and 'getObjectXML' REST call"
---

<p>Catmandu::FedoraCommons::Model::export – Perl model for the Fedora 'export' and 'getObjectXML' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;export(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
     'pid'  =&gt; 'demo:29' ,
     'version' =&gt; '1.1',
     'objectProperties' =&gt; {
         'state' =&gt; 'Inactive' ,
         'label' =&gt; 'Data Object for Image Manipulation Demo' ,
         'ownerId' =&gt; 'fedoraAdmin' ,
         'createdDate' =&gt; '2008-07-02T05:09:42.015Z' ,
         'lastModifiedDate' =&gt; '2013-02-07T19:57:27.140Z' ,
     },
     'auditTrail' =&gt; [
         {
         'id' =&gt; 'AUDREC1' ,
         'process' =&gt; 'Fedora API-M' ,
         'action' =&gt; 'addDatastream' ,
         'componentID' =&gt; 'TEST' ,
         'responsibility' =&gt; 'fedoraAdmin' ,
         'date' =&gt; '2013-02-07T18:42:24.518Z' ,
         'justification' =&gt; '' ,
         },
     ],
     'dc' =&gt; {
         'title'   =&gt; [ 'Coliseum in Rome' ] ,
         'creator' =&gt; [ 'Thornton Staples' ] ,
         'subject' =&gt; [ 'Architecture, Roman' ] ,
         'description' =&gt; [ 'Image of Coliseum in Rome' ] ,
         'publisher'   =&gt; [ 'University of Virginia Library' ] ,
         'format'      =&gt; [ 'image/jpeg' ] ,
         'identifier'  =&gt; [ 'demo:29' ],
     },
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
