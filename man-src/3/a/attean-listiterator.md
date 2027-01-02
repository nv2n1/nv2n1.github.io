---
title: "Attean::ListIterator(3)"
name: "attean-listiterator"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-listiterator/"
description: "Attean::ListIterator – Iterator implementation backed by a list/array of values"
---

<p>Attean::ListIterator – Iterator implementation backed by a list/array of values</p> <h2>VERSION</h2>
<p>This document describes Attean::ListIterator version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my @values = map { Attean::Literal-&gt;new($_) } (1,2,3);
  my $iter = Attean::ListIterator-&gt;new(
    values =&gt; \@values,
    item_type =&gt; 'Attean::API::Term',
  );
  
  say $iter-&gt;next-&gt;value; # 1
  say $iter-&gt;next-&gt;value; # 2
  say $iter-&gt;next-&gt;value; # 3</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::ListIterator class represents a typed iterator. It conforms to the Attean::API::RepeatableIterator role.</p>
<p>The Attean::ListIterator constructor requires two named arguments:</p>
<dl> 
<dt>values</dt> 
<dd>An array reference containing the items to iterate over.</dd> 
<dt>item_type</dt> 
<dd>A string representing the type of the items that will be returned from the iterator.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;reset&quot;</dt> 
<dd>Resets the iterator's internal state so that iteration begins again at the beginning of the values array.</dd> 
<dt>&quot;next&quot;</dt> 
<dd>Returns the iterator's next item, or undef upon reaching the end of iteration.</dd> 
<dt>&quot;size&quot;</dt> 
<dd>Returns the number of elements still remaining in the iterator until it is fully consumed or until &quot;reset&quot; is called.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
