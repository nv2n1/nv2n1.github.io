---
title: "nl_langinfo_l(3)"
name: "nl_langinfo_l"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nl_langinfo_l/"
description: "nl_langinfo, nl_langinfo_l – query language and locale information"
---

<p>nl_langinfo, nl_langinfo_l – query language and locale information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;langinfo.h&gt;
char *nl_langinfo(nl_item item);
char *nl_langinfo_l(nl_item item, locale_t locale);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>nl_langinfo_l():</p><pre><code>    Since glibc 2.24:
        _POSIX_C_SOURCE &gt;= 200809L
    glibc 2.23 and earlier:
        _POSIX_C_SOURCE &gt;= 200112L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nl_langinfo</b>() and <b>nl_langinfo_l</b>() functions provide access to locale information in a more flexible way than <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3). <b>nl_langinfo</b>() returns a string which is the value corresponding to <i>item</i> in the program's current global locale. <b>nl_langinfo_l</b>() returns a string which is the value corresponding to <i>item</i> for the locale identified by the locale object <i>locale</i>, which was previously created by <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3). Individual and additional elements of the locale categories can be queried. <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) needs to be executed with proper arguments before.</p>
<p>Examples for the locale elements that can be specified in <i>item</i> using the constants defined in <i>&lt;langinfo.h&gt;</i> are:</p>
<dl> 
<dt><b>CODESET</b> (LC_CTYPE)</dt> 
<dd>Return a string with the name of the character encoding used in the selected locale, such as &quot;UTF-8&quot;, &quot;ISO-8859-1&quot;, or &quot;ANSI_X3.4-1968&quot; (better known as US-ASCII). This is the same string that you get with &quot;locale charmap&quot;. For a list of character encoding names, try &quot;locale -m&quot; (see <b><a href="/docs/linux/man/1-locale/">locale</a></b>(1)).</dd> 
<dt><b>D_T_FMT</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) to represent time and date in a locale-specific way (<b>%c</b> conversion specification).</dd> 
<dt><b>D_FMT</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) to represent a date in a locale-specific way (<b>%x</b> conversion specification).</dd> 
<dt><b>T_FMT</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) to represent a time in a locale-specific way (<b>%X</b> conversion specification).</dd> 
<dt><b>AM_STR</b> (LC_TIME)</dt> 
<dd>Return a string that represents affix for ante meridiem (before noon, &quot;AM&quot;) time. (Used in <b>%p</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.)</dd> 
<dt><b>PM_STR</b> (LC_TIME)</dt> 
<dd>Return a string that represents affix for post meridiem (before midnight, &quot;PM&quot;) time. (Used in <b>%p</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.)</dd> 
<dt><b>T_FMT_AMPM</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) to represent a time in a.m. or p.m. notation in a locale-specific way (<b>%r</b> conversion specification).</dd> 
<dt><b>ERA</b> (LC_TIME)</dt> 
<dd>Return era description, which contains information about how years are counted and displayed for each era in a locale. Each era description segment shall have the format:</dd>
<dd><i>direction</i>:<i>offset</i>:<i>start_date</i>:<i>end_date</i>:<i>era_name</i>:<i>era_format</i></dd><dd>according to the definitions below:</dd></dl> <dl> 
<dt><i>direction</i></dt> 
<dd>Either a &quot;<b>+</b>&quot; or a &quot;<b>-</b>&quot; character. The &quot;<b>+</b>&quot; means that years increase from the <i>start_date</i> towards the <i>end_date</i>, &quot;<b>-</b>&quot; means the opposite.</dd> 
<dt><i>offset</i></dt> 
<dd>The epoch year of the <i>start_date</i>.</dd> 
<dt><i>start_date</i></dt> 
<dd>A date in the form <i>yyyy</i>/<i>mm</i>/<i>dd</i>, where <i>yyyy</i>, <i>mm</i>, and <i>dd</i> are the year, month, and day numbers respectively of the start of the era.</dd> 
<dt><i>end_date</i></dt> 
<dd>The ending date of the era, in the same format as the <i>start_date</i>, or one of the two special values &quot;<b>-*</b>&quot; (minus infinity) or &quot;<b>+*</b>&quot; (plus infinity).</dd> 
<dt><i>era_name</i></dt> 
<dd>The name of the era, corresponding to the <b>%EC</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.</dd> 
<dt><i>era_format</i></dt> 
<dd>The format of the year in the era, corresponding to the <b>%EY</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.</dd>
<dd>Era description segments are separated by semicolons. Most locales do not define this value. Examples of locales that do define this value are the Japanese and Thai locales.</dd></dl>
<dl> 
<dt><b>ERA_D_T_FMT</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for alternative representation of time and date in a locale-specific way (<b>%Ec</b> conversion specification).</dd> 
<dt><b>ERA_D_FMT</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for alternative representation of a date in a locale-specific way (<b>%Ex</b> conversion specification).</dd> 
<dt><b>ERA_T_FMT</b> (LC_TIME)</dt> 
<dd>Return a string that can be used as a format string for <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for alternative representation of a time in a locale-specific way (<b>%EX</b> conversion specification).</dd> 
<dt><b>DAY_</b>{1–7} (LC_TIME)</dt> 
<dd>Return name of the <i>n</i>-th day of the week. [Warning: this follows the US convention DAY_1 = Sunday, not the international convention (ISO 8601) that Monday is the first day of the week.] (Used in <b>%A</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.)</dd> 
<dt><b>ABDAY_</b>{1–7} (LC_TIME)</dt> 
<dd>Return abbreviated name of the <i>n</i>-th day of the week. (Used in <b>%a</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.)</dd> 
<dt><b>MON_</b>{1–12} (LC_TIME)</dt> 
<dd>Return name of the <i>n</i>-th month. (Used in <b>%B</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.)</dd> 
<dt><b>ABMON_</b>{1–12} (LC_TIME)</dt> 
<dd>Return abbreviated name of the <i>n</i>-th month. (Used in <b>%b</b> <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) conversion specification.)</dd> 
<dt><b>RADIXCHAR</b> (LC_NUMERIC)</dt> 
<dd>Return radix character (decimal dot, decimal comma, etc.).</dd> 
<dt><b>THOUSEP</b> (LC_NUMERIC)</dt> 
<dd>Return separator character for thousands (groups of three digits).</dd> 
<dt><b>YESEXPR</b> (LC_MESSAGES)</dt> 
<dd>Return a regular expression that can be used with the <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3) function to recognize a positive response to a yes/no question.</dd> 
<dt><b>NOEXPR</b> (LC_MESSAGES)</dt> 
<dd>Return a regular expression that can be used with the <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3) function to recognize a negative response to a yes/no question.</dd> 
<dt><b>CRNCYSTR</b> (LC_MONETARY)</dt> 
<dd>Return the currency symbol, preceded by &quot;-&quot; if the symbol should appear before the value, &quot;+&quot; if the symbol should appear after the value, or &quot;.&quot; if the symbol should replace the radix character.</dd>
</dl>
<p>The above list covers just some examples of items that can be requested. For a more detailed list, consult <i>The GNU C Library Reference Manual</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a pointer to a string which is the value corresponding to <i>item</i> in the specified locale.</p>
<p>If no locale has been selected by <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) for the appropriate category, <b>nl_langinfo</b>() return a pointer to the corresponding string in the &quot;C&quot; locale. The same is true of <b>nl_langinfo_l</b>() if <i>locale</i> specifies a locale where <i>langinfo</i> data is not defined.</p>
<p>If <i>item</i> is not valid, a pointer to an empty string is returned.</p>
<p>The pointer returned by these functions may point to static data that may be overwritten, or the pointer itself may be invalidated, by a subsequent call to <b>nl_langinfo</b>(), <b>nl_langinfo_l</b>(), or <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3). The same statements apply to <b>nl_langinfo_l</b>() if the locale object referred to by <i>locale</i> is freed or modified by <b><a href="/docs/linux/man/3-freelocale/">freelocale</a></b>(3) or <b><a href="/docs/linux/man/3-newlocale/">newlocale</a></b>(3).</p>
<p>POSIX specifies that the application may not modify the string returned by these functions.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>nl_langinfo ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SUSv2.</p> <h2>NOTES</h2>
<p>The behavior of <b>nl_langinfo_l</b>() is undefined if <i>locale</i> is the special locale object <b>LC_GLOBAL_LOCALE</b> or is not a valid locale object handle.</p> <h2>EXAMPLES</h2>
<p>The following program sets the character type and the numeric locale according to the environment and queries the terminal character set and the radix character.</p>

<pre>#include &lt;langinfo.h&gt;
#include &lt;locale.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    setlocale(LC_CTYPE, &quot;&quot;);
    setlocale(LC_NUMERIC, &quot;&quot;);
    printf(&quot;%s\n&quot;, nl_langinfo(CODESET));
    printf(&quot;%s\n&quot;, nl_langinfo(RADIXCHAR));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/3-localeconv/">localeconv</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3), <b><a href="/docs/linux/man/7-charsets/">charsets</a></b>(7), <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7)</p>
<p>The GNU C Library Reference Manual</p>
