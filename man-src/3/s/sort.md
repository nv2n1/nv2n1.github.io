---
title: "sort(3)"
name: "sort"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sort/"
description: "sort – perl pragma to control sort() behaviour"
---

<p>sort – perl pragma to control sort() behaviour</p> <h2>SYNOPSIS</h2>
<p>The sort pragma is now a no-op, and its use is discouraged. These three operations are valid, but have no effect:</p><pre><code>    use sort 'stable';          # guarantee stability
    use sort 'defaults';        # revert to default behavior
    no  sort 'stable';          # stability not important</code></pre><h2>DESCRIPTION</h2>
<p>Historically the &quot;sort&quot; pragma you can control the behaviour of the builtin sort() function.</p>
<p>Prior to v5.28.0 there were two other options:</p>

<pre>    use sort '_mergesort';
    use sort '_qsort';          # or '_quicksort'
</pre>
<p>If you try and specify either of these in v5.28+ it will croak.</p>
<p>The default sort has been stable since v5.8.0, and given this consistent behaviour for almost two decades, everyone has come to assume stability.</p>
<p>Stability will remain the default - hence there is no need for a pragma for code to opt into stability &quot;just in case&quot; this changes - it won't.</p>
<p>We do not foresee going back to offering multiple implementations of general purpose sorting - hence there is no future need to offer a pragma to choose between them.</p>
<p>If you know that you care that much about performance of your sorting, and that for your use case and your data, it was worth investigating alternatives, possible to identify an alternative from our default that was better, and the cost of switching was worth it, then you know more than we do. Likely whatever choices we can give are not as good as implementing your own. (For example, a Radix sort can be faster than O(n log n), but can't be used for all keys and has larger overheads.)</p>
<p>We are not averse to <b>changing</b> the sort algorithm, but we don't see the benefit in offering the choice of two general purpose implementations.</p> <h2>CAVEATS</h2>
<p>The function sort::current() was provided to report the current state of the sort pragmata. This function was not exported, and there is no code to call it on CPAN. It is now deprecated, and will warn by default.</p>
<p>As we no longer store any sort &quot;state&quot;, it can no longer return the correct value, so it will always return the string &quot;stable&quot;, as this is consistent with what we actually have implemented.</p>
