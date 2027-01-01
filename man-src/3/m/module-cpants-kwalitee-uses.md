---
title: "Module::CPANTS::Kwalitee::Uses(3)"
name: "module-cpants-kwalitee-uses"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee-uses/"
description: "Module::CPANTS::Kwalitee::Uses – Checks which modules are used"
---

<p>Module::CPANTS::Kwalitee::Uses – Checks which modules are used</p> <h2>SYNOPSIS</h2>
<pre><code>Check which modules are actually used in the code.</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>order</i></p>
<p>Defines the order in which Kwalitee tests should be run.</p>
<p>Returns 100.</p>
<p><i>analyse</i></p>
<p>&quot;MCK::Uses&quot; uses &quot;Module::ExtractUse&quot; to find all &quot;use&quot; statements in code (actual code and tests).</p>
<p><i>kwalitee_indicators</i></p>
<p>Returns the Kwalitee Indicators data structure.</p>
<ul> <li>use_strict</li> <li>use_warnings</li>
</ul> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2003–2006, 2009 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
