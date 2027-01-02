---
title: "Attean::API::Result(3)"
name: "attean-api-result"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-result/"
description: "Attean::API::Result – Role representing a set of variable bindings"
---

<p>Attean::API::Result – Role representing a set of variable bindings</p> <h2>VERSION</h2>
<p>This document describes Attean::API::Result version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role representing quad patterns.</p> <h2>ROLES</h2>
<p>This role consumes Attean::API::Binding.</p> <h2>METHODS</h2>
<dl> 
<dt>join( $result )</dt> 
<dd>Returns the combined variable binding set if the referent and $result are compatible (as defined by the SPARQL semantics), or &quot;undef&quot; otherwise.</dd> 
<dt>apply_map( $mapper )</dt> 
<dd>Returns a new variable binding set object with all terms mapped through the given Attean::Mapper object $mapper.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
