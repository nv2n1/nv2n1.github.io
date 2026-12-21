---
title: "Text::WrapI18N(3)"
name: "text-wrapi18n"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-wrapi18n/"
description: "Text::WrapI18N – Line wrapping module with support for multibyte, fullwidth, and combining characters and languages without whitespaces between words"
---

<p>Text::WrapI18N – Line wrapping module with support for multibyte, fullwidth, and combining characters and languages without whitespaces between words</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::WrapI18N qw(wrap $columns);
  wrap(firstheader, nextheader, texts);</code></pre><h2>DESCRIPTION</h2>
<p>This module intends to be a better Text::Wrap module. This module is needed to support multibyte character encodings such as UTF-8, EUC-JP, EUC-KR, GB2312, and Big5. This module also supports characters with irregular widths, such as combining characters (which occupy zero columns on terminal, like diacritical marks in UTF-8) and fullwidth characters (which occupy two columns on terminal, like most of east Asian characters). Also, minimal handling of languages which doesn't use whitespaces between words (like Chinese and Japanese) is supported.</p>
<p>Like Text::Wrap, hyphenation and &quot;kinsoku&quot; processing are not supported, to keep simplicity.</p>
<p><i>wrap(firstheader, nextheader, texts)</i> is the main subroutine of Text::WrapI18N module to execute the line wrapping. Input parameters and output data emulate Text::Wrap. The texts have to be written in locale encoding.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/7-utf-8/">utf-8</a></b>(7), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Tomohiro KUBOTA, &lt;kubota@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003 by Tomohiro KUBOTA</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
