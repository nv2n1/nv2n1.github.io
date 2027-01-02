---
title: "Array::Iterator::Reusable(3)"
name: "array-iterator-reusable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-iterator-reusable/"
description: "Array::Iterator::Reusable – Sometimes you don't want to have to throw out your iterator each time you have exhausted it."
---

<h2>VERSION</h2>
<p>Version 0.136</p> <h2>SYNOPSIS</h2>
<pre><code>  use Array::Iterator::Reusable;
  # create an iterator with an array
  my $i = Array::Iterator::Reusable-&gt;new(1 .. 100);
  # do something with the iterator
  my @accumulation;
  push @accumulation =&gt; { item =&gt; $iterator-&gt;next() } while $iterator-&gt;has_next();
  # now reset the iterator so we can do it again
  $iterator-&gt;reset();</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you don't want to have to throw out your iterator each time you have exhausted it. This class adds the &quot;reset&quot; method to allow reuse of an iterator. This is a very simple addition to the Array::Iterator class of a single method.</p> <h2>METHODS</h2>
<p>This is a subclass of Array::Iterator, only those methods that have been added are documented here, refer to the Array::Iterator documentation for more information.</p>
<dl> 
<dt><b>reset</b></dt> 
<dd>This resets the internal counter of the iterator back to the start of the array.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This is a subclass of <b>Array::Iterator</b>, please refer to it for more documentation.</p> <h2>MAINTAINER</h2>
<p>Nigel Horne, &quot;&lt;njh at nigelhorne.com&gt;&quot;</p>
<p>2025-2026</p> <h2>ORIGINAL AUTHOR</h2>
<p>stevan little, &lt;stevan@iinteractive.com&gt;</p> <h2>ORIGINAL COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Infinity Interactive, Inc.</p>
<p>&lt;http://www.iinteractive.com&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
