---
title: "Attean::API::Variable(3)"
name: "attean-api-variable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-variable/"
description: "Attean::API::Variable – Role representing term variables"
---

<p>Attean::API::Variable – Role representing term variables</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Variable version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role representing variables that may be used in triple and quad patterns.</p> <h2>ROLES</h2>
<p>This role consumes Attean::API::TermOrVariable.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns a SPARQL-like string serialization of the variable.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
