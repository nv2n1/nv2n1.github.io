---
title: "Attean::Result(3)"
name: "attean-result"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-result/"
description: "Attean::Result – SPARQL Result"
---

<p>Attean::Result – SPARQL Result</p> <h2>VERSION</h2>
<p>This document describes Attean::Result version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $result = Attean::Result-&gt;new(bindings =&gt; { name =&gt; $literal, homepage =&gt; $iri } );
  my @vars = $result-&gt;variables; # ('name', 'homepage')
  my $term = $result-&gt;value('name'); # $term == $literal</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::Result class represents a SPARQL result (a set of bindings from variable names to terms). It conforms to the Attean::API::Result role.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;bindings&quot;</dt> 
<dd>Returns the HASH reference containing the variable bindings for this result.</dd> 
<dt>value( $name )</dt> 
<dd>Returns the term object bound to the $named variable, or undef if the name does not map to a term.</dd> 
<dt>&quot;variables&quot;</dt> 
<dd>Returns a list of the variable names that are bound to terms in this result object.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a string serialization of the variable bindings contained in the result.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
