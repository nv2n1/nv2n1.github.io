---
title: "Sort::Key::Maker(3)"
name: "sort-key-maker"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort-key-maker/"
description: "Sort::Key::Maker – multi-key sorter creator"
---

<p>Sort::Key::Maker – multi-key sorter creator</p> <h2>SYNOPSIS</h2>
<pre><code>  # create a function that sorts strings by length:
  use Sort::Key::Maker sort_by_length =&gt; sub { length $_},  qw(integer);
  # create a multi-key sort function;
  # first key is integer sorted in descending order,
  # second key is a string in default (ascending) order:
  use Sort::Key::Maker ri_s_keysort =&gt; qw(-integer string);
  # some sample data...
  my @foo = qw(foo bar t too tood mama);
  # and now, use the sorter functions previously made:
  # get the values on @foo sorted by length:
  my @sorted = sort_by_length @foo;
  # sort @foo inplace by its length and then by its value:
  ri_s_keysort_inplace { length $_, $_ } @foo;</code></pre><h2>DESCRIPTION</h2>
<p>Sort::Key::Maker is a pragmatic module that provides an easy to use interface to Sort::Key multi-key sorting functionality.</p>
<p>It creates multi-key sorting functions on the fly for any key type combination and exports them to the caller package.</p>
<p>The key types natively accepted are:</p>

<pre>  string, str, locale, loc, integer, int,
  unsigned_integer, uint, number, num
</pre>
<p>and support for other types can be added via Sort::Key::Register (or also via <b>Sort::Key::register_type()</b>).</p> <h3>USAGE</h3>
<dl> 
<dt>use Sort::Key::Maker foo_sort =&gt; @keys;</dt> 
<dd>exports two subroutines to the caller package: &quot;foo_sort (&amp;@)&quot; and &quot;foo_sort_inplace (&amp;\@)&quot;. <p>Those two subroutines require a sub reference as their first argument and then respectively, the list to be sorted or an array.</p> <p>For instance:</p>  <pre>  use Sort::Key::Maker bar_sort =&gt; qw(int int str);
  @bar=qw(doo tomo 45s tio);
  @sorted = bar_sort { unpack &quot;CCs&quot;, $_ } @bar;
  # or sorting @bar inplace
  bar_sort_inplace { unpack &quot;CCs&quot;, $_ } @bar;
    </pre> </dd> 
<dt>use Sort::Key::Maker foo_sort =&gt; \&amp;genmultikey, @keys;</dt> 
<dd>when the first argument after the sorter name is a reference to a subroutine it is used as the multi-key extraction function. The generated sorter functions doesn't require neither accept one, i.e.:  <pre>  use Sort::Key::Maker sort_by_length =&gt; sub { length $_ }, 'int';
  my @sorted = sort_by_length qw(foo goo h mama picasso);
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Sort::Key, Sort::Key::Register.</p>
<p>Sort::Maker also available from CPAN provides similar functionality.</p> <h2>AUTHOR</h2>
<p>Salvador Fandiño, &lt;sfandino@yahoo.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005, 2014 by Salvador Fandiño</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
