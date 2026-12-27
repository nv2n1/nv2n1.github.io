---
title: "Locale::Util(3)"
name: "locale-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-util/"
description: "Locale::Util – Portable l10n and i10n functions"
---

<p>Locale::Util – Portable l10n and i10n functions</p> <h2>SYNOPSIS</h2>
<pre><code>  use Locale::Util;
  my @linguas = parse_http_accept_language $ENV{HTTP_ACCEPT_LANGUAGE};
  my @charsets = parse_http_accept_charset $ENV{HTTP_ACCEPT_CHARSET};
  # Trie to set the locale to Brasilian Portuguese in UTF-8.
  my $set_locale = set_locale LC_ALL, 'pt', 'BR', 'utf-8';
  set_locale_cache $last_cache;
  
  my $cache = get_locale_cache;
  web_set_locale ($ENV{HTTP_ACCEPT_LANGUAGE}, $ENV_ACCEPT_CHARSET);
  web_set_locale (['fr-BE', 'fr', 'it'], ['cp1252', 'utf-8']);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides portable functions dealing with localization (l10n) and internationalization(i10n). It doesn't export anything by default, you have to specify each function you need in the import list, or use the fully qualified name.</p>
<p>The functions here have a focus on web development, although they are general enough to have them in the Locale:: namespace.</p>
<p>This module is considered alpha code. The interface is not stable. Please contact the author if you want to use it in production code.</p>
<p>This module was introduced in libintl-perl 1.17.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt><b>parse_http_accept_language STRING</b></dt> 
<dd>Parses a string as passed in the HTTP header &quot;Accept-Language&quot;. It returns a list of tokens sorted by the quality value, see RFC 2616 for details. <p>Example:</p>  <pre>  parse_http_accept (&quot;fr-fr, fr; q=0.7, de; q=0.3&quot;);
    </pre> <p>This means: Give me French for France with a quality value of 1.0 (the maximum). Otherwise I will take any other French version (quality 0.7), German has a quality of 0.3 for me.</p> <p>The function will return a list of tokens in the order of their quality values, in this case &quot;fr-fr&quot;, &quot;fr&quot; and &quot;de&quot;.</p> <p>The function is more forgiving than RFC 2616. It accepts quality values greater than 1.0 and with more than 3 decimal places. It also accepts languages and country names with more than 8 characters. The language &quot;*&quot; is translated into &quot;C&quot;.</p> </dd> 
<dt><b>parse_http_accept_charset STRING</b></dt> 
<dd>Parses a string as passed in the HTTP header &quot;Accept-Charset&quot;. It returns a list of tokens sorted by the quality value, see RFC 2616 for details. <p>The special character set &quot;*&quot; (means all character sets) will be translated to the undefined value.</p> </dd> 
<dt><b>set_locale CATEGORY, LANGUAGE[, COUNTRY, CHARSET]</b></dt> 
<dd>Tries to set the user locale by means of <b>POSIX::setlocale()</b>. The latter function has the disadvantage, that its second argument (the locale description string) is completely non-standard and system-dependent. This function tries its best at guessing the system's notion of a locale dientifier, with the arguments supplied:</dd>
</dl> <dl> 
<dt><b>CATEGORY</b></dt> 
<dd>An integer argument for a valid locale category. These are the LC_* constants (LC_ALL, LC_CTIME, LC_COLLATE, ...) defined in both <b>Locale::Messages</b>(3pm) and <b>POSIX</b>(3pm).</dd> 
<dt><b>LANGUAGE</b></dt> 
<dd>A 2-letter language identifier as per ISO 639. Case doesn't matter, but an unchanged version (ie. not lower-cased) of the language you provided will always be tried to.</dd> 
<dt><b>COUNTRY</b></dt> 
<dd>A 2-letter language identifier as per ISO 639. Case doesn't matter, but an unchanged version (ie. not lower-cased) of the language you provided will always be tried to. <p>This parameter is optional. If it is not defined, the function will try to guess an appropriate country, otherwise leave it to the operating system.</p> </dd> 
<dt><b>CHARSET</b></dt> 
<dd>A valid charset name. Valid means valid! The charset &quot;utf8&quot; is not valid (it is &quot;utf-8&quot;). Charset names that are accepted by the guessing algorithms in <b>Encode</b>(3pm) are also not necessarily valid. <p>If the parameter is undefined, it is ignored. It is always ignored under Windows.</p> </dd>
</dl> <p>The function tries to approach the desired locale in loops, refining it on every success. It will first try to set the language (for any country), then try to select the correct language, and finally try to select the correct charset.</p>
<p>The return value is false in case of failure, or the return value of the underlying <b>POSIX::setlocale()</b> call in case of success.</p>
<p>In array context, the function returns the country name that was passed in the successful call to <b>POSIX::setlocale()</b>. If this string is equal to the country name you passed as an argument, you can be reasonably sure that the settings for this country are really used. If it is not equal, the function has taken a guess at the country (it has a list of &quot;default&quot; countries for each language). It seems that under Windows, <b>POSIX::setlocale()</b> also succeeds, if you pass a country name that is actually not supported. Therefore, the information is not completely reliable.</p>
<p>Please note that this function is intended for server processes (especially web applications) that need to switch in a portable way to a certain locale. It is <b>not</b> the recommended way to set the program locale for a regular application. In a regular application you should do the following:</p>

<pre>    use POSIX qw (setlocale LC_ALL);
    setlocale LC_ALL, '';
</pre>
<p>The empty string as the second argument means, that the system should switch to the user's default locale.</p> <dl> 
<dt><b>get_locale_cache</b></dt> 
<dd>The function <b>set_locale()</b> is potentially expansive, especially when it fails, because it can try a lot of different combinations, and the system may have to load a lot of locale definitions from its internal database. <p>In order to speed up things, results are internally cached in a hash, keys are the languages, subkeys countries, subsubkeys the charsets. You can get a reference to this hash with <b>get_locale_cache()</b>.</p> <p>The function cannot fail.</p> </dd> 
<dt><b>set_locale_cache HASH</b></dt> 
<dd>Sets the internal cache. You can either pass a hash or a hash reference. The function will use this as its cache, discarding its old cache. This allows you to keep the hash persistent. <p>The function cannot fail.</p> </dd> 
<dt><b>web_set_locale (ACCEPT_LANGUAGE, ACCEPT_CHARSET, CATEGORY, AVAILABLE)</b></dt> 
<dd>Try to change the locale to the settings described by ACCEPT_LANGUAGE and ACCEPT_CHARSET. For each argument you can either pass a string as in the corresponding http header, or a reference to an array of language resp. charset identifiers. <p>Currently only the first charset passed is used as an argument. You are strongly encouraged to pass a hard-coded value here, so that you have control about your output.</p> <p>The argument <b>CATEGORY</b> specifies the category (one of the LC_* constants as defined in <b>Locale::Messages</b>(3pm) or in <b>POSIX</b>(3pm)). The category defaults to LC_ALL.</p> <p>You can pass an optional reference to a list of locales in XPG4 format that are available in your application. This is useful if you know which languages are supported by your application. In fact, only the language part of the values in the list are considered (for example for &quot;en_US&quot;, only &quot;en&quot; is used). The country or other parts are ignored.</p> <p>The function returns the return value of the underlying <b>set_locale()</b> call, or false on failure.</p> <p>The function returns false on failure. On success it returns the return value of the underlying <b>set_locale()</b> call. This value can be used directly in subsequent calls to <b>POSIX::setlocale()</b>. In array context, it additionally returns the identifiers for the language, the country, and the charset actually used.</p> </dd>
</dl> <h2>BUGS</h2>
<p>The function <b>set_locale()</b> probably fails to guess the correct locale identifier on a lot of systems. If you have found such a case, please submit it as a bug report.</p>
<p>The bug tracking system for this packags is at http://rt.cpan.org/NoAuth/Bugs.html?libintl-perl</p>
<p>Please note that this module is considered alpha code, and the interface is not stable. Please contact the author, if you want to use it in production code.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>POSIX</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
