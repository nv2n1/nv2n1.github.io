---
title: "Catmandu::FedoraCommons::Response(3)"
name: "catmandu-fedoracommons-response"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fedoracommons-response/"
description: "Catmandu::FedoraCommons::Response – Perl model for generic Fedora Commons REST API responses"
---

<p>Catmandu::FedoraCommons::Response – Perl model for generic Fedora Commons REST API responses</p> <h2>SYNOPSIS</h2>
<pre><code>  use Catmandu::FedoraCommons;
  
  my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
  
  my $result = $fedora-&gt;findObjects(terms=&gt;'*');
  
  die $resut-&gt;error unless $result-&gt;is_ok;
  
  my $obj = $result-&gt;parse_content;
  
  $result-&gt;is_ok;
  $result-&gt;error;
  $result-&gt;raw;
  $result-&gt;content_type;
  $result-&gt;length;
  $result-&gt;date;
  $result-&gt;parse_content();
  $result-&gt;parse_content($my_model);</code></pre><h2>DESCRIPTION</h2>
<p>A Catmandu::FedoraCommons::Response gets returned for every Catmandu::FedoraCommons method. This response contains the raw HTTP content of a Fedora Commons request and can also be used to parse XML responses into Perl objects using the parse_content function. For more information on the Perl objects see the information in the Catmandu::FedoraCommons::Model packages.</p> <h3>METHODS</h3> <h3><b>is_ok()</b></h3>
<p>Returns true when the result Fedora Commons response contains no errors.</p> <h3><b>error()</b></h3>
<p>Returns the error message of the Fedora Commons response if available.</p> <h3>parse_content($model)</h3>
<p>Returns a Perl representation of the Fedora Commons response. Optionally a model object can be provided that implements a $obj-&gt;parse($bytes) method and returns a Perl object. If no model is provided then default models from the Catmandu::FedoraCommons::Model namespace are used.</p>

<pre> Example:
 package MyParser;
 
 sub new {
     my $class = shift;
     return bless {} , $class;
 }
 
 sub parse {
     my ($self,$bytes) = @_;
     ...
     return $perl
 }
 
 package main;
 
 my $fedora = Catmandu::FedoraCommons-&gt;new('http://localhost:8080/fedora','fedoraAdmin','fedoraAdmin');
 my $result = $fedora-&gt;findObjects(terms=&gt;'*');
 
 my $perl = $result-&gt;parse_content(MyParser-&gt;new);
</pre> <h3><b>raw()</b></h3>
<p>Returns the raw Fedora Commons response as a string.</p> <h3><b>content_type()</b></h3>
<p>Returns the Content-Type of the Fedora Commons response.</p> <h3><b>length()</b></h3>
<p>Returns the byte length of the Fedora Commons response.</p> <h3><b>date()</b></h3>
<p>Returns the date of the Fedora Commons response.</p> <h2>AUTHORS</h2>
<dl> 
<dt>•</dt> 
<dd>Patrick Hochstenbach, &quot;&lt;patrick.hochstenbach at ugent.be&gt;&quot;</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catmandu::Model::findObjects, Catmandu::Model::getObjectHistory, Catmandu::Model::getObjectPrifule, Catmandu::Model::listDatastreams, Catmandu::Model::listMethods</p>
