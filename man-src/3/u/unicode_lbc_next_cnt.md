---
title: "unicode_lbc_next_cnt(3)"
name: "unicode_lbc_next_cnt"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_lbc_next_cnt/"
description: "unicode_lbc_next_cnt – calculate mandatory or allowed line breaks"
---

<p>unicode_line_break, unicode_lb_init, unicode_lb_set_opts, unicode_lb_next, unicode_lb_next_cnt, unicode_lb_end, unicode_lbc_init, unicode_lbc_set_opts, unicode_lbc_next, unicode_lbc_next_cnt, unicode_lbc_end - calculate mandatory or allowed line breaks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
unicode_lb_info_t unicode_lb_init(int (*cb_func)(int, void *), void *cb_arg);
void unicode_lb_set_opts(unicode_lb_info_t lb, int opts);
int unicode_lb_next(unicode_lb_info_t lb, char32_t c);
int unicode_lb_next_cnt(unicode_lb_info_t lb, const char32_t *cptr, size_t cnt);
int unicode_lb_end(unicode_lb_info_t lb);
unicode_lbc_info_t unicode_lbc_init(int (*cb_func)(int, char32_t, void *), void *cb_arg);
void unicode_lbc_set_opts(unicode_lbc_info_t lb, int opts);
int unicode_lbc_next(unicode_lb_info_t lb, char32_t c);
int unicode_lbc_next_cnt(unicode_lb_info_t lb, const char32_t *cptr, size_t cnt);
int unicode_lbc_end(unicode_lb_info_t lb);</code></pre><h2>DESCRIPTION</h2>
<p>These functions implement the unicode line breaking algorithm. Invoke <b>unicode_lb_init</b>() to initialize the line breaking algorithm. The first parameter is a callback function. The second parameter is an opaque pointer. The callback function gets invoked with two parameters. The first parameter is one of three values: UNICODE_LB_MANDATORY, UNICODE_LB_NONE, or UNICODE_LB_ALLOWED, as described below. The second parameter is the opaque pointer that was passed to <b>unicode_lb_init</b>(); the opaque pointer is not subject to any further interpretation by these functions.</p>
<p><b>unicode_lb_init</b>() returns an opaque handle. Repeated invocations of <b>unicode_lb_next</b>(), passing the handle and one unicode character at a time, defines a sequence of unicode characters over which the line breaking algorithm calculation takes place. <b>unicode_lb_next_cnt</b>() is a shortcut for invoking <b>unicode_lb_next</b>() repeatedly over an array cptr containing cnt unicode characters.</p>
<p><b>unicode_lb_end</b>() denotes the end of the unicode character sequence. After the call to <b>unicode_lb_end</b>() the line breaking unicode_lb_info_t handle is no longer valid.</p>
<p>Between the call to <b>unicode_lb_init</b>() and <b>unicode_lb_end</b>(), the callback function gets invoked exactly once for each unicode character given to <b>unicode_lb_next</b>() or <b>unicode_lb_next_cnt</b>(). Usually each call to <b>unicode_lb_next</b>() results in the callback function getting invoked immediately, but it does not have to be. It's possible that a call to <b>unicode_lb_next</b>() returns without invoking the callback function, and some subsequent call to <b>unicode_lb_next</b>() (or <b>unicode_lb_end</b>()) invokes the callback function more than once, to catch up. The contract is that before <b>unicode_lb_end</b>() returns, the callback function gets invoked the exact number of times as the number of characters in the unicode sequence defined by the intervening calls to <b>unicode_lb_next</b>() and <b>unicode_lb_next_cnt</b>(), unless an error occurs.</p>
<p>Each call to the callback function reports the calculated line breaking status of the corresponding character in the unicode character sequence:</p>
<p>UNICODE_LB_MANDATORY</p>
<p>A line break is MANDATORY <i>before</i> the corresponding character.</p>
<p>UNICODE_LB_NONE</p>
<p>A line break is PROHIBITED <i>before</i> the corresponding character.</p>
<p>UNICODE_LB_ALLOWED</p>
<p>A line break is OPTIONAL <i>before</i> the corresponding character.</p>
<p>The callback function should return 0. A non-zero value indicates to the line breaking algorithm that an error has occurred. <b>unicode_lb_next</b>() and <b>unicode_lb_next_cnt</b>() return zero either if they never invoked the callback function, or if each call to the callback function returned zero. A non zero return from the callback function results in <b>unicode_lb_next</b>() and <b>unicode_lb_next_cnt</b>() immediately returning the same value.</p>
<p><b>unicode_lb_end</b>() must be invoked to destroy the line breaking handle even if <b>unicode_lb_next</b>() and <b>unicode_lb_next_cnt</b>() returned an error indication. It's also possible that, under normal circumstances, <b>unicode_lb_end</b>() invokes the callback function one or more times. The return value from <b>unicode_lb_end</b>() has the same meaning as from <b>unicode_lb_next</b>() and <b>unicode_lb_next_cnt</b>(); however in all cases after <b>unicode_lb_end</b>() returns the line breaking handle is no longer valid.</p> <h3>Alternative callback function</h3>
<p><b>unicode_lbc_init</b>(), <b>unicode_lbc_next</b>(), <b>unicode_lbc_next_cnt</b>(), <b>unicode_lbc_end</b>() are alternative functions that implement the same algorithm. The only difference is that the callback function receives an extra parameter, the unicode character value to which the line breaking status applies to, passed through from the input unicode character sequence.</p> <h3>Options</h3>
<p><b>unicode_lb_set_opts</b>() and <b>unicode_lbc_set_opts</b>() enable non-default options for the line breaking algorithm. These functions must be called immediately after <b>unicode_lb_init</b>() or <b>unicode_lbc_init</b>(), and before any other function. <i>opts</i> is a bitmask that can contain the following values:</p>
<p>UNICODE_LB_OPT_PRBREAK</p>
<p>Enables a modified LB24 rule. This prevents plus signs, as in “C++” from breaking. This flag adds the following rules to the LB24 rule:</p> <pre>			PR x PR
			AL x PR
		        ID x PR</pre> <p>UNICODE_LB_OPT_SYBREAK</p>
<p>Tailored breaking rules for the “/” character. This prevents breaking after the “/” character (think URLs); including an exception to the “x SY” rule in LB13. This flag adds the following rules to the LB24 rule:</p> <pre>			SY x EX
			SY x AL
			SY x ID
		        SP ÷ SY, which takes precedence over &quot;x SY&quot;.</pre> <p>UNICODE_LB_OPT_DASHWJ</p>
<p>This flag reclassifies U+2013 and U+2014 as class WJ, prohibiting breaks before and after the m-dash and the n-dash unicode characters.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::linebreak</b>(3), <b>TR-14</b>[1]</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>TR-14</dd>
</dl>
<p>https://www.unicode.org/reports/tr14/tr14-55.html</p>
