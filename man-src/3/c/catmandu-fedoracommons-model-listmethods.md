---
title: "Catmandu::FedoraCommons::Model::listMethods(3)"
name: "catmandu-fedoracommons-model-listmethods"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-model-listmethods/"
description: "Catmandu::FedoraCommons::Model::listMethods – Perl model for the Fedora 'listMethods' REST call"
---

<p>Catmandu::FedoraCommons::Model::listMethods – Perl model for the Fedora 'listMethods' REST call</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $obj = $fedora-&gt;listMethods(pid =&gt; 'demo:29')-&gt;parse_content;
  
  {
    'pid'     =&gt; 'demo:29' ,
    'baseURL' =&gt; 'http://localhost:8080/fedora/' ,
    'sDef' =&gt; [
        {
            'pid' =&gt; 'demo:27',
            'method' =&gt; [
                {
                    'name' =&gt; 'resizeImage' ,
                    'methodParm' =&gt; [
                         {
                        'parmDefaultValue' =&gt; '150',
                        'parmLabel' =&gt; 'fix me',
                        'parmRequired' =&gt; 'true',
                        'parmName' =&gt; 'width'
                         }
                    ],
                },
             ]
        }
    ]
  }</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::FedoraCommons</p>
