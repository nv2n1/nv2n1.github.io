---
title: "I18N::Collate(3)"
name: "i18n-collate"
section: "3"
letter: "i"
url: "/docs/linux/man/3-i18n-collate/"
description: "I18N::Collate – compare 8-bit scalar data according to the current locale"
---

<p>I18N::Collate – compare 8-bit scalar data according to the current locale</p> <h2>SYNOPSIS</h2>
<pre><code>    use I18N::Collate;
    setlocale(LC_COLLATE, 'locale-of-your-choice');
    $s1 = I18N::Collate-&gt;new("scalar_data_1");
    $s2 = I18N::Collate-&gt;new("scalar_data_2");</code></pre><h2>DESCRIPTION</h2>
<pre>  ***
  WARNING: starting from the Perl version 5.003_06
  the I18N::Collate interface for comparing 8-bit scalar data
  according to the current locale
        HAS BEEN DEPRECATED
  That is, please do not use it anymore for any new applications
  and please migrate the old applications away from it because its
  functionality was integrated into the Perl core language in the
  release 5.003_06.
  See the perllocale manual page for further information.
  ***
</pre>
<p>This module provides you with objects that will collate according to your national character set, provided that the POSIX <b>setlocale()</b> function is supported on your system.</p>
<p>You can compare $s1 and $s2 above with</p>

<pre>    $s1 le $s2
</pre>
<p>to extract the data itself, you'll need a dereference: $$s1</p>
<p>This module uses <b>POSIX::setlocale()</b>. The basic collation conversion is done by <b>strxfrm()</b> which terminates at NUL characters being a decent C routine. <b>collate_xfrm()</b> handles embedded NUL characters gracefully.</p>
<p>The available locales depend on your operating system; try whether &quot;locale -a&quot; shows them or man pages for &quot;locale&quot; or &quot;nlsinfo&quot; or the direct approach &quot;ls /usr/lib/nls/loc&quot; or &quot;ls /usr/lib/nls&quot; or &quot;ls /usr/lib/locale&quot;. Not all the locales that your vendor supports are necessarily installed: please consult your operating system's documentation and possibly your local system administration. The locale names are probably something like &quot;xx_XX.(ISO)?8859-N&quot; or &quot;xx_XX.(ISO)?8859N&quot;, for example &quot;fr_CH.ISO8859-1&quot; is the Swiss (CH) variant of French (fr), ISO Latin (8859) 1 (-1) which is the Western European character set.</p>
