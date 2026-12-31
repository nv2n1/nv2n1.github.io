---
title: "courier-unicode(7)"
name: "courier-unicode"
section: "7"
letter: "c"
url: "/docs/linux/man/7-courier-unicode/"
description: "courier-unicode – Courier Unicode Library"
---

<p>courier-unicode – Courier Unicode Library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This library implements several algorithms related to the <b>Unicode Standard</b>[1]. This library uses <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) to convert text in a given character set to unicode. Any character set displayed by <b>iconv --list</b> can be specified for the corresponding character set parameter. Additionally, courier-unicode.h defines a special character string unicode_x_imap_modutf7 that specifies the pseudo-character set for the modified-UTF7 encoding used in IMAP. This string can also be appended by a space, and up to fifteen additional US-ASCII characters. The resulting character set also encodes these additional characters, in addition to unicode characters, with modified-UTF7.</p>
<p>The C++ compiler must have C++17 support. Current versions of gcc use C++17, or higher, by default and do not require extra flags. Consult the packaging documentation for the Courier Unicode Library for information on any compiler flags that are needed to build software that links with this library.</p> <h2>SEE ALSO</h2>
<p><b>unicode_bidi</b>(3), <b>unicode_canonical</b>(3), <b><a href="/docs/linux/man/3-unicode_category_lookup/">unicode_category_lookup</a></b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-unicode_default_chset/">unicode_default_chset</a></b>(3), <b>unicode_derived_core_properties</b>(3), <b>unicode_emoji_lookup</b>(3), <b>unicode_general_category_lookup</b>(3), <b><a href="/docs/linux/man/3-unicode_html40ent_lookup/">unicode_html40ent_lookup</a></b>(3), <b><a href="/docs/linux/man/3-unicode_grapheme_break/">unicode_grapheme_break</a></b>(3), <b>unicode_line_break</b>(3), <b><a href="/docs/linux/man/3-unicode_script/">unicode_script</a></b>(3), <b><a href="/docs/linux/man/3-unicode_uc/">unicode_uc</a></b>(3), <b>unicode_wcwidth</b>(3), <b>unicode_word_break</b>(3), <b>unicode::bidi</b>(3), <b>unicode::canonical</b>(3), <b>unicode::iconvert::convert</b>(3), <b>unicode::iconvert::convert_tocase</b>(3), <b>unicode::iconvert::fromu</b>(3), <b>unicode::iconvert::tou</b>(3), <b>unicode::string_converter</b>(3) <b>unicode::tolower</b>(3), <b>unicode::linebreak</b>(3), <b>unicode::wordbreak</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Unicode Standard</dd>
</dl>
<p>https://www.unicode.org/standard/standard.html</p>
