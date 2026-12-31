---

title: "koi8rxterm(1)"
name: "koi8rxterm"
section: "1"
letter: "k"
url: "/docs/linux/man/1-koi8rxterm/"
description: "koi8rxterm – X terminal emulator for KOI8-R environments"
---

<p>koi8rxterm – X terminal emulator for KOI8-R environments</p> <h2>SYNOPSIS</h2>
<pre><code>koi8rxterm [ xterm-options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>koi8rxterm</b> is a wrapper around the <b><a href="/docs/linux/man/1-xterm/">xterm</a>(1)</b> program that invokes the latter program with the “KOI8RXTerm” X resource class set. All arguments to <b>koi8rxterm</b> are passed to <b>xterm</b> without processing; the <b>-class</b> and <b>-k8</b> options should not be specified because they are used by the wrapper. See the <b>xterm</b> manual page for more information on <i>xterm-options</i>.</p>
<p>The environment's locale settings (see “ENVIRONMENT” below) are used to discern the locale's character set. If no current locale can be determined, the locale “ru_RU.KOI8-R” (the Russian language as used in the territory of Russia, with the KOI8-R character set) is assumed. The <b><a href="/docs/linux/man/1-locale/">locale</a>(1)</b> utility is used to determine whether the system supports the selected locale. If it does not, <b>koi8rxterm</b> will exit with an error and report the output of <b>locale</b>.</p>
<p><b>Note: koi8rxterm</b> may produce unexpected results if the current locale is set to one in which the KOI8-R character encoding is not supported, or if fonts using that encoding are not available. In the Debian system, the “xfonts-cyrillic” package provides the fonts that <b>koi8rxterm</b> uses by default. To change the fonts <b>koi8rxterm</b> uses, edit the <i>/etc/X11/app-defaults/KOI8RXTerm</i> file.</p>
<p>A similar wrapper, <b><a href="/docs/linux/man/1-uxterm/">uxterm</a>(1),</b> is available for Unicode UTF-8 environments.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LC_ALL, <b>LC_CTYPE</b>, <b>LANG</b></b></dt> 
<dd>The values of these variables are checked, in order, to determine the character set used by the current locale.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>koi8rxterm</b> was written by Branden Robinson and is very heavily based on <b>uxterm</b>, by Thomas Dickey. The assistance of Jurij Smakov was invaluable in sanity-checking its operation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a>(1),</b> <b><a href="/docs/linux/man/7-locale/">locale</a>(7),</b> <b><a href="/docs/linux/man/1-uxterm/">uxterm</a>(1),</b> <b><a href="/docs/linux/man/1-xterm/">xterm</a>(1)</b></p>
