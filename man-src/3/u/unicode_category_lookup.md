---
title: "unicode_category_lookup(3)"
name: "unicode_category_lookup"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_category_lookup/"
description: "unicode_category_lookup, unicode_isalnum, unicode_isalpha, unicode_isblank, unicode_isdigit, unicode_isgraph, unicode_islower, unicode_ispunct, unicode_isspace, unicode_isupper – unicode character categorization"
---

<p>unicode_category_lookup, unicode_isalnum, unicode_isalpha, unicode_isblank, unicode_isdigit, unicode_isgraph, unicode_islower, unicode_ispunct, unicode_isspace, unicode_isupper – unicode character categorization</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
uint32_t unicode_category_lookup(char32_t c);
int unicode_isalnum(char32_t c);
int unicode_isalpha(char32_t c);
int unicode_isblank(char32_t c);
int unicode_isdigit(char32_t c);
int unicode_isgraph(char32_t c);
int unicode_islower(char32_t c);
int unicode_ispunct(char32_t c);
int unicode_isspace(char32_t c);
int unicode_isupper(char32_t c);</code></pre><h2>DESCRIPTION</h2>
<p><b>unicode_category_lookup</b>() looks up the <b>unicode character's categorization</b>[1]. <b>unicode_category_lookup</b>() returns a 32 bit value. The value's UNICODE_CATEGORY_1 bits specify the first level of the unicode character's category, with UNICODE_CATEGORY_2, UNICODE_CATEGORY_3, and UNICODE_CATEGORY_4 bits specifying the 2nd, 3rd, and 4th level, if given. A value of 0 for each corresponding bit set indicates that no category is specified for this level, for this character; otherwise the possible values are defined in &lt;courier-unicode.h&gt;.</p>
<p>The remaining functions implement comparable equivalents of their non-unicode versions in the standard C library, as follows:</p>
<p><b>unicode_isalnum</b>()</p>
<p>Returns non-0 for all <b>unicode_isalpha</b>() or <b>unicode_isdigit</b>().</p>
<p><b>unicode_isalpha</b>()</p>
<p>Returns non-0 for all UNICODE_CATEGORY_1_LETTER.</p>
<p><b>unicode_isblank</b>()</p>
<p>Return non-0 for TAB, and all UNICODE_CATEGORY_2_SPACE.</p>
<p><b>unicode_isdigit</b>()</p>
<p>Returns non-0 for all UNICODE_CATEGORY_1_NUMBER | UNICODE_CATEGORY_2_DIGIT, only (no third categories).</p>
<p><b>unicode_isgraph</b>()</p>
<p>Returns non-0 for all codepoints above SPACE which are not <b>unicode_isspace</b>().</p>
<p><b>unicode_islower</b>()</p>
<p>Returns non-0 for all <b>unicode_isalpha</b>() for which the character is equal to <b><a href="/docs/linux/man/3-unicode_lc/">unicode_lc</a></b>(3) of itself.</p>
<p><b>unicode_ispunct</b>()</p>
<p>Returns non-0 for all UNICODE_CATEGORY_1_PUNCTUATION.</p>
<p><b>unicode_isspace</b>()</p>
<p>Returns non-0 for unicode_isblank() or for unicode characters with linebreaking properties of BK, CR, LF, NL, and SP.</p>
<p><b>unicode_isupper</b>()</p>
<p>Returns non-0 for all <b>unicode_isalpha</b>() for which the character is equal to <b><a href="/docs/linux/man/3-unicode_uc/">unicode_uc</a></b>(3) of itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b><a href="/docs/linux/man/3-unicode_convert_tocase/">unicode_convert_tocase</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>unicode character's categorization</dd>
</dl>
<p>https://unicode.org/notes/tn36/</p>
