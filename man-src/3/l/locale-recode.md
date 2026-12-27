---
title: "Locale::Recode(3)"
name: "locale-recode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-recode/"
description: "Locale::Recode – Object-Oriented Portable Charset Conversion"
---

<p>Locale::Recode – Object-Oriented Portable Charset Conversion</p> <h2>SYNOPSIS</h2>
<pre><code>  use Locale::Recode;
  $cd = Locale::Recode-&gt;new (from =&gt; 'UTF-8',
                             to   =&gt; 'ISO-8859-1');
  die $cd-&gt;getError if $cd-&gt;getError;
  $cd-&gt;recode ($text) or die $cd-&gt;getError;
  $mime_name = Locale::Recode-&gt;resolveAlias ('latin-1');
  $supported = Locale::Recode-&gt;getSupported;
  $complete = Locale::Recode-&gt;getCharsets;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides routines that convert textual data from one codeset to another in a portable way. The module has been started before <b>Encode</b>(3) was written. It's main purpose today is to provide charset conversion even when <b>Encode</b>(3) is not available on the system. It should also work for older Perl versions without Unicode support.</p>
<p>Internally <b>Locale::Recode</b>(3) will use <b>Encode</b>(3) whenever possible, to allow for a faster conversion and for a wider range of supported charsets, and will only fall back to the Perl implementation when <b>Encode</b>(3) is not available or does not support a particular charset that <b>Locale::Recode</b>(3) does.</p>
<p><b>Locale::Recode</b>(3) is part of libintl-perl, and it's main purpose is actually to implement a portable charset conversion framework for the message translation facilities described in <b>Locale::TextDomain</b>(3).</p> <h2>CONSTRUCTOR</h2>
<p>The constructor new() requires two named arguments:</p>
<dl> 
<dt><b>from</b></dt> 
<dd>The encoding of the original data. Case doesn't matter, aliases are resolved.</dd> 
<dt><b>to</b></dt> 
<dd>The target encoding. Again, case doesn't matter, and aliases are resolved.</dd>
</dl>
<p>The constructor will never fail. In case of an error, the object's internal state is set to bad and it will refuse to do any conversions. You can inquire the reason for the failure with the method <b>getError()</b>.</p> <h2>OBJECT METHODS</h2>
<p>The following object methods are available.</p>
<dl> 
<dt><b>recode (STRING)</b></dt> 
<dd>Converts <b>STRING</b> from the source encoding into the destination encoding. In case of success, a truth value is returned, false otherwise. You can inquire the reason for the failure with the method <b>getError()</b>.</dd> 
<dt><b>getError</b></dt> 
<dd>Returns either false if the object is not in an error state or an error message.</dd>
</dl> <h2>CLASS METHODS</h2>
<p>The object provides some additional class methods:</p>
<dl> 
<dt><b>getSupported</b></dt> 
<dd>Returns a reference to a list of all supported charsets. This may implicitly load additional <b>Encode</b>(3) conversions like <b>Encode::HanExtra</b>(3) which may produce considerable load on your system. <p>The method is therefore not intended for regular use but rather for getting resp. displaying <i>once</i> a list of available encodings.</p> <p>The members of the list are all converted to uppercase!</p> </dd> 
<dt><b>getCharsets</b></dt> 
<dd>Like <b>getSupported()</b> but also returns all available aliases.</dd>
</dl> <h2>SUPPORTED CHARSETS</h2>
<p>The range of supported charsets is system-dependent. The following somewhat special charsets are always available:</p>
<dl> 
<dt><b>UTF-8</b></dt> 
<dd>UTF-8 is available independently of your Perl version. For Perl 5.6 or better or in the presence of <b>Encode</b>(3), conversions are not done in Perl but with the interfaces provided by these facilities which are written in C, hence much faster. <p>Encoding data <i>into</i> UTF-8 is fast, even if it is done in Perl. Decoding it in Perl may become quite slow. If you frequently have to decode UTF-8 with <b>Locale::Recode</b> you will probably want to make sure that you do that with Perl 5.6 or beter, or install <b>Encode</b>(3) to speed up things.</p> </dd> 
<dt><b>INTERNAL</b></dt> 
<dd>UTF-8 is fast to write but hard to read for applications. It is therefore not the worst for internal string representation but not far from that. <b>Locale::Recode</b>(3) stores strings internally as a reference to an array of integer values like most programming languages (Perl is an exception) do, trading memory for performance. <p>The integer values are the UCS-4 codes of the characters in host byte order.</p> <p>The encoding <b>INTERNAL</b> is directly available via <b>Locale::Recode</b>(3) but of course you should not really use it for data exchange, unless you know what you are doing.</p> </dd>
</dl>
<p><b>Locale::Recode</b>(3) has native support for a plethora of other encodings, most of them 8 bit encodings that are fast to decode, including most encodings used on popular micros like the ISO-8859-* series of encodings, most Windows-* encodings (also known as CP*), Macintosh, Atari, etc.</p> <h2>NAMES AND ALIASES</h2>
<p>Each charset resp. encoding is available internally under a unique name. Whenever the information was available, the preferred MIME name (see &lt;http://www.iana.org/assignments/character-sets/&gt;) was chosen as the internal name.</p>
<p>Alias handling is quite strict. The module does not make wild guesses at what you mean (&quot;What's the meaning of the acronym JIS&quot; is a valid alias for &quot;7bit-jis&quot; in <b>Encode</b>(3) ....) but aims at providing common aliases only. The same applies to so-called aliases that are really mistakes, like &quot;utf8&quot; for UTF-8.</p>
<p>The module knows all aliases that are listed with the IANA character set registry (&lt;http://www.iana.org/assignments/character-sets/&gt;), plus those known to libiconv version 1.8, and a bunch of additional ones.</p> <h2>CONVERSION TABLES</h2>
<p>The conversion tables have either been taken from official sources like the IANA or the Unicode Consortium, from Bruno Haible's libiconv, or from the sources of the GNU libc and the regression tests for libintl-perl will check for conformance here. For some encodings this data differs from <b>Encode</b>(3)'s data which would cause these tests to fail. In these cases, the module will not invoke the <b>Encode</b>(3) methods, but will fall back to the internal implementation for the sake of consistency.</p>
<p>The few encodings that are affected are so simple that you will not experience any real performance penalty unless you convert large chunks of data. But the package is not really intended for such use anyway, and since <b>Encode</b>(3) is relatively new, I rather think that the differences are bugs in Encode which will be fixed soon.</p> <h2>BUGS</h2>
<p>The module should provide fall back conversions for other Unicode encoding schemes like UCS-2, UCS-4 (big- and little-endian).</p>
<p>The pure Perl UTF-8 decoder will not always handle corrupt UTF-8 correctly, especially at the end and at the beginning of the string. This is not likely to be fixed, since the module's intention is not to be a consistency checker for UTF-8 data.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Encode</b>(3), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3), <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/1-recode/">recode</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
