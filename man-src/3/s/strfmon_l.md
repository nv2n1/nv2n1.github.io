---
title: "strfmon_l(3)"
name: "strfmon_l"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strfmon_l/"
description: "strfmon, strfmon_l – string format monetary value"
---

<p>strfmon, strfmon_l – string format monetary value</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;monetary.h&gt;
ssize_t strfmon(size_t size;
                char s[restrict size], size_t size,
                const char *restrict format, ...);
ssize_t strfmon_l(size_t size;
                char s[restrict size], size_t size, locale_t l,
                const char *restrict format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strfmon</b>() function formats the specified monetary amount according to the current locale and format specification <i>format</i> and places the result in the character array <i>s</i> of <i>size</i> bytes.</p>
<p>The <b>strfmon_l</b>() function performs the same task, but uses the locale specified by <i>l</i>. The behavior of <b>strfmon_l</b>() is undefined if <i>l</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> (see <b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3)) or is not a valid locale object handle.</p>
<p>Ordinary characters in <i>format</i> are copied to <i>s</i> without conversion. Conversion specifiers are introduced by a '%' character. Immediately following it there can be zero or more of the following flags:</p>
<dl> 
<dt><b>=</b><i>f</i></dt> 
<dd>The single-byte character <i>f</i> is used as the numeric fill character (to be used with a left precision, see below). When not specified, the space character is used.</dd> 
<dt><b>^</b></dt> 
<dd>Do not use any grouping characters that might be defined for the current locale. By default, grouping is enabled.</dd> 
<dt><b>(</b> or <b>+</b></dt> 
<dd>The ( flag indicates that negative amounts should be enclosed between parentheses. The + flag indicates that signs should be handled in the default way, that is, amounts are preceded by the locale's sign indication, for example, nothing for positive, &quot;-&quot; for negative.</dd> 
<dt><b>!</b></dt> 
<dd>Omit the currency symbol.</dd> 
<dt><b>-</b></dt> 
<dd>Left justify all fields. The default is right justification.</dd>
</dl>
<p>Next, there may be a field width: a decimal digit string specifying a minimum field width in bytes. The default is 0. A result smaller than this width is padded with spaces (on the left, unless the left-justify flag was given).</p>
<p>Next, there may be a left precision of the form &quot;#&quot; followed by a decimal digit string. If the number of digits left of the radix character is smaller than this, the representation is padded on the left with the numeric fill character. Grouping characters are not counted in this field width.</p>
<p>Next, there may be a right precision of the form &quot;.&quot; followed by a decimal digit string. The amount being formatted is rounded to the specified number of digits prior to formatting. The default is specified in the <i>frac_digits</i> and <i>int_frac_digits</i> items of the current locale. If the right precision is 0, no radix character is printed. (The radix character here is determined by <b>LC_MONETARY</b>, and may differ from that specified by <b>LC_NUMERIC</b>.)</p>
<p>Finally, the conversion specification must be ended with a conversion character. The three conversion characters are</p>
<dl> 
<dt><b>%</b></dt> 
<dd>(In this case, the entire specification must be exactly &quot;%%&quot;.) Put a '%' character in the result string.</dd> 
<dt><b>i</b></dt> 
<dd>One argument of type <i>double</i> is converted using the locale's international currency format.</dd> 
<dt><b>n</b></dt> 
<dd>One argument of type <i>double</i> is converted using the locale's national currency format.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>strfmon</b>() function returns the number of characters placed in the array <i>s</i>, not including the terminating null byte, provided the string, including the terminating null byte, fits. Otherwise, it sets <i>errno</i> to <b>E2BIG</b>, returns -1, and the contents of the array is undefined.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strfmon ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>strfmon_l ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>EXAMPLES</h2>
<p>The call</p>

<pre>strfmon(buf, sizeof(buf), &quot;[%^=*#6n] [%=*#6i]&quot;,
        1234.567, 1234.567);
</pre><p>outputs</p>

<pre>[€ **1234,57] [EUR **1 234,57]
</pre><p>in the <i>nl_NL</i> locale. The <i>de_DE</i>, <i>de_CH</i>, <i>en_AU</i>, and <i>en_GB</i> locales yield</p>

<pre>[ **1234,57 €] [ **1.234,57 EUR]
[ Fr. **1234.57] [ CHF **1'234.57]
[ $**1234.57] [ AUD**1,234.57]
[ £**1234.57] [ GBP**1,234.57]
</pre><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-duplocale/">duplocale</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
