---
title: "Attean::CodeIterator(3)"
name: "attean-codeiterator"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-codeiterator/"
description: "Attean::CodeIterator – Iterator implementation backed by a generator function"
---

<p>Attean::CodeIterator – Iterator implementation backed by a generator function</p> <h2>VERSION</h2>
<p>This document describes Attean::CodeIterator version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;
  my $iter = Attean::CodeIterator-&gt;new(
    generator =&gt; sub {
      state $value = 0;
      Attean::Literal-&gt;new(++$value)
    },
    item_type =&gt; 'Attean::API::Term',
  );
  
  say $iter-&gt;next-&gt;value; # 1
  say $iter-&gt;next-&gt;value; # 2
  say $iter-&gt;next-&gt;value; # 3</code></pre><h2>DESCRIPTION</h2>
<p>The Attean::CodeIterator class represents a typed iterator. It conforms to the Attean::API::Iterator role.</p>
<p>The Attean::CodeIterator constructor requires two named arguments:</p>
<dl> 
<dt>generator</dt> 
<dd>A code reference that when called will return either the iterator's next item, or undef upon reaching the end of iteration.</dd> 
<dt>item_type</dt> 
<dd>A Type::Tiny object representing the type of the items that will be returned from the iterator.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;next&quot;</dt> 
<dd>Returns the iterator's next item, or undef upon reaching the end of iteration.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
