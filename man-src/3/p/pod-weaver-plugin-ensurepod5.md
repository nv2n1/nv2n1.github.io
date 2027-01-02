---
title: "Pod::Weaver::Plugin::EnsurePod5(3)"
name: "pod-weaver-plugin-ensurepod5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-plugin-ensurepod5/"
description: "Pod::Weaver::Plugin::EnsurePod5 – ensure that the Pod5 translator has been run on this document"
---

<p>Pod::Weaver::Plugin::EnsurePod5 – ensure that the Pod5 translator has been run on this document</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This plugin is very, very simple: it runs the Pod5 transformer on the input document and removes any leftover whitespace-only Nonpod elements. If non-whitespace-only Nonpod elements are found, an exception is raised.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
