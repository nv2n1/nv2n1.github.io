---
title: "unicode::totitle(3)"
name: "unicode-totitle"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-totitle/"
description: "unicode::tolower, unicode::toupper, unicode::totitle – unicode version of tolower(3) and toupper(3) and totitle(3) (if there was such a thing)"
---

<p>unicode::tolower, unicode::toupper, unicode::totitle – unicode version of <b><a href="/docs/linux/man/3-tolower/">tolower</a></b>(3) and <b><a href="/docs/linux/man/3-toupper/">toupper</a></b>(3) and <b>totitle</b>(3) (if there was such a thing)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
std::string unicode::tolower(const std::string &amp;string);
std::string unicode::tolower(const std::string &amp;string, const std::string &amp;charset);
std::u32string unicode::tolower(const std::u32string_view &amp;u);
std::string unicode::toupper(const std::string &amp;string);
std::string unicode::toupper(const std::string &amp;string, const std::string &amp;charset);
std::u32string unicode::toupper(const std::u32string_view &amp;u);
std::string unicode::totitle(const std::string &amp;string);
std::string unicode::totitle(const std::string &amp;string, const std::string &amp;charset);
std::u32string unicode::totitle(const std::u32string_view &amp;u);</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert the <i>string</i> parameter, in <i>charset</i> or <b><a href="/docs/linux/man/3-unicode_default_chset/">unicode_default_chset</a></b>(3), to unicode, replace each character with <b><a href="/docs/linux/man/3-unicode_lc/">unicode_lc</a></b>(3), or <b><a href="/docs/linux/man/3-unicode_uc/">unicode_uc</a></b>(3) or <b><a href="/docs/linux/man/3-unicode_tc/">unicode_tc</a></b>(3), then convert it back to the same character set, returning the resulting string.</p>
<p>Passing a const std::u32string_view &amp; directly also converts it accordingly, returning the converted unicode string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
