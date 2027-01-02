---
title: "dotextwrap(1)"
name: "dotextwrap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dotextwrap/"
description: "dotextwrap – line-folding (text-wrapping) filter program with i18n support"
---

<p>dotextwrap – line-folding (text-wrapping) filter program with i18n support</p> <h2>SYNOPSIS</h2>
<pre><code>dotextwrap [&lt;columns&gt; [&lt;tabs&gt; [&lt;header1&gt; [&lt;header2&gt;]]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>dotextwrap</b> is a small filter to wrap text or fold lines. Text-wrapping means formatting a given text by adding newline characters at proper positions so that the text fits the given width (or number of columns) of the terminal.</p>
<p>Since this is a filter, it reads from standard input and writes to standard output.</p>
<p>Unlike other softwares, this supports internationalization.</p>
<p>At first, this automatically detects the <b>current LC_CTYPE locale</b> and follows it.</p>
<p>Next, this supports <b>multibyte encodings</b> such as UTF-8 and EUC-JP. In multibyte encodings, one character consists from one or more bytes.</p>
<p>Third, this supports <b>fullwidth characters</b> such as CJK Ideogram, Katakana, Hiragana, and Hangul. These characters occupy two columns per one character on the terminal.</p>
<p>Forth, this supports <b>combining characters</b> such as Thai and accents for Latin scripts. These characters occupy zero columns per one character on the terminal.</p>
<p>Fifth, this supports languages which do not use whitespaces between words. In these languages, lines can be folded at any places with small amount of exception (such as before commas).</p> <h2>SEE ALSO</h2>
<p>Manual pages of <b>textwrap</b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), and <b><a href="/docs/linux/man/7-utf-8/">UTF-8</a></b>(7).</p> <h2>AUTHOR</h2>
<p>Tomohiro KUBOTA &lt;kubota@debian.org&gt;.</p>
