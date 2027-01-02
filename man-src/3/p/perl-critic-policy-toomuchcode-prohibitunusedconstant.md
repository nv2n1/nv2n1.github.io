---
title: "Perl::Critic::Policy::TooMuchCode::ProhibitUnusedConstant(3)"
name: "perl-critic-policy-toomuchcode-prohibitunusedconstant"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-toomuchcode-prohibitunusedconstant/"
description: "TooMuchCode::ProhibitUnusedConstant – Find unused constants."
---

<p>TooMuchCode::ProhibitUnusedConstant -- Find unused constants.</p> <h2>DESCRIPTION</h2>
<p>This policy finds constant declarations by &quot;constant&quot; pragma, and further looks to see if they exist in the rest of the code. (The scope of searching is within the same file.)</p>
<p>It identifies constants defined in two simple forms, such as:</p>

<pre>    use constant PI =&gt; 3.14;
</pre>
<p>... and</p>

<pre>    use constant { PI =&gt; 3.14, TAU =&gt; 6.28 };
</pre>
