---
title: "Perl::Critic::Policy::RegularExpressions::ProhibitUnusedCapture(3)"
name: "perl-critic-policy-regularexpressions-prohibitunusedcapture"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-regularexpressions-prohibitunusedcapture/"
description: "Perl::Critic::Policy::RegularExpressions::ProhibitUnusedCapture – Only use a capturing group if you plan to use the captured value."
---

<p>Perl::Critic::Policy::RegularExpressions::ProhibitUnusedCapture – Only use a capturing group if you plan to use the captured value.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Perl regular expressions have multiple types of grouping syntax. The basic parentheses (e.g. &quot;m/(foo)/&quot;) captures into the magic variable $1. Non-capturing groups (e.g. &quot;m/(?:foo)/&quot;) are useful because they have better runtime performance and do not copy strings to the magic global capture variables.</p>
<p>It's also easier on the maintenance programmer if you consistently use capturing vs. non-capturing groups, because that programmer can tell more easily which regexps can be refactored without breaking surrounding code which may use the captured values.</p> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>CAVEATS</h2> <h3>&quot;qr//&quot; interpolation</h3>
<p>This policy can be confused by interpolation of &quot;qr//&quot; elements, but those are always false negatives. For example:</p>

<pre>    my $foo_re = qr/(foo)/;
    my ($foo) = m/$foo_re (bar)/x;
</pre>
<p>A human can tell that this should be a violation because there are two captures but only the first capture is used, not the second. The policy only notices that there is one capture in the regexp and remains happy.</p> <h3>&quot;@-&quot;, &quot;@+&quot;, $LAST_MATCH_START and $LAST_MATCH_END</h3>
<p>This policy will only recognize capture groups referred to by these variables if the use is subscripted by a literal integer.</p> <h3>$^N and $LAST_SUBMATCH_RESULT</h3>
<p>This policy will not recognize capture groups referred to only by these variables, because there is in general no way by static analysis to determine which capture group is referred to. For example,</p>

<pre>    m/ (?: (A[[:alpha:]]+) | (N\d+) ) (?{$foo=$^N}) /smx
</pre>
<p>makes use of the first capture group if it matches, or the second capture group if the first does not match but the second does.</p> <h3><b>split()</b></h3>
<p>Normally, this policy thinks that if a capture is used at all it must be used before the next regular expression in the same scope. The regular expression in a split() needs to be exempted because it does not affect the caller's capture variables.</p>
<p>At present, this policy recognizes and exempts the regular expressions in</p>

<pre>    split /.../, ...
</pre>
<p>and</p>

<pre>    split( /.../, ... )
</pre>
<p>but more exotic syntax may produce false positives.</p> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2023 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module</p>
