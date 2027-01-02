---
title: "Dist::Zilla::Plugin::Prereqs(3)"
name: "dist-zilla-plugin-prereqs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-prereqs/"
description: "Dist::Zilla::Plugin::Prereqs – list simple prerequisites"
---

<p>Dist::Zilla::Plugin::Prereqs – list simple prerequisites</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>  [Prereqs]
  Foo::Bar = 1.002
  MRO::Compat = 10
  Sub::Exporter = 0</code></pre><p>You can specify requirements for different phases and relationships with:</p><pre><code>  [Prereqs]
  -phase = test
  -relationship = recommends
  Fitz::Fotz    = 1.23
  Text::SoundEx = 3</code></pre><p>Remember that if you load two Prereqs plugins, each will needs its own name, added like this:</p><pre><code>  [Prereqs / PluginName]
  -phase = test
  -relationship = recommends
  Fitz::Fotz    = 1.23
  Text::SoundEx = 3</code></pre><p>If the name is the CamelCase concatenation of a phase and relationship (or just a relationship), it will set those parameters implicitly. If you use a custom name, but it does not specify the relationship, and you didn't specify either "-phase" or "-relationship", it throws the error "No -phase or -relationship specified". This is to prevent a typo that makes the name meaningless from slipping by unnoticed.</p><p>The example below is equivalent to the example above, except for the name of the resulting plugin:</p><pre><code>  [Prereqs / TestRecommends]
  Fitz::Fotz    = 1.23
  Text::SoundEx = 3</code></pre><h2>DESCRIPTION</h2>
<p>This module adds &quot;fixed&quot; prerequisites to your distribution. These are prereqs with a known, fixed minimum version that doesn't change based on platform or other conditions.</p>
<p>You can specify prerequisites for different phases and kinds of relationships. In &quot;RuntimeRequires&quot;, the phase is Runtime and the relationship is Requires. These are described in more detail in the CPAN::Meta specification.</p>
<p>The phases are:</p>
<ul> <li>configure</li> <li>build</li> <li>test</li> <li>runtime</li> <li>develop</li>
</ul>
<p>The relationship types are:</p>
<ul> <li>requires</li> <li>recommends</li> <li>suggests</li> <li>conflicts</li>
</ul>
<p>If the phase is omitted, it will default to <i>runtime</i>; thus, specifying &quot;Prereqs / Recommends&quot; in your dist.ini is equivalent to <i>RuntimeRecommends</i>.</p>
<p>Not all of these phases are useful for all tools, especially tools that only understand version 1.x CPAN::Meta files.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SEE ALSO</h2>
<ul> <li>Core Dist::Zilla plugins: @Basic, AutoPrereqs.</li> <li>The CPAN Meta specification: &quot;PREREQUISITES&quot; in CPAN::Meta.</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
