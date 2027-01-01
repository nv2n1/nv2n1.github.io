---
title: "unicode::wordbreak_callback_base(3)"
name: "unicode-wordbreak_callback_base"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-wordbreak_callback_base/"
description: "unicode::wordbreak_callback_base, unicode::wordbreak – unicode word-breaking rules"
---

<p>unicode::wordbreak_callback_base, unicode::wordbreak – unicode word-breaking rules</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
class wordbreak : public unicode::wordbreak_callback_base {
public:
    using unicode::wordbreak_callback_base::operator&lt;&lt;;
    using unicode::wordbreak_callback_base::operator();
    int callback(bool flag)
    {
        // ...
    }
};
char32_t c;
std::u32string buf;
wordbreak compute_wordbreak;
compute_wordbreak &lt;&lt; c;
compute_wordbreak(buf);
compute_wordbreak(buf.begin(), buf.end());
compute_wordbreak.finish();
// ...
unicode_wordbreakscan scan;
scan &lt;&lt; c;
size_t nchars=scan.finish();</code></pre><h2>DESCRIPTION</h2>
<p>unicode::wordbreak_callback_base is a C++ binding for the unicode word-breaking rule implementation described in <b>unicode_word_break</b>(3).</p>
<p>Subclass unicode::wordbreak_callback_base and implement callback() that's virtually inherited from unicode::wordbreak_callback_base. The callback() callback function receives the output values from the word-breaking algorithm, namely a bool indicating whether a word break exists before the unicode character in the underlying input sequence.</p>
<p>callback() should return 0. A non-zero return reports an error, that stops the word-breaking algorithm. See <b>unicode_word_break</b>(3) for more information.</p>
<p>The input unicode characters for the word-breaking algorithm are provided by the &lt;&lt; operator, one unicode character at a time; or by the () operator, passing either a container, or a beginning and an ending iterator value for an input sequence of unicode characters. finish() indicates the end of the unicode character sequence.</p>
<p>unicode::wordbreakscan is a C++ binding for the <b>unicode_wbscan_init</b>(), <b>unicode_wbscan_next</b>() and <b>unicode_wbscan_end</b> methods described in <b>unicode_word_break</b>(3). Its &lt;&lt; iterates over the unicode characters, and finish() indicates the number of characters before the first unicode word break. The &lt;&lt; iterator returns a bool indicating when the first word break has already been found, so further calls are not necessary.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b>unicode_word_break</b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
