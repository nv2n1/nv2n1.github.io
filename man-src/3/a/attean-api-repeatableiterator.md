---
title: "Attean::API::RepeatableIterator(3)"
name: "attean-api-repeatableiterator"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-repeatableiterator/"
description: "Attean::API::RepeatableIterator – Role representing iterators that may be reset and iterated again"
---

<p>Attean::API::RepeatableIterator – Role representing iterators that may be reset and iterated again</p> <h2>VERSION</h2>
<p>This document describes Attean::API::RepeatableIterator version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moo role that are consumed by iterators that can be reset and iterated again.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Iterator role.</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>&quot;reset&quot;</dt> 
<dd>Resets the state of the iterator, allowing iteration from the start of the underlying data.</dd>
</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>&quot;elements&quot;</dt> 
<dd>Returns a list of all elements in the iterator, leaving the iterator state untouched.</dd> 
<dt>&quot;peek&quot;</dt> 
<dd>Returns the first element of the iterator, leaving the iterator state untouched.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
