---
title: "Module::CPANTS::Kwalitee::NeedsCompiler(3)"
name: "module-cpants-kwalitee-needscompiler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-kwalitee-needscompiler/"
description: "Module::CPANTS::Kwalitee::NeedsCompiler – Checks if the module needs a (probably C) compiler"
---

<p>Module::CPANTS::Kwalitee::NeedsCompiler – Checks if the module needs a (probably C) compiler</p> <h2>SYNOPSIS</h2>
<pre><code>Checks if there is some indication in the module that it needs a C compiler to build and install</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>order</i></p>
<p>Defines the order in which Kwalitee tests should be run.</p>
<p>Returns 200.</p>
<p><i>analyse</i></p>
<p>Checks for file with <i>.c</i>, <i>.h</i> or <i>.xs</i> extensions. Check is the module depends on any of the Inline:: modules or on ExtUtils::CBuilder or ExtUtils::ParseXS.</p>
<p><i>TODO:</i></p>
<p>How to recognize cases such as https://metacpan.org/release/GAAS/Perl-API-0.01/ and https://metacpan.org/release/Term-Size-Perl that generate the .c files during installation</p>
<p>In addition there are modules that can work without their XS part. E.g. Scalar-List-Utils, Net-DNS, Template-Toolkit For our purposes these all should be marked as &quot;need C compiler&quot; as they need it for their full functionality and speed.</p>
<p><i>kwalitee_indicators</i></p>
<p>No Kwalitee Indicator.</p> <h2>SEE ALSO</h2>
<p>Module::CPANTS::Analyse</p> <h2>AUTHOR</h2>
<p>Gábor Szabó &lt;https://metacpan.org/author/szabgab&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2006–2008 Gábor Szabó &lt;https://metacpan.org/author/szabgab&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
