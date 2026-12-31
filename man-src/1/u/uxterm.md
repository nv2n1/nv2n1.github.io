---

title: "uxterm(1)"
name: "uxterm"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uxterm/"
description: "uxterm – X terminal emulator for Unicode (UTF-8) environments"
---

<p>uxterm – X terminal emulator for Unicode (UTF-8) environments</p> <h2>SYNOPSIS</h2>
<pre><code>uxterm [ xterm-options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>uxterm</b> is a wrapper around the <b><a href="/docs/linux/man/1-xterm/">xterm</a>(1)</b> program that invokes the latter program with the “UXTerm” X resource class set. All arguments to <b>uxterm</b> are passed to <b>xterm</b> without processing; the <b>-class</b> and <b>-u8</b> options should not be specified because they are used by the wrapper. See the <b>xterm</b> manual page for more information on <i>xterm-options</i>.</p>
<p>The environment's locale settings (see “ENVIRONMENT” below) are used to discern the locale's character set. If no current locale can be determined, the locale “en_US” (the English language as used in the territory of the United States) is assumed. The <b><a href="/docs/linux/man/1-locale/">locale</a>(1)</b> utility is used to determine whether the system supports the selected locale. If it does not, <b>uxterm</b> will exit with an error and report the output of <b>locale</b>.</p>
<p><b>Note: uxterm</b> may produce unexpected results if the current locale is set to one in which the UTF-8 character encoding is not supported, or if fonts using the ISO 10646-1 character set are not available. In the Debian system, the “xfonts-base” package provides the fonts that <b>uxterm</b> uses by default. To change the fonts <b>uxterm</b> uses, edit the <i>/etc/X11/app-defaults/UXTerm</i> file.</p>
<p>A similar wrapper, <b><a href="/docs/linux/man/1-koi8rxterm/">koi8rxterm</a>(1),</b> is available for KOI8-R environments.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LC_ALL, <b>LC_CTYPE</b>, <b>LANG</b></b></dt> 
<dd>The values of these variables are checked, in order, to determine the character set used by the current locale.</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Dickey</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a>(1),</b> <b><a href="/docs/linux/man/7-locale/">locale</a>(7),</b> <b><a href="/docs/linux/man/1-koi8rxterm/">koi8rxterm</a>(1),</b> <b><a href="/docs/linux/man/1-xterm/">xterm</a>(1)</b></p>
