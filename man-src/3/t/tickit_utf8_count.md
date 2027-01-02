---
title: "tickit_utf8_count(3)"
name: "tickit_utf8_count"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_utf8_count/"
description: "tickit_utf8_count, tickit_utf8_countmore – count characters in Unicode strings"
---

<p>tickit_utf8_count, tickit_utf8_countmore – count characters in Unicode strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct {
    size_t bytes;
    int    codepoints;
    int    graphemes;
    int    columns;
} TickitStringPos;
size_t tickit_utf8_count(const char *str, TickitStringPos *pos,
    const TickitStringPos *limit);
size_t tickit_utf8_countmore(const char *str, TickitStringPos *pos,
    const TickitStringPos *limit);
size_t tickit_utf8_ncount(const char *str, size_t len,
    TickitStringPos *pos, const TickitStringPos *limit);
size_t tickit_utf8_ncountmore(const char *str, size_t len,
    TickitStringPos *pos, const TickitStringPos *limit);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_utf8_count</b>() counts characters in the given Unicode string, which must be in <small>UTF-8</small> encoding. It starts at the beginning of the string and counts forward over codepoints and graphemes, incrementing the counters in <i>pos</i> until it reaches a limit. It will not go further than any of the limits given by the <i>limits</i> structure (where the value -1 indicates no limit of that type). It will never split a codepoint in the middle of a <small>UTF-8</small> sequence, nor will it split a grapheme between its codepoints; it is therefore possible that the function returns before any of the limits have been reached, if the next whole grapheme would involve going past at least one of the specified limits. The function will also stop when it reaches the end of <i>str</i>. It returns the total number of bytes it has counted over.</p>
<p>The <i>bytes</i> member counts <small>UTF-8</small> bytes which encode individual codepoints. For example the Unicode character <small>U+00E9</small> is encoded by two bytes 0xc3, 0xa9; it would increment the <i>bytes</i> counter by 2 and the <i>codepoints</i> counter by 1.</p>
<p>The <i>codepoints</i> member counts individual Unicode codepoints.</p>
<p>The <i>graphemes</i> member counts whole composed graphical clusters of codepoints, where combining accents which count as individual codepoints do not count as separate graphemes. For example, the codepoint sequence <small>U+0065 U+0301</small> would increment the <i>codepoint</i> counter by 2 and the <i>graphemes</i> counter by 1.</p>
<p>The <i>columns</i> member counts the number of screen columns consumed by the graphemes. Most graphemes consume only 1 column, but some are defined in Unicode to consume 2.</p>
<p><b>tickit_utf8_countmore</b>() is similar to <b>tickit_utf8_count</b>() except it will not zero any of the counters before it starts. It can continue counting where a previous call finished. In particular, it will assume that it is starting at the beginning of a <small>UTF-8</small> sequence that begins a new grapheme; it will not check these facts and the behavior is undefined if these assumptions do not hold. It will begin at the offset given by <i>pos.bytes</i>.</p>
<p>The <b>tickit_utf8_ncount</b>() and <b>tickit_utf8_ncountmore</b>() variants are similar except that they read no more than <i>len</i> bytes from the string and do not require it to be <small>NUL</small> terminated. They will still stop at a <small>NUL</small> byte if one is found before <i>len</i> bytes have been read.</p>
<p>These functions will all immediately abort if any C0 or C1 control byte other than <small>NUL</small> is encountered, returning the value -1. In this circumstance, the <i>pos</i> structure will still be updated with the progress so far.</p> <h2>USAGE</h2>
<p>Typically, these functions would be used either of two ways.</p>
<p>When given a value in <i>limit.bytes</i> (or no limit and simply using string termination), <b>tickit_utf8_count</b>() will yield the width of the given string in terminal columns, in the <i>pos.columns</i> field.</p>
<p>When given a value in <i>limit.columns</i>, <b>tickit_utf8_count</b>() will yield the number of bytes of that string that will consume the given space on the terminal.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_utf8_count</b>() and <b>tickit_utf8_countmore</b>() return the number of bytes they have skipped over this call, or -1 if they encounter a C0 or C1 byte other than <small>NUL .</small></p> <h2>SEE ALSO</h2>
<p><b>tickit_stringpos_zero</b>(3), <b>tickit_stringpos_limit_bytes</b>(3), <b>tickit_utf8_mbswidth</b>(3), <b>tickit</b>(7)</p>
