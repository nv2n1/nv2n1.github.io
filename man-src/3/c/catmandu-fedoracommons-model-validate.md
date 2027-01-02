---
title: "Catmandu::FedoraCommons::Model::validate(3)"
name: "catmandu-fedoracommons-model-validate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-validate/"
description: "Catmandu::FedoraCommons::Model::validate – Perl model for the Fedora 'validate' REST call"
---

<p>Catmandu::FedoraCommons::Model::validate – Perl model for the Fedora 'validate' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;validate(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
    'pid'   =&gt; 'demo:29' ,
    'valid' =&gt; 'false' ,
    'asOfDateTime' =&gt; '2013-02-08T10:09:09.273Z' ,
    'model' =&gt; [
       'info:fedora/demo:UVA_STD_IMAGE' ,
       'info:fedora/fedora-system:FedoraObject-3.0' ,
    ],
    'problem' =&gt; [
       'test'
    ] ,
    'datastream' =&gt; [
        {
         'dsID' =&gt; 'url' ,
         'problem' =&gt; [
            "Datastream 'url' is does not have the FORMAT_URI and MIME_TYPE attributes required by 'demo:UVA_STD_IMAGE'" ,
         ]
        }
    ] ,
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
