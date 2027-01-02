---
title: "Dist::Zilla::File::FromCode(3)"
name: "dist-zilla-file-fromcode"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-file-fromcode/"
description: "Dist::Zilla::File::FromCode – a file whose content is (re-)built on demand"
---

<p>Dist::Zilla::File::FromCode – a file whose content is (re-)built on demand</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This represents a file whose contents will be generated on demand from a callback or method name.</p>
<p>It has one attribute, &quot;code&quot;, which may be a method name (string) or a coderef. When the file's &quot;content&quot; method is called, the code is used to generate the content. This content is <i>not</i> cached. It is recomputed every time the content is requested.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>code_return_type</h3>
<p>'text' or 'bytes'</p> <h3>encoding</h3> <h3>content</h3> <h3>encoded_content</h3> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
