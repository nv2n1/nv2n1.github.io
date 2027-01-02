---
title: "Catmandu::FedoraCommons::Model::findObjects(3)"
name: "catmandu-fedoracommons-model-findobjects"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-findobjects/"
description: "Catmandu::FedoraCommons::Model::findObjects – Perl model for the Fedora 'findObjects' and 'resumeFindObjects' REST call"
---

<p>Catmandu::FedoraCommons::Model::findObjects – Perl model for the Fedora 'findObjects' and 'resumeFindObjects' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;findObjects(terms=&gt;'*')-&gt;parse_content;
  
  {
    'token'  =&gt; '92b0ae4028f9459ce7cd0600f562adb2' ,
    'cursor' =&gt; 0,
    'expirationDate' =&gt; '2013-02-08T09:37:55.860Z',
    'results' =&gt; [
        {
        'pid'     =&gt; 'demo:29' ,
        'label'   =&gt; 'Data Object for Image Manipulation Demo' ,
        'state'   =&gt; 'I' ,
        'ownerId' =&gt; 'fedoraAdmin' ,
        'cDate'   =&gt; '2008-07-02T05:09:42.015Z' ,
        'mDate'   =&gt; '2013-02-07T19:57:27.140Z' ,
        'dcmDate' =&gt; '2008-07-02T05:09:43.234Z' ,
        'title'   =&gt; [ 'Coliseum in Rome' ] ,
        'creator' =&gt; [ 'Thornton Staples' ] ,
        'subject' =&gt; [ 'Architecture, Roman' ] ,
        'description' =&gt; [ 'Image of Coliseum in Rome' ] ,
        'publisher'   =&gt; [ 'University of Virginia Library' ] ,
        'format'      =&gt; [ 'image/jpeg' ] ,
        'identifier'  =&gt; [ 'demo:29' ],
        },
    ] ,
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
