---
title: "Pod::Weaver::Plugin::Transformer(3)"
name: "pod-weaver-plugin-transformer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-plugin-transformer/"
description: "Pod::Weaver::Plugin::Transformer – apply arbitrary transformers"
---

<p>Pod::Weaver::Plugin::Transformer – apply arbitrary transformers</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This plugin acts as a Pod::Weaver::Role::Dialect that applies an arbitrary Pod::Elemental::Transformer to your input document. It is configured like this:</p>

<pre>  [-Transformer / Lists]
  transformer = List
  format_name = outline
</pre>
<p>This will end up creating a transformer like this:</p>

<pre>  my $xform = Pod::Elemental::Transformer::List-&gt;new({
    format_name =&gt; 'outline',
  });
</pre>
<p>and that transformer will then be handed the entire input Pod document.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
