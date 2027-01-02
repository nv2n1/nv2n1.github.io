---
title: "WWW::Finger::Fingerpoint(3)"
name: "www-finger-fingerpoint"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-finger-fingerpoint/"
description: "WWW::Finger::Fingerpoint – Investigate E-mail Addresses using Fingerpoint"
---

<p>WWW::Finger::Fingerpoint – Investigate E-mail Addresses using Fingerpoint</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Using WWW::Finger
  
  use WWW::Finger;
  
  my $finger = WWW::Finger-&gt;new("joe@example.com");
  
  if ($finger)
  {
    if ($finger-&gt;isa('WWW::Finger::Fingerpoint'))
    {
      print "WWW::Finger used WWW::Fingerpoint\n";
    }
    print $finger-&gt;name . "\n";  # print person's name.
 }
  ## Using WWW::Finger::Fingerpoint directly
  
  use RDF::Query::Client;
  use WWW::Finger::Fingerpoint;
  
  my $fingerpoint = WWW::Finger::Fingerpoint-&gt;new("joe@example.com");
  
  if ($fingerpoint-&gt;webid)
  {
    my $sparql  = sprintf(
      "SELECT * WHERE {&lt;%s&gt; &lt;http://xmlns.com/foaf/0.1/homepage&gt; ?page.}",
      $fingerpoint-&gt;webid);
    my $query   = RDF::Query::Client-&gt;new($sparql);
    my $results = $query-&gt;execute($fingerpoint-&gt;endpoint);
         while (my $row = $results-&gt;next)
    {
      print "Found page: " . $row-&gt;{'page'}-&gt;uri . "\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>As well as the standard WWW::Finger methods, WWW::Finger::Fingerpoint provides this additional method:</p>
<dl> 
<dt>&quot;get($p1, $p2, ...)&quot;</dt> 
<dd>$p1, $p2 and are RDF predicate URIs. Returns a list of values which are non-bnode objects of triples where the predicate URI is one of the parameters and the subject URI is the person/agent fingered.  <pre>  # Returns phone numbers...
  $finger-&gt;get('http://xmlns.com/foaf/0.1/phone',
               'http://rdf.data-vocabulary.org/#tel');
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>WWW::Finger.</p>
<p>RDF::Query::Client, RDF::Trine.</p>
<p>&lt;http://buzzword.org.uk/2009/fingerpoint/spec&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2009-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
