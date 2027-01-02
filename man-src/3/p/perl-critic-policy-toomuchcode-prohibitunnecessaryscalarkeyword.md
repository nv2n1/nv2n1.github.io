---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitUnnecessaryScalarKeyword(3)"
name: "perl-critic-policy-toomuchcode-prohibitunnecessaryscalarkeyword"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitunnecessaryscalarkeyword/"
description: "TooMuchCode::ProhibitUnnecessaryScalarKeyword – Finds `scalar` in scalar context."
---

<p>TooMuchCode::ProhibitUnnecessaryScalarKeyword – Finds `scalar` in scalar context.</p> <h2>DESCRIPTION</h2>
<p>This policy dictates that the use of `scalar` for in statement like this needs to be removed:</p>

<pre>    my $n = scalar @items;
</pre>
<p>If the left-hand side of assignment is a single scalar variable, then the assignment is in scalar context. There is no need to add &quot;scalar&quot; keyword.</p>
