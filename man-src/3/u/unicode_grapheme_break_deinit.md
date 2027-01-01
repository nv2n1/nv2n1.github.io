---
title: "unicode_grapheme_break_deinit(3)"
name: "unicode_grapheme_break_deinit"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_grapheme_break_deinit/"
description: "unicode_grapheme_break, unicode_grapheme_break_init, unicode_grapheme_break_next, unicode_grapheme_break_deinit – unicode grapheme cluster boundary rules"
---

<p>unicode_grapheme_break, unicode_grapheme_break_init, unicode_grapheme_break_next, unicode_grapheme_break_deinit – unicode grapheme cluster boundary rules</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_grapheme_break_info_t unicode_grapheme_break_init(void);
int unicode_grapheme_next(unicode_grapheme_break_info_t handle, char32_t c);
void unicode_grapheme_deinit(unicode_grapheme_break_info_t handle);
int unicode_grapheme_break(char32_t a, char32_t b);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement the unicode grapheme cluster breaking algorithm. Invoke <b>unicode_grapheme_break_init</b>() to initialize the grapheme cluster breaking algorithm. <b>unicode_grapheme_break_init</b>() returns an opaque handle. Each subsequent call to <b>unicode_grapheme_break_next</b>() passes this handle, and the next character. <b>unicode_grapheme_break_next</b>() returns a non-0 value if there's a grapheme break before the character, in a sequence of Unicode characters. <b>unicode_grapheme_break_deinit</b>() releases all resources used by the grapheme breaking handle, and the unicode_grapheme_break_info_t handle is no longer valid after this call.</p>
<p>The first call to <b>unicode_grapheme_break_next</b>() always returns non-0, as per the GB1 rule.</p>
<p><b>unicode_grapheme_break</b>() is a simplified interface that returns non-zero if there is a grapheme break between two unicode characters <i>a</i> and <i>b</i>. This is is equivalent to calling <b>unicode_grapheme_break_init</b>(), followed by two calls to <b> unicode_grapheme_break_next</b>(), and finally <b>unicode_grapheme_break_deinit</b>(), then returning the result of the second call to <b>unicode_grapheme_break_next</b>().</p> <h2>SEE ALSO</h2>
<p><b>TR-29</b>[1], <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b><a href="/docs/linux/man/3-unicode_convert_tocase/">unicode_convert_tocase</a></b>(3), <b>unicode_line_break</b>(3), <b>unicode_word_break</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>TR-29</dd>
</dl>
<p>https://www.unicode.org/reports/tr29/tr29-47.html</p>
