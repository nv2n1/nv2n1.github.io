---
title: "Hash::Merge::Simple(3)"
name: "hash-merge-simple"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-merge-simple/"
description: "Hash::Merge::Simple – Recursively merge two or more hashes, simply"
---

<p>Hash::Merge::Simple – Recursively merge two or more hashes, simply</p> <h2>SYNOPSIS</h2>
<pre><code>    use Hash::Merge::Simple qw/ merge /;
    my $a = { a =&gt; 1 };
    my $b = { a =&gt; 100, b =&gt; 2};
    # Merge with righthand hash taking precedence
    my $c = merge $a, $b;
    # $c is { a =&gt; 100, b =&gt; 2 } ... Note: a =&gt; 100 has overridden =&gt; 1
    # Also, merge will take care to recursively merge any subordinate hashes found
    my $a = { a =&gt; 1, c =&gt; 3, d =&gt; { i =&gt; 2 }, r =&gt; {} };
    my $b = { b =&gt; 2, a =&gt; 100, d =&gt; { l =&gt; 4 } };
    my $c = merge $a, $b;
    # $c is { a =&gt; 100, b =&gt; 2, c =&gt; 3, d =&gt; { i =&gt; 2, l =&gt; 4 }, r =&gt; {} }
    # You can also merge more than two hashes at the same time
    # The precedence increases from left to right (the rightmost has the most precedence)
    my $everything = merge $this, $that, $mine, $yours, $kitchen_sink, ...;</code></pre><h2>DESCRIPTION</h2>
<p>Hash::Merge::Simple will recursively merge two or more hashes and return the result as a new hash reference. The merge function will descend and merge hashes that exist under the same node in both the left and right hash, but doesn't attempt to combine arrays, objects, scalars, or anything else. The rightmost hash also takes precedence, replacing whatever was in the left hash if a conflict occurs.</p>
<p>This code was pretty much taken straight from Catalyst::Utils, and modified to handle more than 2 hashes at the same time.</p> <h2>USAGE</h2> <h3>Hash::Merge::Simple-&gt;merge( &lt;hash1&gt;, &lt;hash2&gt;, &lt;hash3&gt;, ..., &lt;hashN&gt; )</h3> <h3>Hash::Merge::Simple::merge( &lt;hash1&gt;, &lt;hash2&gt;, &lt;hash3&gt;, ..., &lt;hashN&gt; )</h3>
<p>Merge &lt;hash1&gt; through &lt;hashN&gt;, with the nth-most (rightmost) hash taking precedence.</p>
<p>Returns a new hash reference representing the merge.</p>
<p>NOTE: The code does not currently check for cycles, so infinite loops are possible:</p>

<pre>    my $a = {};
    $a-&gt;{b} = $a;
    merge $a, $a;
</pre>
<p>NOTE: If you want to avoid giving/receiving side effects with the merged result, use &quot;clone_merge&quot; or &quot;dclone_merge&quot; An example of this problem (thanks Uri):</p>

<pre>    my $left = { a =&gt; { b =&gt; 2 } } ;
    my $right = { c =&gt; 4 } ;
    my $result = merge( $left, $right ) ;
    $left-&gt;{a}{b} = 3 ;
    $left-&gt;{a}{d} = 5 ;
    # $result-&gt;{a}{b} == 3 !
    # $result-&gt;{a}{d} == 5 !
</pre> <h3>Hash::Merge::Simple-&gt;clone_merge( &lt;hash1&gt;, &lt;hash2&gt;, &lt;hash3&gt;, ..., &lt;hashN&gt; )</h3> <h3>Hash::Merge::Simple::clone_merge( &lt;hash1&gt;, &lt;hash2&gt;, &lt;hash3&gt;, ..., &lt;hashN&gt; )</h3>
<p>Perform a merge, clone the merge, and return the result</p>
<p>This is useful in cases where you need to ensure that the result can be tweaked without fear of giving/receiving any side effects</p>
<p>This method will use Clone to do the cloning</p> <h3>Hash::Merge::Simple-&gt;dclone_merge( &lt;hash1&gt;, &lt;hash2&gt;, &lt;hash3&gt;, ..., &lt;hashN&gt; )</h3> <h3>Hash::Merge::Simple::dclone_merge( &lt;hash1&gt;, &lt;hash2&gt;, &lt;hash3&gt;, ..., &lt;hashN&gt; )</h3>
<p>Perform a merge, clone the merge, and return the result</p>
<p>This is useful in cases where you need to ensure that the result can be tweaked without fear of giving/receiving any side effects</p>
<p>This method will use Storable (&quot;dclone&quot;) to do the cloning</p> <h2>SEE ALSO</h2>
<p>Hash::Merge</p>
<p>Catalyst::Utils</p>
<p>Clone</p>
<p>Storable</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This code was pretty much taken directly from Catalyst::Utils:</p>
<p>Sebastian Riedel &quot;sri@cpan.org&quot;</p>
<p>Yuval Kogman &quot;nothingmuch@woobling.org&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Hash-Merge-Simple&gt; or by email to bug-Hash-Merge-Simple@rt.cpan.org &lt;mailto:bug-Hash-Merge-Simple@rt.cpan.org&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Robert Krimen &lt;robertkrimen@gmail.com&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Graham Knop &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Robert Krimen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
