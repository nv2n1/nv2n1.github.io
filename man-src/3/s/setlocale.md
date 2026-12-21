---
title: "setlocale(3)"
name: "setlocale"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setlocale/"
description: "setlocale – set the current locale"
---

<p>setlocale – set the current locale</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;locale.h&gt;
char *setlocale(int category, const char *_Nullable locale);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>setlocale</b>() function is used to set or query the program's current locale.</p>
<p>If <i>locale</i> is not NULL, the program's current locale is modified according to the arguments. The argument <i>category</i> determines which parts of the program's current locale should be modified.</p>
<table> <tr> <td><b>Category</b></td> <td><b>Governs</b></td> </tr> <tr> <td><b>LC_ALL</b></td> <td>All of the locale</td> </tr> <tr> <td><b>LC_ADDRESS</b></td> <td>Formatting of addresses and geography-related items (*)</td> </tr> <tr> <td><b>LC_COLLATE</b></td> <td>String collation</td> </tr> <tr> <td><b>LC_CTYPE</b></td> <td>Character classification</td> </tr> <tr> <td><b>LC_IDENTIFICATION</b></td> <td>Metadata describing the locale (*)</td> </tr> <tr> <td><b>LC_MEASUREMENT</b></td> <td>Settings related to measurements (metric versus US customary) (*)</td> </tr> <tr> <td><b>LC_MESSAGES</b></td> <td>Localizable natural-language messages</td> </tr> <tr> <td><b>LC_MONETARY</b></td> <td>Formatting of monetary values</td> </tr> <tr> <td><b>LC_NAME</b></td> <td>Formatting of salutations for persons (*)</td> </tr> <tr> <td><b>LC_NUMERIC</b></td> <td>Formatting of nonmonetary numeric values</td> </tr> <tr> <td><b>LC_PAPER</b></td> <td>Settings related to the standard paper size (*)</td> </tr> <tr> <td><b>LC_TELEPHONE</b></td> <td>Formats to be used with telephone services (*)</td> </tr> <tr> <td><b>LC_TIME</b></td> <td>Formatting of date and time values</td> </tr>
</table>
<p>The categories marked with an asterisk in the above table are GNU extensions. For further information on these locale categories, see <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7).</p>
<p>The argument <i>locale</i> is a pointer to a character string containing the required setting of <i>category</i>. Such a string is either a well-known constant like &quot;C&quot; or &quot;da_DK&quot; (see below), or an opaque string that was returned by another call of <b>setlocale</b>().</p>
<p>If <i>locale</i> is an empty string, <b>&quot;&quot;</b>, each part of the locale that should be modified is set according to the environment variables. The details are implementation-dependent. For glibc, first (regardless of <i>category</i>), the environment variable <b>LC_ALL</b> is inspected, next the environment variable with the same name as the category (see the table above), and finally the environment variable <b>LANG</b>. The first existing environment variable is used. If its value is not a valid locale specification, the locale is unchanged, and <b>setlocale</b>() returns NULL.</p>
<p>The locale <b>&quot;C&quot;</b> or <b>&quot;POSIX&quot;</b> is a portable locale; it exists on all conforming systems.</p>
<p>A locale name is typically of the form <i>language</i>[_<i>territory</i>][.<i>codeset</i>][@<i>modifier</i>], where <i>language</i> is an ISO 639 language code, <i>territory</i> is an ISO 3166 country code, and <i>codeset</i> is a character set or encoding identifier like <b>ISO-8859-1</b> or <b>UTF-8</b>. For a list of all supported locales, try &quot;locale -a&quot; (see <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1)).</p>
<p>If <i>locale</i> is NULL, the current locale is only queried, not modified.</p>
<p>On startup of the main program, the portable <b>&quot;C&quot;</b> locale is selected as default. A program may be made portable to all locales by calling:</p>

<pre>setlocale(LC_ALL, &quot;&quot;);
</pre><p>after program initialization, and then:</p>
<dl> 
<dt>•</dt> 
<dd>using the values returned from a <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3) call for locale-dependent information;</dd> 
<dt>•</dt> 
<dd>using the multibyte and wide character functions for text processing if <b>MB_CUR_MAX &gt; 1</b>;</dd> 
<dt>•</dt> 
<dd>using <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3) and <b><a href="/docs/linux/man/3-strxfrm/">strxfrm</a></b>(3) to compare strings; and</dd> 
<dt>•</dt> 
<dd>using <b>wcscoll</b>(3) and <b>wcsxfrm</b>(3) to compare wide-character strings.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>A successful call to <b>setlocale</b>() returns an opaque string that corresponds to the locale set. This string may be allocated in static storage. The string returned is such that a subsequent call with that string and its associated category will restore that part of the process's locale. The return value is NULL if the request cannot be honored.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setlocale ()</td> <td>Thread safety</td> <td>MT-Unsafe const:locale env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h3>Categories</h3>
<dl> 
<dt><b>LC_ALL</b></dt> 
 
<dt><b>LC_COLLATE</b></dt> 
 
<dt><b>LC_CTYPE</b></dt> 
 
<dt><b>LC_MONETARY</b></dt> 
 
<dt><b>LC_NUMERIC</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
<dd>C11, POSIX.1-2008.</dd> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>POSIX.1-2008.</dd> 
<dt>Others:</dt> 
<dd>GNU.</dd>
</dl> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89.</p> <h3>Categories</h3>
<dl> 
<dt><b>LC_ALL</b></dt> 
 
<dt><b>LC_COLLATE</b></dt> 
 
<dt><b>LC_CTYPE</b></dt> 
 
<dt><b>LC_MONETARY</b></dt> 
 
<dt><b>LC_NUMERIC</b></dt> 
 
<dt><b>LC_TIME</b></dt> 
<dd>C89, POSIX.1-2001.</dd> 
<dt><b>LC_MESSAGES</b></dt> 
<dd>POSIX.1-2001.</dd> 
<dt>Others:</dt> 
<dd>GNU.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b><a href="/docs/linux/man/3-isalpha/">isalpha</a></b>(3), <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3), <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), <b><a href="/docs/linux/man/3-rpmatch/">rpmatch</a></b>(3), <b><a href="/docs/linux/man/3-strcoll/">strcoll</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
