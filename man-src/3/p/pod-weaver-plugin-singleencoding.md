---
title: "Pod::Weaver::Plugin::SingleEncoding(3)"
name: "pod-weaver-plugin-singleencoding"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-plugin-singleencoding/"
description: "Pod::Weaver::Plugin::SingleEncoding – ensure that there is exactly one =encoding of known value"
---

<p>Pod::Weaver::Plugin::SingleEncoding – ensure that there is exactly one =encoding of known value</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>The SingleEncoding plugin is a Dialect and a Finalizer.</p>
<p>During dialect translation, it will look for &quot;=encoding&quot; directives. If it finds them, it will ensure that they all agree on one encoding and remove them.</p>
<p>During document finalization, it will insert an &quot;=encoding&quot; directive at the top of the output, using the encoding previously detected. If no encoding was detected, the plugin's &quot;encoding&quot; attribute will be used instead. That defaults to UTF-8.</p>
<p>If you want to reject any &quot;=encoding&quot; directive that doesn't match your expectations, set the &quot;encoding&quot; attribute by hand.</p>
<p>No actual validation of the encoding is done. Pod::Weaver, after all, deals in text rather than bytes.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
