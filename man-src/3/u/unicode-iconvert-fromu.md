---
title: "unicode::iconvert::fromu(3)"
name: "unicode-iconvert-fromu"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-iconvert-fromu/"
description: "unicode::iconvert::fromu – template for converting text sequence from unicode"
---

<p>unicode::iconvert::fromu – template for converting text sequence from unicode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
auto unicode::iconvert::fromu::convert(beg_iter_t &amp;&amp;beg_iter, end_iter_t &amp;&amp;end_iter, const std::string &amp;charset, output_iter_t &amp;&amp;output_iter, bool &amp;errflag);
void unicode::iconvert::fromu::convert(input_iter_t beg_iter, input_iter_t end_iter, const std::string &amp;charset, std::string &amp;out_buf, bool &amp;errflag);
std::pair&lt;std::string, bool&gt; unicode::iconvert::fromu::convert(const std::u32string_view &amp;text, const std::string &amp;charset);</code></pre><h2>DESCRIPTION</h2>
<p>These template functions convert unicode characters to text in the given character set. <i>beg_iter</i> and <i>end_iter</i> define an input sequence of char32_ts. They get converted to unicode characters. <i>output_iter</i> is an output iterator that <b>convert</b>() iterates over chars in the specified character set. If <i>output_iter</i> is an lvalue, <b>convert</b>()'s parameter is a reference to the output iterator which gets updated in place and <b>convert</b>() returns void. If <i>output_iter</i> is an rvalue <b>convert</b>() returns the value of the output iterator after iterating over the converted character sequence. <i>err_flag</i> gets set to true if unicode text could not be converted to the requested character set, or false for a successful conversion.</p>
<p>An overloaded <b>convert</b>() puts the text string into a std::string, instead of using an output iterator. Finally, a single std::u32string specifies the character string, instead of a beginning and an ending iterator.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::convert::convert</b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
