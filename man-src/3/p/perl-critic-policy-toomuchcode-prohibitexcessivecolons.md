---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitExcessiveColons(3)"
name: "perl-critic-policy-toomuchcode-prohibitexcessivecolons"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitexcessivecolons/"
description: "TooMuchCode::ProhibitExcessiveColons – Finds '::::::::' in module names."
---

<p>TooMuchCode::ProhibitExcessiveColons – Finds '::::::::' in module names.</p> <h2>DESCRIPTION</h2>
<p>In an include statement, it is possible to have a lot of colons:</p>

<pre>    use Data::::Dumper;
</pre>
<p>... or</p>

<pre>    use Data::::::::Dumper;
</pre>
<p>As long as the number of colons is a multiple of two.</p>
<p>However, just because it is doable, does not mean it is sensible. &quot;use Data::::::Dumper&quot; will make perl look for &quot;lib/Data///Dumper.pm&quot;, which is usually the same as &quot;lib/Data/Dumper.pm&quot;.</p>
<p>This policy restrict you to use only two colons to delimit one layer of namespace.</p>
