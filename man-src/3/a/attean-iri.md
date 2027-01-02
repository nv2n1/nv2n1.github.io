---
title: "Attean::IRI(3)"
name: "attean-iri"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-iri/"
description: "Attean::IRI – RDF Internationalized Resource Identifiers (IRIs)"
---

<p>Attean::IRI – RDF Internationalized Resource Identifiers (IRIs)</p> <h2>VERSION</h2>
<p>This document describes Attean::IRI version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $term = Attean::IRI-&gt;new('http://example.org/');
  $term-&gt;ntriples_string; # &lt;http://example.org/&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::IRI class represents RDF IRIs. It conforms to the Attean::API::IRI role and extends the IRI class.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;equals ( $iri )&quot;</dt> 
<dd>Returns true if $iri is equal to the invocant, false otherwise.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns the IRI value.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>IRI</p>
<p>&lt;http://www.ietf.org/rfc/rfc3987.txt&gt;</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
