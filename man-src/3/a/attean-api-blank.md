---
title: "Attean::API::Blank(3)"
name: "attean-api-blank"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-blank/"
description: "Attean::API::Blank – Role representing RDF blank terms"
---

<p>Attean::API::Blank – Role representing RDF blank terms</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Blank version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role that Blank RDF terms consume.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Term and Attean::API::BlankOrIRI roles.</p> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;ebv&quot;</dt> 
<dd>Returns the boolean value of this term.</dd> 
<dt>compare( $blank )</dt> 
<dd>Returns -1, 0, or 1 if $blank is less than, equal to, or greater than the referent based on SPARQL sorting order.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
