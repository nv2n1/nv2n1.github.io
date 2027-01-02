---
title: "Number::Tolerant::Union(3)"
name: "number-tolerant-union"
section: "3"
letter: "n"
url: "/docs/linux/man/3-number-tolerant-union/"
description: "Number::Tolerant::Union – unions of tolerance ranges"
---

<p>Number::Tolerant::Union – unions of tolerance ranges</p> <h2>VERSION</h2>
<p>version 1.710</p> <h2>SYNOPSIS</h2>
<pre><code> use Number::Tolerant;
 my $range1 = tolerance(10 =&gt; to =&gt; 12);
 my $range2 = tolerance(14 =&gt; to =&gt; 16);
 my $union = $range1 | $range2;
 if ($11 == $union) { ... } # this will happen
 if ($12 == $union) { ... } # so will this
 if ($13 == $union) { ... } # nothing will happen here
 if ($14 == $union) { ... } # this will happen
 if ($15 == $union) { ... } # so will this</code></pre><h2>DESCRIPTION</h2>
<p>Number::Tolerant::Union is used by Number::Tolerant to represent the union of multiple tolerances. A subset of the same operators that function on a tolerance will function on a union of tolerances, as listed below.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $union = Number::Tolerant::Union-&gt;new(@list_of_tolerances);
</pre>
<p>There is a &quot;new&quot; method on the Number::Tolerant::Union class, but unions are meant to be created with the &quot;|&quot; operator on a Number::Tolerant tolerance.</p>
<p>The arguments to &quot;new&quot; are a list of numbers or tolerances to be unioned.</p>
<p>Intersecting ranges are not converted into a single range, but this may change in the future. (For example, the union of &quot;5 to 10&quot; and &quot;7 to 12&quot; is not &quot;5 to 12.&quot;)</p> <h3>options</h3>
<p>This method will return a list of all the acceptable options for the union.</p> <h3>Overloading</h3>
<p>Tolerance unions overload a few operations, mostly comparisons.</p>
<dl> 
<dt>numification</dt> 
<dd>Unions numify to undef. If there's a better idea, I'd love to hear it.</dd> 
<dt>stringification</dt> 
<dd>A tolerance stringifies to a short description of itself. This is a set of the union's options, parentheses-enclosed and joined by the word &quot;or&quot;</dd> 
<dt>equality</dt> 
<dd>A number is equal to a union if it is equal to any of its options.</dd> 
<dt>comparison</dt> 
<dd>A number is greater than a union if it is greater than all its options. <p>A number is less than a union if it is less than all its options.</p> </dd> 
<dt>union intersection</dt> 
<dd>An intersection (&quot;&amp;&quot;) with a union is commutted across all options. In other words:  <pre> (a | b | c) &amp; d  ==yields==&gt; ((a &amp; d) | (b &amp; d) | (c &amp; d))
    </pre> <p>Options that have no intersection with the new element are dropped. The intersection of a constant number and a union yields that number, if the number was in the union's ranges and otherwise yields nothing.</p> </dd>
</dl> <h2>TODO</h2>
<p>Who knows. Collapsing overlapping options, probably.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
