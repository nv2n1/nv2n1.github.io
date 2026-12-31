---

title: "fontmatrix(1)"
name: "fontmatrix"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fontmatrix/"
description: "fontmatrix – a powerful open source font manager"
---

<p>fontmatrix – a powerful open source font manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>fontmatrix [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Fontmatrix is an open source font manager originally developed on Linux, but now runs on OSX as well.</p>

<p>This man page only provides summaries of some aspects of the program's use. It's main purpose is to make sure you can find the full documentation quickly and easily.</p> <h2>OPTIONS</h2>
<p>The definitive options are in the program's usage statement. Run: <b>fontmatrix --help</b> to view the usage statement.</p>

<dl> 
<dt><b>-l, --lang xx</b></dt> 
<dd>Overrides the system locale and runs Fontmatrix in language xx. The language is specified with the same POSIX language codes that are used in the LANG and LC_ALL environment variables. For example, English can be selected with 'en' (generic English), 'en_GB' (British English), 'en_US' (American english), etc. Similarly, Deutsch can be selected with 'de' or 'de_DE'.</dd>
</dl>
<p><b>-la, --langs-available</b> Print a list of languages for which user interface translations are available. To use that language run Fontmatrix as 'fontmatrix -l xx' where xx is the short language code, or set the locale environment variables as described below.</p>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Prints the Fontmatrix version number and exits.</dd> 
<dt><b>-f, --file</b></dt> 
<dd>Open the specified file. It's possible to simply pass the file name as an unqualified argument instead of using this, though if the name begins with a - you will need to use --, eg 'fontmatrix -- -myfile.sla'.</dd> 
<dt><b>-ns, --no-splash</b></dt> 
<dd>Suppresses display of the splash screen during SCribus start-up.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Fontmatrix respects the standard locale environment variables. Others may be used through underlying libraries, such as Qt, or by programs used by Fontmatrix. <b>LC_ALL, LC_MESSAGES, LANG</b> POSIX locale. See <i><a href="/docs/linux/man/1-locale/">locale</a>(1).</i> Fontmatrix uses these three environment variables, in the listed order of precedence, to select the language (including the user interface translation) to use. If none are set, it will fall back on the locale set by the underlying Qt library.</p>
<dl> 
<dt><b>PATH</b></dt> 
<dd>Fontmatrix may search the PATH for external tools if their paths are not specified absolutely. This is currently most likely to affect you if you have multiple copies of <a href="/docs/linux/man/1-fontforge/">fontforge</a>(1) installed. You can set an absolute path to the correct <a href="/docs/linux/man/1-fontforge/">fontforge</a>(1) in your Fontmatrix preferences and bypass the <b>PATH</b> search.</dd>
</dl>
<p>A few important environment variables from other programs are summarised here for convenience, though you should check the original program's documentation if you are having trouble.</p> <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.fontmatrix/</b></dt> 
<dd>User preferences are stored in $HOME/.fontmatrix/ on Unix or Linux. Most other paths are configurable from the Fontmatrix preferences. <b>$HOME/.fonts/</b></dd> 
<dt><b>$HOME/.config/fontconfig/fonts.conf</b></dt> 
 
<dt><b>/etc/fonts</b></dt> 
<dd>Fontconfig, the library used by Fontmatrix to locate fonts, is normally configured with files in /etc/fonts, mainly /etc/fonts/fonts.conf and /etc/fonts/local.conf . It may also use a config file $HOME/.config/fontconfig/fonts.conf and fonts in $HOME/.fonts/ . See <a href="/docs/linux/man/5-fonts-conf/">fonts.conf</a>(5) and the fontconfig documentation for more information. Note that Fontmatrix may also use its internal font path to locate more fonts - see the Preferences dialog and fontmatrix help.</dd>
</dl> <h2>RELATED SOFTWARE AND AFFILIATES</h2>
<p>Scribus - http://www.scribus.net</p>
<p>Other affiliates may be listed in the footer on https://github.com/fontmatrix/fontmatrix</p>

 <h2>BUGS</h2>
<p>See <i>https://github.com/fontmatrix/fontmatrix/issues</i> for the Fontmatrix on-line status tracker, which is used to track bug reports and feature requests. <b>If you intend to submit a bug report or feature request, please search the bug database first.</b></p> <h2>AUTHORS</h2>
<p>Please see the About Fontmatrix option in the Help menu for a list of authors, translators, and contributors.</p>
