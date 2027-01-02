---
title: "Tie::Array::Sorted(3)"
name: "tie-array-sorted"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-array-sorted/"
description: "Tie::Array::Sorted – An array which is kept sorted"
---

<p>Tie::Array::Sorted – An array which is kept sorted</p> <h2>SYNOPSIS</h2>
<pre><code>        use Tie::Array::Sorted;
        tie @a, "Tie::Array::Sorted", sub { $_[0] &lt;=&gt; $_[1] };
        push @a, 10, 4, 7, 3, 4;
        print "@a"; # "3 4 4 7 10"</code></pre><h2>DESCRIPTION</h2>
<p>This presents an ordinary array, but is kept sorted. All pushes and unshifts cause the elements in question to be inserted in the appropriate location to maintain order.</p>
<p>Direct stores (&quot;$a[10] = &quot;wibble&quot;&quot;) effectively splice out the original value and insert the new element. It's not clear why you'd want to use direct stores like that, but this module does the right thing if you do.</p>
<p>If you don't like the ordinary lexical comparator, you can provide your own; it should compare the two elements it is given. For instance, a numeric comparator would look like this:</p>

<pre>        tie @a, &quot;Tie::Array::Sorted&quot;, sub { $_[0] &lt;=&gt; $_[1] }
</pre>
<p>Whereas to compare a list of files by their sizes, you'd so something like:</p>

<pre>        tie @a, &quot;Tie::Array::Sorted&quot;, sub { -s $_[0] &lt;=&gt; -s $_[1] }
</pre> <h2>LAZY SORTING</h2>
<p>If you do more stores than fetches, you may find Tie::Array::Sorted::Lazy more efficient.</p> <h2>AUTHOR</h2>
<p>Original author: Simon Cozens</p>
<p>Current maintainer: Tony Bowden</p> <h2>BUGS and QUERIES</h2>
<p>Please direct all correspondence regarding this module to: bug-Tie-Array-Sorted@rt.cpan.org</p>
<p>This module was originall written as part of the Plucene project. However, as Plucene no longer uses this, it is effectively unmaintained.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2003-2006 Simon Cozens and Tony Bowden.
  This program is free software; you can redistribute it and/or modify it under
  the terms of the GNU General Public License; either version 2 of the License,
  or (at your option) any later version.
  This program is distributed in the hope that it will be useful, but WITHOUT
  ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
  FOR A PARTICULAR PURPOSE.
</pre>
