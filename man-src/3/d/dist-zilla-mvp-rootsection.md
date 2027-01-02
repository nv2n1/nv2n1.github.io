---
title: "Dist::Zilla::MVP::RootSection(3)"
name: "dist-zilla-mvp-rootsection"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-mvp-rootsection/"
description: "Dist::Zilla::MVP::RootSection – a standard section in Dist::Zilla's configuration sequence"
---

<p>Dist::Zilla::MVP::RootSection – a standard section in Dist::Zilla's configuration sequence</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This is a subclass of Config::MVP::Section, used as the starting section by Dist::Zilla::MVP::Assembler::Zilla. It has a number of useful defaults, as well as a &quot;zilla&quot; attribute which will, after section finalization, contain a Dist::Zilla object with which subsequent plugin sections may register.</p>
<p>Those useful defaults are:</p>
<ul> <li>name defaults to _</li> <li>aliases defaults to { author =&gt; 'authors' }</li> <li>multivalue_args defaults to [ 'authors' ]</li>
</ul> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
