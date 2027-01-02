---
title: "Pod::Weaver::Config(3)"
name: "pod-weaver-config"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-config/"
description: "Pod::Weaver::Config – stored configuration loader role"
---

<p>Pod::Weaver::Config – stored configuration loader role</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>DESCRIPTION</h2>
<p>The config role provides some helpers for writing a configuration loader using the Config::MVP system to load and validate its configuration.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>assembler</h3>
<p>The assembler attribute must be a Config::MVP::Assembler, has a sensible default that will handle the standard needs of a config loader. Namely, it will be pre-loaded with a starting section for root configuration.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
