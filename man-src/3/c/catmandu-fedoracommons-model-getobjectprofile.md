---
title: "Catmandu::FedoraCommons::Model::getObjectProfile(3)"
name: "catmandu-fedoracommons-model-getobjectprofile"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-getobjectprofile/"
description: "Catmandu::FedoraCommons::Model::getObjectProfile – Perl model for the Fedora 'getObjectProfile' REST call"
---

<p>Catmandu::FedoraCommons::Model::getObjectProfile – Perl model for the Fedora 'getObjectProfile' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;getObjectProfile(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
    'pid'     =&gt; 'demo:29' ,
    'objLabel'       =&gt; 'Data Object for Image Manipulation Demo' ,
    'objOwnerId'     =&gt; 'fedoraAdmin' ,
    'objCreateDate'  =&gt; '2008-07-02T05:09:42.015Z' ,
    'objLastModDate' =&gt; '2013-02-07T19:57:27.140Z' ,
    'objDissIndexViewURL' =&gt; 'http://localhost:8080/fedora/objects/demo%3A29/methods/fedora-system%3A3/viewMethodIndex' ,
    'objItemIndexViewURL' =&gt; 'http://localhost:8080/fedora/objects/demo%3A29/methods/fedora-system%3A3/viewItemIndex' ,
    'objState'       =&gt; 'I' ,
    'objModels'      =&gt; [
        'info:fedora/fedora-system:FedoraObject-3.0' ,
        'info:fedora/demo:UVA_STD_IMAGE' ,
    ],
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
