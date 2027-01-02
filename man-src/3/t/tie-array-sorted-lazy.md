---
title: "Tie::Array::Sorted::Lazy(3)"
name: "tie-array-sorted-lazy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-array-sorted-lazy/"
description: "Tie::Array::Sorted::Lazy – An array which is kept sorted"
---

<p>Tie::Array::Sorted::Lazy – An array which is kept sorted</p> <h2>SYNOPSIS</h2>
<pre><code>        use Tie::Array::Sorted::Lazy;
        tie @a, "Tie::Array::Sorted::Lazy", sub { $_[0] &lt;=&gt; $_[1] };
        push @a, 10, 4, 7, 3, 4;
        print "@a"; # "3 4 4 7 10"</code></pre><h2>DESCRIPTION</h2>
<p>This is a version Tie::Array::Sorted optimised for arrays which are stored to more often than fetching. In this case the array is resorted on retrieval, rather than insertion. (It only re-sorts if data has been modified since the last sort).</p>

<pre>        tie @a, &quot;Tie::Array::Sorted::Lazy&quot;, sub { -s $_[0] &lt;=&gt; -s $_[1] };
</pre>
