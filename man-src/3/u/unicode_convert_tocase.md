---
title: "unicode_convert_tocase(3)"
name: "unicode_convert_tocase"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_convert_tocase/"
description: "unicode_uc, unicode_lc, unicode_tc, unicode_convert_tocase – unicode uppercase, lowercase, and titlecase character lookup"
---

<p>unicode_uc, unicode_lc, unicode_tc, unicode_convert_tocase – unicode uppercase, lowercase, and titlecase character lookup</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
char32_t unicode_uc(char32_t c);
char32_t unicode_lc(char32_t c);
char32_t unicode_tc(char32_t c);
char *unicode_convert_tocase(const char *str, const char *charset, char32_t (*first_char_func)(uncode_char), char32_t (*char_func)(uncode_char));</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_uc</b>(), <b>unicode_lc</b>(), <b>unicode_tc</b>() return the uppercase, lowercase, or the titlecase equivalent of the unicode character <i>c</i>. If this character does not have an uppercase, lowercase, or a titlecase equivalent, these functions return <i>c</i>, the same character.</p>
<p><b>unicode_convert_tocase</b>() takes the string <i>str</i> in the character set <i>charset</i>. <i>first_char_func</i> and <i>char_func</i>, each, should be <b>unicode_uc</b>, <b>unicode_lc</b>, or <b>unicode_tc</b>. <b>unicode_convert_tocase</b>() returns a malloc()ed buffer. The first unicode character in <i>str</i> gets processed by <i>first_char_func</i>, and all other characters by <i>char_func</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode_wcwidth</b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-unicode_default_chset/">unicode_default_chset</a></b>(3), <b><a href="/docs/linux/man/3-unicode_html40ent_lookup/">unicode_html40ent_lookup</a></b>(3), <b><a href="/docs/linux/man/3-unicode_category_lookup/">unicode_category_lookup</a></b>(3), <b><a href="/docs/linux/man/3-unicode_grapheme_break/">unicode_grapheme_break</a></b>(3), <b>unicode_word_break</b>(3), <b>unicode_line_break</b>(3)</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
