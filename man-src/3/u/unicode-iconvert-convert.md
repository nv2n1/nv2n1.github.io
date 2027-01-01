---
title: "unicode::iconvert::convert(3)"
name: "unicode-iconvert-convert"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-iconvert-convert/"
description: "unicode::iconvert::convert, unicode::ucs_4, unicode::ucs_2, unicode::utf_8, unicode::iso_8859_1 – unicode character set conversion"
---

<p>unicode::iconvert::convert, unicode::ucs_4, unicode::ucs_2, unicode::utf_8, unicode::iso_8859_1 – unicode character set conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
extern const char unicode::ucs_4[];
extern const char unicode::ucs_2[];
extern const char unicode::utf_8[];
extern const char unicode::iso_8859_1[];
std::string unicode::iconvert::convert(const std::string_view &amp;text, const std::string &amp;srccharset, const std::string &amp;dstcharset);
std::string unicode::iconvert::convert(const std::string_view &amp;text, const std::string &amp;srccharset, const std::string &amp;dstcharset, bool &amp;errflag);
std::string unicode::iconvert::convert(const std::u32string_view &amp;text, const std::string &amp;dstcharset);
std::string unicode::iconvert::convert(const std::u32string_view &amp;text, const std::string &amp;dstcharset, bool &amp;errflag);
bool unicode::iconvert::convert(const std::string_view &amp;text, const std::string &amp;charset, std::u32string &amp;text);</code></pre><h2>DESCRIPTION</h2>
<p>The overloaded <b>unicode::convert::convert</b>() functions convert:</p>

<p>•A text string between two supported character sets, returning the new string.</p>

<p>•A Unicode string to a character string in a supported character set.</p>

<p>•Initialize a Unicode string, passed by reference, by converting a text string in a given character set to unicode.</p>
<p>These functions use <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), and can use any character set that's supported by <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3). Use <i>unicode::ucs_2</i> and <i>unicode::ucs_4</i> to specify the 16 and the 32 bit unicode octet in native byte order. Use <i>unicode::utf_8</i> and <i>unicode::iso_8859_1</i> to specify these two standard character sets. The overloaded versions that pass a reference to a bool set the flag to true if some characters could not be converted. The overloaded version that initializes a unicode vector returns the bool flag, instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode::convert::convert_tocase</b>(3), <b><a href="/docs/linux/man/3-unicode_convert/">unicode_convert</a></b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
