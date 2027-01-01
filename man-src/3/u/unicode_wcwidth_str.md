---
title: "unicode_wcwidth_str(3)"
name: "unicode_wcwidth_str"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_wcwidth_str/"
description: "unicode_wcwidth, unicode_wcwidth_str – width of a Unicode character string"
---

<p>unicode_wcwidth, unicode_wcwidth_str – width of a Unicode character string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
int unicode_wcwidth(char32_t c);
size_t unicode_wcwidth_str(const char32_t *str);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_wcwidth</b> returns 1 for regular Unicode characters, 0 for control characters, and 2 for characters that normally take up the width of two regular characters on a text console.</p>
<p><b>unicode_wcwidth_str</b> adds up <b>unicode_wcwidth</b> of all characters in the null-terminated string and returns the total</p> <h2>BUGS</h2>
<p>The width of a Unicode character is looked up in the Unicode database, and not your terminal's character set font. Hopefully your terminal's character set font is Unicide-compatible.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b><a href="/docs/linux/man/3-unicode_uc/">unicode_uc</a></b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-unicode_default_chset/">unicode_default_chset</a></b>(3), <b><a href="/docs/linux/man/3-unicode_html40ent_lookup/">unicode_html40ent_lookup</a></b>(3), <b><a href="/docs/linux/man/3-unicode_category_lookup/">unicode_category_lookup</a></b>(3), <b><a href="/docs/linux/man/3-unicode_grapheme_break/">unicode_grapheme_break</a></b>(3), <b>unicode_word_break</b>(3), <b>unicode_line_break</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
