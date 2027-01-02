---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitDuplicateLiteral(3)"
name: "perl-critic-policy-toomuchcode-prohibitduplicateliteral"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitduplicateliteral/"
description: "TooMuchCode::ProhibitDuplicateLiteral – Don't repeat yourself with identical literals"
---

<p>TooMuchCode::ProhibitDuplicateLiteral – Don't repeat yourself with identical literals</p> <h2>DESCRIPTION</h2>
<p>This policy checks if there are string/number literals with identical value in the same piece of perl code. Usually that's a small signal of repeating and perhaps a small chance of refactoring.</p> <h2>CONFIGURATION</h2>
<p>Some strings/numbers may be allowed to have duplicates by listing them in the &quot;allowlist&quot; parameter in the configs:</p>

<pre>    [TooMuchCode::ProhibitDuplicateLiteral]
    allowlist = 'present' &quot;forty two&quot; 42
</pre>
<p>The values is a space-separated list of numbers or quoted string.</p>
<p>The default values in the allowlist are: &quot;0 1&quot;. These two numbers are always part of allowlist and cannot be removed.</p>
<p>Please be aware that, a string literal and its numerical literal counterpart (1 vs &quot;1&quot;) are considered to be the same. Adding &quot;42&quot; to the allowlist is the same as adding 42.</p>
