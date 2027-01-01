---
title: "unicode::iconvert::tou(3)"
name: "unicode-iconvert-tou"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-iconvert-tou/"
description: "unicode::iconvert::tou – template for converting text sequence to unicode"
---

<p>unicode::iconvert::tou – template for converting text sequence to unicode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
auto convert(beg_iter_t &amp;&amp;beg_iter, end_iter_t &amp;&amp;end_iter, const std::string &amp;charset, bool &amp;errflag, output_iter_t &amp;&amp;output_iter);
bool convert(input_iter_t beg_iter, input_iter_t end_iter, const std::string &amp;charset, std::u32string &amp;out_buf);
std::pair&lt;std::u32string, bool&gt; convert(const std::string_view &amp;text, const std::string &amp;charset);</code></pre><h2>DESCRIPTION</h2>
<p>These template functions convert text in a given character set to unicode characters. <i>beg_iter</i> and <i>end_iter</i> define an input sequence of chars in the <i>charset</i> character set. They get converted to unicode characters. <i>output_iter</i> is an output iterator that <b>convert</b>() iterates over char32_ts:</p>
<p>If <i>output_iter</i> is an lvalue, <b>convert</b>()'s parameter is a reference to the output iterator which gets updated in place and <b>convert</b>() returns void. If <i>output_iter</i> is an rvalue <b>convert</b>() returns the value of the output iterator after iterating over the converted character sequence. <i>errflag</i>, passed by reference, gets set to true if some character could not be converted to unicode, from the specified character set, and false if the conversion completed without errors.</p>
<p>An overloaded <b>convert</b>() puts the unicode character sequence into a vector of char32_ts, instead of an output sequence, and returned the error flag. Finally, a single std::string specifies the character string, instead of a beginning and an ending iterator, and returns a std::pair with the converted unicode text in a vector, and the error flag.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::convert::convert</b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
