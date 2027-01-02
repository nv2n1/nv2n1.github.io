---
title: "Hash::Ordered::Benchmarks(3)"
name: "hash-ordered-benchmarks"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-ordered-benchmarks/"
description: "Hash::Ordered::Benchmarks – Ordered hash benchmarking"
---

<p>Hash::Ordered::Benchmarks – Ordered hash benchmarking</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>INTRODUCTION</h2>
<p>The Hash::Ordered internals are simple: a hash of data and an array of ordered keys. I thought this would perform well for common tasks and likely outperform more complicated ordered hash implementations, so I decided to do some benchmarking to test it.</p>
<p><b>Note</b>: since the initial benchmarking, &quot;Hash::Ordered&quot; gained just-in-time indexing of the keys array to support faster tombstone deletion, which adds some conditional data structures to the internals. It also now supports &quot;tie&quot;. The revised benchmarks include the &quot;tie&quot; mode for comparison with other tied hash implementations.</p> <h2>MODULES TESTED</h2>
<p>In my review of alternatives to &quot;Hash::Ordered&quot;, six seemed sufficiently general-purpose to be worth benchmarking. The modules tested are listed in the benchmark output in shorthand:</p>
<ul> <li>Array::AsHash — denoted &quot;a:ah&quot;</li> <li>Array::OrdHash — denoted &quot;a:oh&quot;</li> <li>Data::XHash — denoted &quot;d:xh&quot;</li> <li>Hash::Ordered — denoted &quot;h:o&quot; and marked with &quot;*&quot;</li> <li>Tie::Hash::Indexed — denoted &quot;t:h:i&quot;</li> <li>Tie::IxHash — denoted &quot;t:ix&quot;</li> <li>Tie::LLHash — denoted &quot;t:llh&quot;</li>
</ul>
<p>Note that Tie::Hash::Indexed is written in XS and also may require forced installation as its tests often fail for Perl 5.18+ due to the hash randomization change.</p>
<p>If there are different methods of doing something with a module, the variations are described in each section below.</p> <h2>BENCHMARKS</h2>
<p>I conducted benchmarking with the Benchmark module. The test script is in the &quot;devel&quot; directory of the distribution. Tests were run on Perl 5.20.2 on a Mac Book Pro (darwin-thread-multi-2level). Each benchmark ran for 5 CPU seconds.</p>
<p>Benchmarks were run at several different scales to reveal differences in efficiency as hash size grows. The details are described in each section below.</p>
<p>A seed list of keys and values was generated from random integers using Math::Random::MT::Auto. The same seed list was used for all benchmarks unless otherwise noted.</p>
<p>I did not test advanced features of these modules, as apples-to-apples comparison is difficult. Still, the performance on common, simple measures could suggest how features that combine these operations might perform.</p> <h3>Ordered hash creation</h3>
<p>I tested hash creation for 10, 100 and 1000 elements. For some modules there were different options for creating a hash:</p>
<ul> <li>&quot;Array::AsHash&quot; takes an array-reference with an option to use it directly or to clone it. In one case I provided the seed list array reference with the clone option to true (&quot;a:ah_cp&quot;). In another case I created a new array reference from the seed list and provided it directly (&quot;a:ah_rf&quot;).</li> <li>&quot;Hash::Ordered&quot; can be initialized either with &quot;new&quot; (&quot;h:o_oo&quot;) or via &quot;tie&quot; (&quot;h:o_th&quot;).</li> <li>&quot;Tie::IxHash&quot; can be initialized either with &quot;new&quot; (&quot;t:ix_oo&quot;) or via &quot;tie&quot; (&quot;t:ix_th&quot;).</li> <li>&quot;Data::XHash&quot; can be created with a list (&quot;t:xh_ls&quot;) or an array reference (&quot;t:xh_rf&quot;).</li>
</ul>
<p>As expected, when &quot;Array::AsHash&quot; gets an array reference, it's very fast. &quot;Tie::Hash::Indexed&quot; does well here, also. Of the non-XS, more hash-like choices, &quot;Hash::Ordered&quot; does well.</p>

<pre>    Results for ordered hash creation for 10 elements
               t:h:i   136030/s
             a:ah_rf   111411/s
              h:o_oo   101293/s  *
              h:o_th    98646/s  *
             t:ix_oo    61853/s
             t:ix_th    61715/s
             a:ah_cp    56375/s
                a:oh    54337/s
               t:llh    33553/s
             d:xh_ls    14068/s
             d:xh_rf    13926/s
    Results for ordered hash creation for 100 elements
               t:h:i    16503/s
             a:ah_rf    15398/s
              h:o_oo    11226/s  *
              h:o_th    10793/s  *
                a:oh     7783/s
             t:ix_th     7570/s
             t:ix_oo     7405/s
             a:ah_cp     7035/s
               t:llh     3533/s
             d:xh_ls     1561/s
             d:xh_rf     1550/s
    Results for ordered hash creation for 1000 elements
               t:h:i     1552/s
             a:ah_rf     1509/s
              h:o_oo     1160/s  *
              h:o_th     1158/s  *
                a:oh      815/s
             t:ix_th      772/s
             t:ix_oo      757/s
             a:ah_cp      684/s
               t:llh      340/s
             d:xh_ls      154/s
             d:xh_rf      152/s
</pre> <h3>Getting hash elements</h3>
<p>I tested retrieving values for 10% of the keys, randomly selected, from hashes of 10, 100 and 1000 elements. The hash was created beforehand so the benchmarks reflect only element access.</p>
<p>Some modules had choices for how to retrieve an value, usually between a method (denoted with &quot;_oo&quot;), tied hash access (&quot;_th&quot;) or with a dereference (&quot;_rf&quot;).</p>
<p>Generally, method calls turned out faster than other approaches for a given module, demonstrating the inefficiency of tied objects.</p>

<pre>    Results for fetching ~10% of 10 elements
              h:o_oo  1844781/s  *
             d:xh_oo  1292883/s
             t:ix_oo  1187104/s
               t:h:i   932793/s
              h:o_th   817346/s  *
             d:xh_rf   703441/s
             t:ix_th   649291/s
                a:oh   560060/s
               t:llh   514911/s
                a:ah   260639/s
    Results for fetching ~10% of 100 elements
              h:o_oo   285983/s  *
             d:xh_oo   183292/s
             t:ix_oo   165100/s
               t:h:i   128713/s
              h:o_th   107213/s  *
             d:xh_rf    87049/s
             t:ix_th    79642/s
                a:oh    66109/s
               t:llh    58741/s
                a:ah    27533/s
    Results for fetching ~10% of 1000 elements
              h:o_oo    30342/s  *
             d:xh_oo    19004/s
             t:ix_oo    17132/s
               t:h:i    13269/s
              h:o_th    11100/s  *
             d:xh_rf     8919/s
             t:ix_th     7844/s
                a:oh     6763/s
               t:llh     5666/s
                a:ah     2772/s
</pre> <h3>Setting hash elements</h3>
<p>I tested changing values for 10% of the keys, randomly selected, from hashes of 10, 100 and 1000 elements. The hash was created beforehand so the benchmarks reflect only element mutation. No new keys were added.</p>
<p>Some modules had choices for how to modify a value, usually between a method (denoted with &quot;_oo&quot;), tied hash access (&quot;_th&quot;) or with a dereference (&quot;_rf&quot;).</p>
<p>Again, methods outperformed.</p>

<pre>    Results for replacing ~10% of 10 elements
              h:o_oo  1378880/s  *
               t:h:i   945403/s
             d:xh_oo   941643/s
             t:ix_oo   887283/s
              h:o_th   652269/s  *
               t:llh   590160/s
             d:xh_rf   537694/s
                a:oh   530787/s
             t:ix_th   508001/s
                a:ah   159258/s
    Results for replacing ~10% of 100 elements
              h:o_oo   192769/s  *
               t:h:i   126284/s
             d:xh_oo   119845/s
             t:ix_oo   113992/s
              h:o_th    81159/s  *
               t:llh    72403/s
             d:xh_rf    64791/s
                a:oh    62666/s
             t:ix_th    59809/s
                a:ah    16405/s
    Results for replacing ~10% of 1000 elements
              h:o_oo    19909/s  *
               t:h:i    13445/s
             d:xh_oo    12487/s
             t:ix_oo    11601/s
              h:o_th     8357/s  *
               t:llh     7503/s
             d:xh_rf     6599/s
                a:oh     6410/s
             t:ix_th     6118/s
                a:ah     1651/s
</pre> <h3>Adding hash elements</h3>
<p>I tested adding 10, 100 and 1000 elements to an empty hash.</p>
<p>Some modules had choices for how to append a value, usually between a method (denoted with &quot;_oo&quot;), tied hash access (&quot;_th&quot;) or with a dereference (&quot;_rf&quot;).</p>
<p>For &quot;Tie::LLHash&quot;, I did not use the &quot;lazy&quot; option, but did the equivalent using &quot;tied&quot; and a method call:</p>

<pre>        tied(%tllh)-&gt;last( irand(), 42 ) for 1 .. $n;
</pre>
<p>Generally, it seemed like the differences were smaller than for other benchmarks. Methods still outperformed.</p>

<pre>    Results for adding 10 elements to empty hash
              h:o_oo   341022/s  *
               t:h:i   295079/s
             t:ix_oo   258981/s
              h:o_th   245996/s  *
             t:ix_th   211341/s
               t:llh   191298/s
                a:oh   137447/s
                a:ah   112651/s
             d:xh_oo    87215/s
             d:xh_rf    80379/s
    Results for adding 100 elements to empty hash
              h:o_oo    58519/s  *
               t:h:i    55166/s
             t:ix_oo    48658/s
              h:o_th    42066/s  *
             t:ix_th    38632/s
                a:oh    34842/s
               t:llh    28384/s
             d:xh_oo    24841/s
             d:xh_rf    21517/s
                a:ah    13726/s
    Results for adding 1000 elements to empty hash
              h:o_oo     6497/s  *
               t:h:i     6108/s
             t:ix_oo     5528/s
              h:o_th     4650/s  *
             t:ix_th     4329/s
                a:oh     4233/s
             d:xh_oo     3121/s
               t:llh     3011/s
             d:xh_rf     2696/s
                a:ah     1423/s
</pre> <h3>Deleting hash elements</h3>
<p>I tested creating hashes of 10, 100 and 1000 elements and then deleting 10% of the keys, chosen randomly. I would have liked to have isolated creation from deletion, but I couldn't figure out a way to do that given how &quot;Benchmark&quot; runs the same tests over and over.</p>
<p>Some modules had choices for how to delete a value, usually between a method (denoted with &quot;_oo&quot;), tied hash access (&quot;_th&quot;) or with a dereference (&quot;_rf&quot;).</p>
<p>The performance changes (or lack thereof) at the three different sizes reveals implementation differences. (Though recall that some of this is the creation performance difference as well as deletion difference.)</p>
<p>For example, &quot;Tie::Hash::Indexed&quot; XS does very well, which could be its good creation performance, but could also be good deletion.</p>
<p>&quot;Hash::Ordered&quot; does linear search deleting a key for the 10 element hash, but automatically switches to indexed, tombstone deletion for the larger hashes. When deleting only 10% of keys, garbage collection of tombstoned keys never occurs, so that amortized cost is not included.</p>
<p>&quot;Tie::LLHash&quot; improves at larger sizes as deleting from a linked list is faster than splicing out an element of an array. Conversely, &quot;Array::AsHash&quot; just gets worse.</p>

<pre>    Results for creating 10 element hash then deleting ~10%
               t:h:i   131578/s
              h:o_oo    94598/s  *
              h:o_th    84018/s  *
                a:ah    67109/s
             t:ix_oo    55477/s
             t:ix_th    52792/s
                a:oh    46938/s
               t:llh    30399/s
             d:xh_oo    13756/s
             d:xh_rf    13499/s
    Results for creating 100 element hash then deleting ~10%
               t:h:i    17420/s
              h:o_oo     9242/s  *
              h:o_th     8438/s  *
                a:oh     5738/s
             t:ix_oo     3922/s
             t:ix_th     3862/s
                a:ah     3286/s
               t:llh     3250/s
             d:xh_oo     1508/s
             d:xh_rf     1499/s
    Results for creating 1000 element hash then deleting ~10%
               t:h:i     1635/s
              h:o_oo      934/s  *
              h:o_th      799/s  *
               t:llh      319/s
                a:oh      204/s
             d:xh_oo      152/s
             d:xh_rf      151/s
             t:ix_oo       78/s
             t:ix_th       78/s
                a:ah       40/s
</pre> <h3>Extracting the hash as a list</h3>
<p>I tested getting an ordered list of pairs from hashes of 10, 100 and 1000 elements. The hash was created beforehand so the benchmarks reflect only conversion to a list.</p>
<p>Oddly, modules that usually have more than one way to do things don't for this. Even &quot;Tie::IxHash&quot; doesn't really have an OO way to do it, so I did it longhand:</p>

<pre>        @list = map { $_ =&gt; $tix_oo-&gt;FETCH($_) } $tix_oo-&gt;Keys;
</pre>
<p>Because &quot;Array::AsHash&quot; keeps its internal representation as an ordered list of pairs, it outperforms the rest handily as it merely needs to dereference that data structure.</p>

<pre>    Results for listing pairs of 10 element hash
                a:ah   321044/s
              h:o_oo   178288/s  *
             t:ix_oo    89263/s
               t:h:i    79184/s
              h:o_th    56112/s  *
             t:ix_th    48009/s
                a:oh    47433/s
               t:llh    37996/s
                d:xh    37439/s
    Results for listing pairs of 100 element hash
                a:ah    36399/s
              h:o_oo    19537/s  *
             t:ix_oo     9049/s
               t:h:i     7768/s
              h:o_th     6254/s  *
                a:oh     5060/s
             t:ix_th     4907/s
                d:xh     4122/s
               t:llh     3813/s
    Results for listing pairs of 1000 element hash
                a:ah     3784/s
              h:o_oo     1959/s  *
             t:ix_oo      905/s
               t:h:i      773/s
              h:o_th      625/s  *
                a:oh      523/s
             t:ix_th      492/s
                d:xh      427/s
               t:llh      377/s
</pre> <h2>CONCLUSION</h2>
<p>With the exception of hash creation and element deletion, &quot;Hash::Ordered&quot; generally outperformed the other ordered hash implementations. Even for creation, it was the fastest of the pure-Perl, hash-based implementations, often by a large margin.</p>
<p>In the original release of &quot;Hash::Ordered&quot;, deletion got worse as the hash size grew. The new JIT indexing with tombstones now makes deletion far faster than any pure-Perl implementation.</p>
<p>&quot;Array::AsHash&quot;, with the opposite internal implementation compared to &quot;Hash::Ordered&quot;, performs best at creation and listing pairs, but is dead last at element access and modification. I believe the poor performance is mostly due to extra indirection (e.g. an extra function call) and logic in the element access methods. For uses that don't require much element access and have lots of creation/serialization, it could still be a useful choice.</p>
<p>Generally, every module that depends on &quot;tie&quot; for some portion of its implementation pays a substantial performance penalty. Comparing &quot;Hash::Ordered&quot; benchmarks with and without &quot;tie&quot; for individual element operations shows how severe this penalty can be. &quot;Tie::Hash::Indexed&quot; — likely because of its XS implementation — performs decently, but not well enough in my opinion to justify its use.</p>
<p>As the author of &quot;Hash::Ordered&quot;, I'm clearly biased, but I think these benchmarks make a very good case for it being the &quot;go to&quot; module for pure-Perl, general-purpose ordered hashes.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
