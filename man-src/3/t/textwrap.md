---
title: "textwrap(3)"
name: "textwrap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-textwrap/"
description: "textwrap – line-folding (text-wrapping) library with i18n support"
---

<p>textwrap – line-folding (text-wrapping) library with i18n support</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;textwrap.h&gt;
void textwrap_init(textwrap_t *prop);
void textwrap_columns(textwrap_t *prop, int columns);
void textwrap_tab(textwrap_t *prop, int tab);
void textwrap_head(textwrap_t *prop, const char *head1, const char *head2);
char *textwrap(const textwrap_t *prop, const char *text);</code></pre><h2>DESCRIPTION</h2>
<p><b>textwrap</b> is a library to wrap given text to fit the terminal with a certain width. This is like <b>Text::Wrap</b>(3pm).</p>
<p>Unlike other libraries or functions, this supports internationalization.</p>
<p>At first, this automatically detects the <b>current LC_CTYPE locale</b> and follows it. To enable this, your application must call <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) in advance.</p>
<p>Next, this supports <b>multibyte encodings</b> such as UTF-8 and EUC-JP. In multibyte encodings, one character consists from one or more bytes.</p>
<p>Third, this supports <b>fullwidth characters</b> such as CJK Ideogram, Katakana, Hiragana, and Hangul. These characters occupy two columns per one character on the terminal.</p>
<p>Forth, this supports <b>combining characters</b> such as Thai and accents for Latin scripts. These characters occupy zero columns per one character on the terminal.</p>
<p>Fifth, this supports languages which do not use whitespaces between words. In these languages, lines can be folded at any places with small amount of exception (such as before commas).</p> <h2>USAGE</h2>
<p>At first, you will have to prepare a set of parameters as <i>textwrap_t</i>. Prepare a variable of <i>textwrap_t</i> and then call <b>textwrap_init()</b> with the pointer to the variable.</p>
<p>Members of <i>textwrap_t</i> may change in future. Thus, please use API functions to modify values of these members.</p>
<dl> 
<dt><b>textwrap_columns()</b></dt> 
<dd>Specifies the number of columns or width of your terminal. The result string will not have longer line than this value. The default value is 76.</dd> 
<dt><b>textwrap_tab()</b></dt> 
<dd>Specifies the number of columns for TAB code. The default is 8.</dd> 
<dt><b>textwrap_head()</b></dt> 
<dd>Specifies strings which will be added at the top of the top line and following lines. The defaults are NULL for <b>head1</b> and NULL for <b>head2</b>.</dd>
</dl>
<p>The real text-wrapping is performed by <b>textwrap()</b>. The text to be folded is given as <i>text</i>. The text must be encoded in the current LC_CTYPE locale, i.e., ISO-8859-1 in ISO-8859-1 locales, KOI8-R in KOI8-R locales, EUC-JP in EUC-JP locales, UTF-8 in UTF-8 locales, and so on. Though you might not be very familiar with the term LC_CTYPE locale, this behavior is under what most of users use UNIX-like systems. Thus, you do not have to convert the encoding of the string.</p>
<p>The <i>text</i> can contain tab code (0x09). The tab is converted into proper number of space code (0x20) by <b>textwrap</b>.</p> <h2>RETURN VALUE</h2>
<p><b>textwrap()</b> returns the line-folded text. You can <a href="/docs/linux/man/3-free/">free</a>(3) the given value.</p>
<p>In case of any error while processing the string, the text &lt;ERR&gt; will be appended to the output and processing will be aborted.</p> <h2>EXAMPLE</h2>
<pre>#include &lt;stdio.h&gt;
#include &lt;textwrap.h&gt;
main()
{
    textwrap_t property;
    char *text = &quot;This is a sample.\n&quot;;
    char *outtext;
    textwrap_init(&amp;property);
    textwrap_columns(&amp;property, 70);
    outtext = textwrap(&amp;property, text);
    printf(&quot;%s\n&quot;,outtext);
    free(outtext);
}</pre> <h2>SEE ALSO</h2>
<p>Manual pages of <b>dotextwrap</b>(1), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), and <b><a href="/docs/linux/man/7-utf-8/">UTF-8</a></b>(7).</p> <h2>AUTHOR</h2>
<p>Tomohiro KUBOTA &lt;kubota@debian.org&gt;.</p>
