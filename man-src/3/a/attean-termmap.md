---
title: "Attean::TermMap(3)"
name: "attean-termmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-termmap/"
description: "Attean::TermMap – Mapping terms to new terms"
---

<p>Attean::TermMap – Mapping terms to new terms</p> <h2>VERSION</h2>
<p>This document describes Attean::TermMap version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $m = Attean::TermMap-&gt;short_blank_map;
  my $new_blank = $m-&gt;map( Attean::Blank-&gt;new('abcdefg') );
  say $new_blank-&gt;ntriples_string; # _:a</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::TermMap class represents a one-way mapping process from and to Attean::API::Term objects. This mapping may rename the blank identifiers, skolemize nodes, or map the nodes in some other, custom way.</p>
<p>It conforms to the Attean::API::Mapper role.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>&quot;mapper&quot;</dt> 
<dd>A CODE reference that will map Attean::API::Term objects to (possibly different) term objects.</dd>
</dl> <h2>CLASS METHODS</h2>
<dl> 
<dt>&quot;canonicalization_map&quot;</dt> 
<dd>Returns a new Attean::TermMap that canonicalizes recognized typed Attean::API::Literal values.</dd> 
<dt>&quot;uuid_blank_map&quot;</dt> 
<dd>Returns a new Attean::TermMap that renames blank nodes with UUID values.</dd> 
<dt>&quot;short_blank_map&quot;</dt> 
<dd>Returns a new Attean::TermMap that renames blank nodes with short alphabetic names (e.g. _:a, _:b).</dd> 
<dt>rewrite_map( \%map )</dt> 
<dd>Given %map whose keys are term &quot;as_string&quot; serializations, and objects are Attean::API::Term objects, returns a new term map object that maps terms matching entries in %map, and all other terms to themselves.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>map( $term )</dt> 
<dd>Returns the term that is mapped to by the supplied $term.</dd> 
<dt>&quot;binding_mapper&quot;</dt> 
<dd>Returns a mapping function reference that maps Attean::API::Binding objects by mapping their constituent mapped Attean::API::Term objects.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
