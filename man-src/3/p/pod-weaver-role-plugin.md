---
title: "Pod::Weaver::Role::Plugin(3)"
name: "pod-weaver-role-plugin"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-role-plugin/"
description: "Pod::Weaver::Role::Plugin – a Pod::Weaver plugin"
---

<p>Pod::Weaver::Role::Plugin – a Pod::Weaver plugin</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>plugin_name</h3>
<p>This name must be unique among all other plugins loaded into a weaver. In general, this will be set up by the configuration reader.</p> <h3>weaver</h3>
<p>This is the Pod::Weaver object into which the plugin was loaded. In general, this will be set up when the weaver is instantiated from config.</p> <h2>IMPLEMENTING</h2>
<p>This is the most basic role that all plugins must perform.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
