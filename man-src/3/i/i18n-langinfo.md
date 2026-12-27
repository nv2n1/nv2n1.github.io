---
title: "I18N::Langinfo(3)"
name: "i18n-langinfo"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i18n-langinfo/"
description: "I18N::Langinfo – query locale information"
---

<p>I18N::Langinfo – query locale information</p> <h2>SYNOPSIS</h2>
<pre><code>  use I18N::Langinfo;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>langinfo()</b> function queries various locale information that can be used to localize output and user interfaces. It uses the current underlying locale, regardless of whether or not it was called from within the scope of &quot;use locale&quot;. The <b>langinfo()</b> function requires one numeric argument that identifies the locale constant to query: if no argument is supplied, $_ is used. The numeric constants appropriate to be used as arguments are exportable from I18N::Langinfo.</p>
<p>The following example will import the <b>langinfo()</b> function itself and three constants to be used as arguments to <b>langinfo()</b>: a constant for the abbreviated first day of the week (the numbering starts from Sunday = 1) and two more constants for the affirmative and negative answers for a yes/no question in the current locale.</p>

<pre>    use I18N::Langinfo qw(langinfo ABDAY_1 YESSTR NOSTR);
    my ($abday_1, $yesstr, $nostr) =
        map { langinfo($_) } (ABDAY_1, YESSTR, NOSTR);
    print &quot;$abday_1? [$yesstr/$nostr] &quot;;
</pre>
<p>In other words, in the &quot;C&quot; (or English) locale the above will probably print something like:</p>

<pre>    Sun? [yes/no]
</pre>
<p>but under a French locale</p>

<pre>    dim? [oui/non]
</pre>
<p>The usually available constants are as follows.</p>
<ul> <li>For abbreviated and full length days of the week and months of the year:  <pre>    ABDAY_1 ABDAY_2 ABDAY_3 ABDAY_4 ABDAY_5 ABDAY_6 ABDAY_7
    ABMON_1 ABMON_2 ABMON_3 ABMON_4 ABMON_5 ABMON_6
    ABMON_7 ABMON_8 ABMON_9 ABMON_10 ABMON_11 ABMON_12
    DAY_1 DAY_2 DAY_3 DAY_4 DAY_5 DAY_6 DAY_7
    MON_1 MON_2 MON_3 MON_4 MON_5 MON_6
    MON_7 MON_8 MON_9 MON_10 MON_11 MON_12
    </pre> </li> <li>For the date-time, date, and time formats used by the <b>strftime()</b> function (see POSIX):  <pre>    D_T_FMT D_FMT T_FMT
    </pre> </li> <li>For the locales for which it makes sense to have ante meridiem and post meridiem time formats:  <pre>    AM_STR PM_STR T_FMT_AMPM
    </pre> </li> <li>For the character code set being used (such as &quot;ISO8859-1&quot;, &quot;cp850&quot;, &quot;koi8-r&quot;, &quot;sjis&quot;, &quot;utf8&quot;, etc.):  <pre>    CODESET
    </pre> </li> <li>For the symbol or string of characters that indicates a number is a monetary value:  <pre>    CRNCYSTR
    </pre> <p>An example is the dollar sign &quot;$&quot;. Some locales not associated with particular locations may have an empty currency string. (The C locale is one.) Otherwise, the return of this is always prefixed by one of these three characters:</p> </li>
</ul> <dl> 
<dt>&quot;-&quot;</dt> 
<dd>indicates that in this locale, the string precedes the numeric value, as in a U.S. locale: &quot;$9.95&quot;.</dd> 
<dt>&quot;+&quot;</dt> 
<dd>indicates that in this locale, the string follows the numeric value, like &quot;9.95USD&quot;.</dd> 
<dt>&quot;.&quot;</dt> 
<dd>indicates that in this locale, the string replaces the radix character, like &quot;9$95&quot;.</dd>
</dl> 
<ul> <li>For the radix character used between the integer and the fractional part of decimal numbers, and the group separator string for large-ish floating point numbers (yes, these are redundant with <b>POSIX::localeconv()</b>):  <pre>    RADIXCHAR THOUSEP
    </pre> </li> <li>For any alternate digits used in this locale besides the standard 0..9:  <pre>    ALT_DIGITS
    </pre> <p>This returns a sequence of alternate numeric reprsesentations for the numbers 0 ... up to 99. The representations are returned in a single string, with a semi-colon &quot;;&quot; used to separated the individual ones.</p> <p>Most locales don't have alternate digits, so the string will be empty.</p> <p>To access this data conveniently, you could do something like</p>  <pre> use I18N::Langinfo qw(langinfo ALT_DIGITS);
 my @alt_digits = split ';', langinfo(ALT_DIGITS);
    </pre> <p>The array @alt_digits will contain 0 elements if the current locale doesn't have alternate digits specified for it. Otherwise, it will have as many elements as the locale defines, with &quot;[0]&quot; containing the alternate digit for zero; &quot;[1]&quot; for one; and so forth, up to potentially &quot;[99]&quot; for the alternate representation of ninety-nine.</p> <p>Be aware that the alternate representation in some locales for the numbers 0..9 will have a leading alternate-zero, so would look like the equivalent of 00..09.</p> <p>Running this program</p>  <pre> use I18N::Langinfo qw(langinfo ALT_DIGITS);
 my @alt_digits = split ';', langinfo(ALT_DIGITS);
 splice @alt_digits, 15;
 print join &quot; &quot;, @alt_digits, &quot;\n&quot;;
    </pre> <p>on a Japanese locale yields</p> <p>&quot;〇 一 二 三 四 五 六 七 八 九 十 十一 十二 十三 十四&quot;</p> <p>on some platforms.</p> </li> <li>For the affirmative and negative responses and expressions:  <pre>    YESSTR YESEXPR NOSTR NOEXPR
    </pre> </li> <li>For the eras based on typically some ruler, such as the Japanese Emperor (naturally only defined in the appropriate locales):  <pre>    ERA ERA_D_FMT ERA_D_T_FMT ERA_T_FMT
    </pre> </li>
</ul>
<p>In addition, Linux boxes have extra items, as follows. (When called from other platform types, these return a stub value, of not much use.)</p>
<dl> 
<dt>&quot;_NL_ADDRESS_POSTAL_FMT&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_NAME&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_POST&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_AB2&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_AB3&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_CAR&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_NUM&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_COUNTRY_ISBN&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_LANG_NAME&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_LANG_AB&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_LANG_TERM&quot;</dt> 
 
<dt>&quot;_NL_ADDRESS_LANG_LIB&quot;</dt> 
<dd>On Linux boxes, these return information about the country for the current locale. Further information is found in <i>langinfo.h</i></dd> 
<dt>&quot;_NL_IDENTIFICATION_TITLE&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_SOURCE&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_ADDRESS&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_CONTACT&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_EMAIL&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_TEL&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_FAX&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_LANGUAGE&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_TERRITORY&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_AUDIENCE&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_APPLICATION&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_ABBREVIATION&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_REVISION&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_DATE&quot;</dt> 
 
<dt>&quot;_NL_IDENTIFICATION_CATEGORY&quot;</dt> 
<dd>On Linux boxes, these return meta information about the current locale, such as how to get in touch with its maintainers. Further information is found in <i>langinfo.h</i></dd> 
<dt>&quot;_NL_MEASUREMENT_MEASUREMENT&quot;</dt> 
<dd>On Linux boxes, it returns 1 if the metric system of measurement prevails in the locale; or 2 if US customary units prevail.</dd> 
<dt>&quot;_NL_NAME_NAME_FMT&quot;</dt> 
 
<dt>&quot;_NL_NAME_NAME_GEN&quot;</dt> 
 
<dt>&quot;_NL_NAME_NAME_MR&quot;</dt> 
 
<dt>&quot;_NL_NAME_NAME_MRS&quot;</dt> 
 
<dt>&quot;_NL_NAME_NAME_MISS&quot;</dt> 
 
<dt>&quot;_NL_NAME_NAME_MS&quot;</dt> 
<dd>On Linux boxes, these return information about how names are formatted and the personal salutations used in the current locale. Further information is found in <b><a href="/docs/linux/man/7-locale/">locale</a></b>(7) and <i>langinfo.h</i></dd> 
<dt>&quot;_NL_PAPER_HEIGHT&quot;</dt> 
 
<dt>&quot;_NL_PAPER_WIDTH&quot;</dt> 
<dd>On Linux boxes, these return the standard size of sheets of paper (in millimeters) in the current locale.</dd> 
<dt>&quot;_NL_TELEPHONE_TEL_INT_FMT&quot;</dt> 
 
<dt>&quot;_NL_TELEPHONE_TEL_DOM_FMT&quot;</dt> 
 
<dt>&quot;_NL_TELEPHONE_INT_SELECT&quot;</dt> 
 
<dt>&quot;_NL_TELEPHONE_INT_PREFIX&quot;</dt> 
<dd>On Linux boxes, these return information about how telephone numbers are formatted (both domestically and international calling) in the current locale. Further information is found in <i>langinfo.h</i></dd>
</dl> <h3>For systems without &quot;nl_langinfo&quot;</h3>
<p>This module originally was just a wrapper for the libc &quot;nl_langinfo&quot; function, and did not work on systems lacking it, such as Windows.</p>
<p>Starting in Perl 5.28, this module works on all platforms. When &quot;nl_langinfo&quot; is not available, it uses various methods to construct what that function, if present, would return. But there are potential glitches. These are the items that could be different:</p>
<dl> 
<dt>&quot;ERA&quot;</dt> 
<dd>Unimplemented, so returns &quot;&quot;.</dd> 
<dt>&quot;CODESET&quot;</dt> 
<dd>This should work properly for Windows platforms. On almost all other modern platforms, it will reliably return &quot;UTF-8&quot; if that is the code set. Otherwise, it depends on the locale's name. If that is of the form &quot;foo.bar&quot;, it will assume &quot;bar&quot; is the code set; and it also knows about the two locales &quot;C&quot; and &quot;POSIX&quot;. If none of those apply it returns &quot;&quot;.</dd> 
<dt>&quot;YESEXPR&quot;</dt> 
 
<dt>&quot;YESSTR&quot;</dt> 
 
<dt>&quot;NOEXPR&quot;</dt> 
 
<dt>&quot;NOSTR&quot;</dt> 
<dd>Only the values for English are returned. &quot;YESSTR&quot; and &quot;NOSTR&quot; have been removed from POSIX 2008, and are retained here for backwards compatibility. Your platform's &quot;nl_langinfo&quot; may not support them.</dd> 
<dt>&quot;ALT_DIGITS&quot;</dt> 
<dd>On systems with a &quot;<b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)&quot; that recognizes the POSIX-defined %O format modifier (not Windows), perl tries hard to return these. The result likely will go as high as what nl_langinfo() would return, but not necessarily; and the numbers from 0..9 will always be stripped of leading zeros. <p>Without %O, an empty string is always returned.</p> </dd> 
<dt>&quot;D_FMT&quot;</dt> 
<dd>Always evaluates to %x, the locale's appropriate date representation.</dd> 
<dt>&quot;T_FMT&quot;</dt> 
<dd>Always evaluates to %X, the locale's appropriate time representation.</dd> 
<dt>&quot;D_T_FMT&quot;</dt> 
<dd>Always evaluates to %c, the locale's appropriate date and time representation.</dd> 
<dt>&quot;CRNCYSTR&quot;</dt> 
<dd>The return may be incorrect for those rare locales where the currency symbol replaces the radix character. If you have examples of it needing to work differently, please file a report at &lt;https://github.com/Perl/perl5/issues&gt;.</dd> 
<dt>&quot;ERA_D_FMT&quot;</dt> 
 
<dt>&quot;ERA_T_FMT&quot;</dt> 
 
<dt>&quot;ERA_D_T_FMT&quot;</dt> 
 
<dt>&quot;T_FMT_AMPM&quot;</dt> 
<dd>These are derived by using strftime(), and not all versions of that function know about them. &quot;&quot; is returned for these on such systems.</dd> 
<dt>All &quot;_NL_<i>foo</i>&quot; items</dt> 
<dd>These return the same values as they do on boxes that don't have the appropriate underlying locale categories.</dd>
</dl>
<p>See your <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3) for more information about the available constants. (Often this means having to look directly at the <i>langinfo.h</i> C header file.)</p> <h3>EXPORT</h3>
<p>By default only the langinfo() function is exported.</p> <h2>BUGS</h2>
<p>Before Perl 5.28, the returned values are unreliable for the &quot;RADIXCHAR&quot; and &quot;THOUSEP&quot; locale constants.</p>
<p>Starting in 5.28, changing locales on threaded builds is supported on systems that offer thread-safe locale functions. These include POSIX 2008 systems and Windows starting with Visual Studio 2005, and this module will work properly in such situations. However, on threaded builds on Windows prior to Visual Studio 2015, retrieving the items &quot;CRNCYSTR&quot; and &quot;THOUSEP&quot; can result in a race with a thread that has converted to use the global locale. It is quite uncommon for a thread to have done this. It would be possible to construct a workaround for this; patches welcome: see &quot;switch_to_global_locale&quot; in perlapi.</p> <h2>SEE ALSO</h2>
<p>perllocale, &quot;localeconv&quot; in POSIX, &quot;setlocale&quot; in POSIX, <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi, &lt;jhi@hut.fi&gt;. Now maintained by Perl 5 porters.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2001 by Jarkko Hietaniemi</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
