---
title: "unicode::iconvert::convert_tocase(3)"
name: "unicode-iconvert-convert_tocase"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-iconvert-convert_tocase/"
description: "unicode::iconvert::convert_tocase – unicode uppercase, lowercase, and titlecase conversion"
---

<p>unicode::iconvert::convert_tocase – unicode uppercase, lowercase, and titlecase conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
std::string unicode::iconvert::convert_tocase(const std::string &amp;text, const std::string &amp;charset, char32_t (*first_char_func)(char32_t), char32_t (*char_func)(char32_t));
std::string unicode::iconvert::convert_tocase(const std::string &amp;text, const std::string &amp;charset, bool &amp;err, char32_t (*first_char_func)(char32_t), char32_t (*char_func)(char32_t));</code></pre><h2>DESCRIPTION</h2>
<p>The overloaded <b>unicode::convert::convert_tocase</b>() function converts the <i>text</i> parameter, in the <i>charset</i> characters to lowercase, uppercase, and titlecase. <i>text</i> gets converted, internally, into unicode. <i>first_char_func</i> and <i>char_func</i> are either: <b>unicode_lc</b>, <b>unicode_uc</b>, or <b>unicode_tc</b>. If the converted text string is not empty, <i>first_char_func</i> converts the first unicode character in the text string, and <i>char_func</i> converts any remaining characters. <b>unicode_lc</b> converts its character to lowercase, <b>unicode_uc</b> to uppercase, and <b>unicode_tc</b> to titlecase. Finally, the unicode string gets converted back to <i>charset</i>, which gets returned.</p>
<p>The optional <i>err</i> parameter gets set to true if an error was encounted converting the text string to or from unicode.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::convert::convert</b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
