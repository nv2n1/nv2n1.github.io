---
title: "Dist::Zilla::MVP::Assembler(3)"
name: "dist-zilla-mvp-assembler"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-mvp-assembler/"
description: "Dist::Zilla::MVP::Assembler – Dist::Zilla-specific subclass of Config::MVP::Assembler"
---

<p>Dist::Zilla::MVP::Assembler – Dist::Zilla-specific subclass of Config::MVP::Assembler</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p><b>Take this next bit seriously!</b> If you don't understand how Config::MVP works, reading about how the Dist::Zilla-specific Assembler works is not going to be useful.</p>
<p>Dist::Zilla::MVP::Assembler extends Config::MVP::Assembler and composes Config::MVP::Assembler::WithBundles. For potential plugin bundles (things composing Dist::Zilla::Role::PluginBundle)</p>
<p>The Assembler has chrome, so it can log and will (eventually) be able to get input from the user.</p>
<p>The Assembler's &quot;expand_package&quot; method delegates to Dist::Zilla::Util's expand_config_package_name method.</p>
<p>The Assembler will throw an exception if it is instructed to add a value for &quot;plugin_name&quot; or &quot;zilla&quot;.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
