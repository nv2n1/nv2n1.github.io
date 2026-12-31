---

title: "scribus(1)"
name: "scribus"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scribus/"
description: "scribus – cross platform WYSIWYG desktop publishing app"
---

<p>scribus – cross platform WYSIWYG desktop publishing app</p> <h2>SYNOPSIS</h2>
<pre><code>scribus [-h|--help] [-v|--version] [-l|--lang language] [-la|--langs-available] [-f|--file|--] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>Scribus is an open source desktop publishing program. It provides true WYSIWYG editing, excellent PDF export facilities, and a wide range of other input and output options.</p>
<p>Please see the scribus documentation at <i>http://docs.scribus.net/</i> or the program's built in help for more comprehensive and up-to-date documentation.</p>
<p>This man page only provides summaries of some aspects of the program's use. It's main purpose is to make sure you can find the full documentation quickly and easily.</p> <h2>OPTIONS</h2>
<p>The definitive options are in the program's usage statement. Run: <b>scribus --help</b> to view the usage statement.</p>

<dl> 
<dt><b>-l, --lang xx</b></dt> 
<dd>Overrides the system locale and runs Scribus in language xx. The language is specified with the same POSIX language codes that are used in the LANG and LC_ALL environment variables. For example, English can be selected with 'en' (generic English), 'en_GB' (British English), 'en_US' (American english), etc. Similarly, Deutsch can be selected with 'de' or 'de_DE'.</dd> 
<dt><b>-la, --langs-available</b></dt> 
<dd>Print a list of languages for which user interface translations are available. To use that language run Scribus as 'scribus -l xx' where xx is the short language code, or set the locale environment variables as described below.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints the Scribus version number and exits.</dd> 
<dt><b>-f, --file</b></dt> 
<dd>Open the specified file. It's possible to simply pass the file name as an unqualified argument instead of using this, though if the name begins with a - you will need to use --, eg 'scribus -- -myfile.sla'.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a brief usage summary.</dd> 
<dt><b>-fi, --font-info</b></dt> 
<dd>Shows the font file listing as Scribus starts. This can be used for diagnosing missing glyphs within fonts or possible broken font files.</dd> 
<dt><b>-pi, --profile-info</b></dt> 
<dd>Shows the color profiles listing which Scribus can use. This can be used for diagnosing missing or broken color profiles.</dd> 
<dt><b>-pr, --prefs &lt;filename&gt;</b></dt> 
<dd>Use filename as path for user given preferences.</dd> 
<dt><b>-py, --python-script &lt;script&gt; [arguments ...]</b></dt> 
<dd>Run script in Python [with optional arguments]. This option must be last option used.</dd> 
<dt><b>-ns, --no-splash</b></dt> 
<dd>Suppresses display of the splash screen during Scribus start-up.</dd> 
<dt><b>-nns, --never-splash</b></dt> 
<dd>Stop the showing of the splashscreen on startup. Writes an empty file called .neversplash in ~/.config/scribus.</dd> 
<dt><b>-sb, --swap-buttons</b></dt> 
<dd>Use right to left dialog button ordering (eg. Cancel/No/Yes instead of Yes/No/Cancel)</dd> 
<dt><b>-u, --upgradecheck</b></dt> 
<dd>Downloads a file from our scribus server indicating latest available versions.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Scribus respects the standard locale environment variables. Others may be used through underlying libraries, such as Qt, or by programs used by Scribus. <i>http://docs.scribus.net/</i> and the in-program documentation may note other environment variables used by Scribus or the programs and libraries it uses.</p>
<dl> 
<dt><b>LC_ALL, LC_MESSAGES, LANG</b></dt> 
<dd>POSIX locale. See <i><a href="/docs/linux/man/1-locale/">locale</a>(1).</i> Scribus uses these three environment variables, in the listed order of precedence, to select the language (including the user interface translation) to use. If none are set, it will fall back on the locale set by the underlying Qt library.</dd> 
<dt><b>PATH</b></dt> 
<dd>Scribus may search the PATH for external tools if their paths are not specified absolutely. This is currently most likely to affect you if you have multiple copies of <a href="/docs/linux/man/1-gs/">gs</a>(1) installed. You can set an absolute path to the correct <a href="/docs/linux/man/1-gs/">gs</a>(1) in your Scribus preferences and bypass the <b>PATH</b> search.</dd>
</dl>
<p>A few important environment variables from other programs are summarised here for convenience, though you should check the original program's documentation if you are having trouble.</p>
<dl> 
<dt><b>GS_FONTPATH</b></dt> 
<dd>GhostScript font path. Affects the font search path for GhostScript, a component Scribus uses for some PostScript operations. Add new directories containing fonts to this colon-separated list to help GhostScript find fonts in non-standard locations. See <a href="/docs/linux/man/1-gs/">gs</a>(1) and the GhostScript HTML documentation for more information.</dd> 
<dt><b>GS_LIB</b></dt> 
<dd>GhostScript library path. GhostScript searches this path for Fontmap files. Like <b>GS_FONTPATH</b> it's a colon separated list of directories. You will usually want to use <b>GS_FONTPATH</b> instead, though building a Fontmap file and using <b>GS_LIB</b> can speed things up if you have a <i>lot</i> of fonts. See <a href="/docs/linux/man/1-gs/">gs</a>(1) and the GhostScript HTML documentation for more information.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.config/scribus/</b></dt> 
<dd>User preferences are stored in $HOME/.config/scribus/ on Unix or Linux. Most other paths are configurable from the Scribus preferences. Scribus 1.5 preferences are separate from Scribus 1.3.x. User preferences for Mac OS X, OS/2 and Windows are documented in the help docs (F1) in Scribus. <b>$HOME/.config/scribus/scribus150.rc</b> Scribus preferences file - formatted in a custom xml schema. May eventually be retired in favour of new format prefs file. <b>$HOME/.config/scribus/prefs150.xml</b> Scribus 1.5.x preferences are separate from Scribus 1.3.x</dd> 
<dt><b>$HOME/.fonts/</b></dt> 
 
<dt><b>$HOME/.fonts.conf</b></dt> 
 
<dt><b>/etc/fonts</b></dt> 
<dd>Fontconfig, the library used by Scribus to locate fonts, is normally configured with files in /etc/fonts, mainly /etc/fonts/fonts.conf and /etc/fonts/local.conf . It may also use a config file $HOME/.fonts.conf and fonts in $HOME/.fonts/ . See <a href="/docs/linux/man/5-fonts-conf/">fonts.conf</a>(5) and the fontconfig documentation for more information. Note that Scribus may also use its internal font path to locate more fonts - see the Preferences dialog and scribus help.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The scribus documentation site http://docs.scribus.net/ and home page http://www.scribus.net/</p>
<p><a href="/docs/linux/man/1-gs/">gs</a>(1), the gs html docs, and http://www.ghostscript.com/</p>

<p>The Qt library - http://www.trolltech.com/</p>
<p><a href="/docs/linux/man/5-fonts-conf/">fonts-conf</a>(5) for info on configuring FontConfig</p> <h2>RELATED SOFTWARE AND AFFILIATES</h2>
<p><a href="/docs/linux/man/1-inkscape/">inkscape</a>(1) - http://inkscape.org/</p>
<p>OpenClipArt - http://openclipart.org/</p>
<p>Fontmatrix - http://fontmatrix.be/</p>
<p>Other affiliates may be listed in the footer on http://www.scribus.net/</p>

 <h2>BUGS</h2>
<p>See <i>http://bugs.scribus.net/</i> for the Scribus on-line status tracker, which is used to track bug reports and feature requests. <b>If you intend to submit a bug report or feature request, please search the bug database first.</b></p> <h2>AUTHORS</h2>
<p>Please see the About Scribus option in the Help menu for a list of authors, translators, and contributors.</p>
