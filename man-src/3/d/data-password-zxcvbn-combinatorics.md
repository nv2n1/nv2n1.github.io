---
title: "Data::Password::zxcvbn::Combinatorics(3)"
name: "data-password-zxcvbn-combinatorics"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-password-zxcvbn-combinatorics/"
description: "Data::Password::zxcvbn::Combinatorics – some combinatorial functions"
---

<p>Data::Password::zxcvbn::Combinatorics – some combinatorial functions</p> <h2>VERSION</h2>
<p>version 1.1.3</p> <h2>DESCRIPTION</h2>
<p>This module provides a few combinatorial functions that are used throughout the library.</p> <h2>FUNCTIONS</h2> <h3>&quot;nCk&quot;</h3>
<pre>  my $combinations = nCk($available,$taken);
</pre>
<p>Returns the binomial coefficient:</p>

<pre> / $available \
 |            |
 \   $taken   /
</pre> <h3>&quot;enumerate_substitution_maps&quot;</h3>
<pre> my $enumeration = enumerate_substitution_maps(\%substitutions);
</pre>
<p>Given a hashref of arrayrefs, interprets it as a map of substitutions. Returns an arrayref of hashrefs, containing all reverse-substitutions.</p>
<p>For example, given:</p>

<pre> {'a' =&gt; ['@', '4']}
</pre>
<p>(&quot;'a' can be replaced with either '@' or '4'&quot;)</p>
<p>it returns:</p>

<pre>  [{'@' =&gt; 'a'}, {'4' =&gt; 'a'}] ],
</pre>
<p>(&quot;in one case, '@' could have been substituted for 'a'; in the other, '4' could have been substituted for 'a'&quot;)</p> <h3>&quot;factorial&quot;</h3>
<pre>  my $fact = factorial($number);
</pre>
<p>Returns the factorial of the given number.</p> <h2>AUTHOR</h2>
<p>Gianni Ceccarelli &lt;gianni.ceccarelli@broadbean.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by BroadBean UK, a CareerBuilder Company.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
