---
title: "Attean::IteratorSequence(3)"
name: "attean-iteratorsequence"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-iteratorsequence/"
description: "Attean::IteratorSequence – Iterator implementation backed by zero or more sub-iterators"
---

<p>Attean::IteratorSequence – Iterator implementation backed by zero or more sub-iterators</p> <h2>VERSION</h2>
<p>This document describes Attean::IteratorSequence version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $iter = Attean::IteratorSequence-&gt;new(iterators =&gt; [$iter1, $iter2]);</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::IteratorSequence class represents a typed iterator that is backed by zero or more sub-iterators. When iterated over, it will return all the elements of all of its sub-iterators, in order, before returning undef. It conforms to the Attean::API::Iterator role.</p>
<p>The Attean::IteratorSequence constructor requires two named arguments:</p>
<dl> 
<dt>iterators</dt> 
<dd>An array reference containing zero or more Attean::API::Iterator objects.</dd> 
<dt>item_type</dt> 
<dd>A string representing the type of the items that will be returned from the iterator.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;next&quot;</dt> 
<dd>Returns the iterator's next item, or undef upon reaching the end of iteration.</dd> 
<dt>push( $iterator )</dt> 
<dd>Adds the new $iterator to the end of the array of sub-iterators. <p>After this call, $iterator will be owned by the IteratorSequence, so making any method calls on $iterator after this point may produce unexpected results.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
