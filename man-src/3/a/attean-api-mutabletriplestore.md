---
title: "Attean::API::MutableTripleStore(3)"
name: "attean-api-mutabletriplestore"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-mutabletriplestore/"
description: "Attean::API::MutableTripleStore – Role representing mutable triple stores"
---

<p>Attean::API::MutableTripleStore – Role representing mutable triple stores</p> <h2>VERSION</h2>
<p>This document describes Attean::API::MutableTripleStore version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role that mutable triple storess consume. It defines the required methods for updating data.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::TripleStore role.</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>add_triple( $triple )</dt> 
<dd>Adds the Attean::API::Triple $triple to the store.</dd> 
<dt>remove_triple( $triple )</dt> 
<dd>Removes the Attean::API::Triple $triple from the store.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
