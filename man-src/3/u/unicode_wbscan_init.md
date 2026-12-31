---
title: "unicode_wbscan_init(3)"
name: "unicode_wbscan_init"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_wbscan_init/"
description: "unicode_wb_init, unicode_wb_next, unicode_wb_next_cnt, unicode_wb_end, unicode_wbscan_init, unicode_wbscan_next, unicode_wbscan_end, unicode_word_break – calculate word breaks"
---

<p>unicode_wb_init, unicode_wb_next, unicode_wb_next_cnt, unicode_wb_end, unicode_wbscan_init, unicode_wbscan_next, unicode_wbscan_end, unicode_word_break – calculate word breaks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_wb_info_t unicode_wb_init(int (*cb_func)(int, void *), void *cb_arg);
int unicode_wb_next(unicode_wb_info_t wb, char32_t c);
int unicode_wb_next_cnt(unicode_wb_info_t wb, const char32_t *cptr, size_t cnt);
int unicode_wb_end(unicode_wb_info_t wb);
unicode_wbscan_info_t unicode_wbscan_init(void);
int unicode_wbscan_next(unicode_wbscan_info_t wbs, char32_t c);
size_t unicode_wbscan_end(unicode_wbscan_info_t wbs);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement the unicode word breaking algorithm. Invoke <b>unicode_wb_init</b>() to initialize the word breaking algorithm. The first parameter is a callback function. The second parameter is an opaque pointer. The callback function gets invoked with two parameters. The second parameter is the opaque pointer that was given to <b>unicode_wb_init</b>(); and the opaque pointer is not subject to any further interpretation by these functions.</p>
<p><b>unicode_wb_init</b>() returns an opaque handle. Repeated invocations of <b>unicode_wb_next</b>(), passing the handle, and one unicode character defines a sequence of unicode characters over which the word breaking algorithm calculation takes place. <b>unicode_wb_next_cnt</b>() is a shortcut for invoking <b>unicode_wb_next</b>() repeatedly over an array cptr containing cnt unicode characters.</p>
<p><b>unicode_wb_end</b>() denotes the end of the unicode character sequence. After the call to <b>unicode_wb_end</b>() the word breaking unicode_wb_info_t handle is no longer valid.</p>
<p>Between the call to <b>unicode_wb_init</b>() and <b>unicode_wb_end</b>(), the callback function gets invoked exactly once for each unicode character given to <b>unicode_wb_next</b>() or <b>unicode_wb_next_cnt</b>(). Usually each call to <b>unicode_wb_next</b>() results in the callback function getting invoked immediately, but it does not have to be. It's possible that a call to <b>unicode_wb_next</b>() returns without invoking the callback function, and some subsequent call to <b>unicode_wb_next</b>() (or <b>unicode_wb_end</b>()) invokes the callback function more than once, to catch things up. The contract is that before <b>unicode_wb_end</b>() returns, the callback function gets invoked the exact number of times as the number of characters in the unicode sequence defined by the intervening calls to <b>unicode_wb_next</b>() and <b>unicode_wb_next_cnt</b>(), unless an error occurs.</p>
<p>Each call to the callback function reports the calculated wordbreaking status of the corresponding character in the unicode character sequence. If the parameter to the callback function is non zero, a word break is permitted <i>before</i> the corresponding character. A zero value indicates that a word break is prohibited <i>before</i> the corresponding character.</p>
<p>The callback function should return 0. A non-zero value indicates to the word breaking algorithm that an error has occurred. <b>unicode_wb_next</b>() and <b>unicode_wb_next_cnt</b>() return zero either if they never invoked the callback function, or if each call to the callback function returned zero. A non zero return from the callback function results in <b>unicode_wb_next</b>() and <b>unicode_wb_next_cnt</b>() immediately returning the same value.</p>
<p><b>unicode_wb_end</b>() must be invoked to destroy the word breaking handle even if <b>unicode_wb_next</b>() and <b>unicode_wb_next_cnt</b>() returned an error indication. It's also possible that, under normal circumstances, <b>unicode_wb_end</b>() invokes the callback function one or more times. The return value from <b>unicode_wb_end</b>() has the same meaning as from <b>unicode_wb_next</b>() and <b>unicode_wb_next_cnt</b>(); however in all cases after <b>unicode_wb_end</b>() returns the line breaking handle is no longer valid.</p> <h3>Word scan</h3>
<p><b>unicode_wbscan_init</b>(), <b>unicode_wbscan_next</b>() and <b>unicode_wbscan_end</b> scan for the next word boundary in a unicode character sequence. <b>unicode_wbscan_init</b>() obtains a handle, then <b>unicode_wbscan_next</b>() gets repeatedly invoked to define the unicode character sequence. <b>unicode_wbscan_end</b>() deallocates the handle and returns the number of leading characters in the unicode character sequence up to the first word break.</p>
<p>A non-0 return value from <b>unicode_wbscan_next</b>() indicates that the word boundary is already known, and any further calls to <b>unicode_wbscan_next</b>() will be ignored. <b>unicode_wbscan_end</b>() must still be called, to obtain the unicode character count.</p> <h2>SEE ALSO</h2>
<p><b>TR-29</b>[1], <b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::wordbreak</b>(3), <b><a href="/docs/linux/man/3-unicode_convert_tocase/">unicode_convert_tocase</a></b>(3), <b>unicode_line_break</b>(3), <b><a href="/docs/linux/man/3-unicode_grapheme_break/">unicode_grapheme_break</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>TR-29</dd>
</dl>
<p>https://www.unicode.org/reports/tr29/tr29-47.html</p>
