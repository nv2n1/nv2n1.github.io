---
title: "Dist::Zilla::Plugin::Encoding(3)"
name: "dist-zilla-plugin-encoding"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-encoding/"
description: "Dist::Zilla::Plugin::Encoding – set the encoding of arbitrary files"
---

<p>Dist::Zilla::Plugin::Encoding – set the encoding of arbitrary files</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>This plugin allows you to explicitly set the encoding on some files in your distribution. You can either specify the exact set of files (with the "filenames" parameter) or provide the regular expressions to check (using "match").</p><p>In your dist.ini:</p><pre><code>  [Encoding]
  encoding = Latin-3
  filename = t/esperanto.t  ; this file is Esperanto
  match     = ^t/urkish/    ; these are all Turkish</code></pre><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>encoding</h3>
<p>This is the encoding to set on the selected files. The special value &quot;bytes&quot; can be used to indicate raw files that should not be encoded.</p> <h3>filenames</h3>
<p>This is an arrayref of filenames to have their encoding set.</p> <h3>matches</h3>
<p>This is an arrayref of regular expressions. Any file whose name matches one of these regex will have its encoding set.</p> <h3>ignore</h3>
<p>This is an arrayref of regular expressions. Any file whose name matches one of these regex will <b>not</b> have its encoding set. Useful to ignore a few files that would otherwise be selected by &quot;matches&quot;.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
