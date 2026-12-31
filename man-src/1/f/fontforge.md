---

title: "fontforge(1)"
name: "fontforge"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fontforge/"
description: "fontforge – create, modify, and view font files"
---

<p>fontforge – create, modify, and view font files</p> <h2>SYNOPSIS</h2>
<pre><code>fontforge [-allglyphs] [-c string] [-display str] [-lang=ff] [-lang=py] [-help] [-last] [-new] [-nosplash] [-quiet] [-recover mode] [-script file] [-skippyfile] [-skippyplug] [-sync] [-unique] [-usage] [-version] [fontfile ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>FontForge</b> will read PostScript (pfa, pfb, ps, cid), OpenType (otf), TrueType (ttf, ttc), Macintosh resource fonts (dfont, bin, hqx), Scaled Vector Graphics (svg), TeX bitmap (pk), Glyph Bitmap Distribution Format (bdf), and X11 bitmap (pcf) fonts. Font files may be compressed with gzip (for example, myfont.pcf.gz). <b>FontForge</b> will also read its own format: Spline Font Database (sfd) files.</p>
<p>If the argument list contains a font file name (or several), <b>fontforge</b> opens a <b>fontview</b> window for each font displaying the characters of that font. In the absence of options or arguments, the program opens a file-picker window, allowing you to browse your disk to find a font file, or create a new one.</p>
<p>This manual page is intended only as a rudimentary overview; see the HTML Users Manual for more complete information.</p>
<p>If no <i>fontfiles</i> are specified, and neither is <b>-new</b>, and there is nothing to recover, then <b>FontForge</b> will produce an open font dialogue box.</p>
<p>If a <i>scriptfile</i> is specified then <b>FontForge</b> will not open the X display, nor will it process any additional arguments. It will execute the <i>scriptfile</i> and give it any remaining arguments</p>
<p>If the first argument is an executable filename, and that file's first line contains &quot;fontforge&quot;, then it will be treated as a <i>scriptfile</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-new</b></dt> 
<dd>Creates a new font.</dd> 
<dt><b>-last</b></dt> 
<dd>Loads the last sfd file closed.</dd> 
<dt><b>-recover none|auto|inquire|clean</b></dt> 
<dd>Control error recovery. <b>none</b> suppresses crash revcovery. <b>auto</b> performs automatic recover if the program crashed before saving changes; this is the default. <b>inquire</b> asks what to do with auto-saved crash recovery files. <b>clean</b> deletes recovery information.</dd> 
<dt><b>-allglyphs</b></dt> 
<dd>Load all glyphs in the 'glyf' table. of a TrueType collection.</dd> 
<dt><b>-nosplash</b></dt> 
<dd>Suppress display of the splash screen.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Don't print non-essential information to stderr.</dd> 
<dt><b>-unique</b></dt> 
<dd>If a copy of fontforge is already running, open all arguments in it and have this process exit.</dd> 
<dt><b>-display <i>display-name</i></b></dt> 
<dd>Employ the X display specified by the string <i>display-name</i> (for example: localhost:0).</dd> 
<dt><b>-sync</b></dt> 
<dd>Syncs the display, debugging.</dd> 
<dt><b>-help</b></dt> 
<dd>Displays a help message and exits.</dd> 
<dt><b>-docs</b></dt> 
<dd>Displays help file output and then invokes a browser using the <b>BROWSER</b> environment variable.</dd> 
<dt><b>-version</b></dt> 
<dd>Prints the version of fontforge and exits.</dd> 
<dt><b>-lang</b>=py</dt> 
<dd>Use Python for scripts (may precede <b>-script</b>).</dd> 
<dt><b>-lang</b>=ff</dt> 
<dd>Use fontforge's legacy scripting language.</dd> 
<dt><b>-script <i>scriptfile</i></b></dt> 
<dd>Executes <i>scriptfile</i>. Must be the first option (or follow <b>-lang</b>). All other arguments are passed to <i>scriptfile</i>. Execute the script named <i>file</i>. Does not open the X display. This must be the first argument passed to <b>FontForge</b>. Any other arguments are handled by the script file itself. Any other command line arguments will be passed to the script. The program contains a command interpreter, which allows access to most but not all of its interactive features. If a script file is executable, and if its first line contains the string &quot;fontforge&quot;, then the argument <b>-script</b> may be omitted. This means that <b>FontForge</b> can be used as an interpreter.</dd> 
<dt><b>-dry <i>scriptfile</i></b></dt> 
<dd>Syntax checks <i>scriptfile</i> (dry run). Must be the first option. All other arguments are passed to <i>scriptfile</i>. This option can only be used with fontforge's own scripting language, not with Python.</dd> 
<dt><b>-c <i>script-string</i></b></dt> 
<dd>Executes argument as scripting commands. Must be the first option. All other arguments are passed to the script.</dd> 
<dt><b>-skippyfile</b></dt> 
<dd>Do not execute Python init scripts when initializing.</dd> 
<dt><b>-skippyplug</b></dt> 
<dd>Do not load (enabled) Python plugins when initializing.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Sample usage:</p>

<p>fontforge myfont.ttf &amp;</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>BROWSER</b></dt> 
<dd>Specifies the name of a browser program for examining online documentation.</dd> 
<dt><b>AUTOTRACE</b></dt> 
<dd>Specifies the location of the autotrace program. Usually FontForge can figure this out without help, but not always.</dd> 
<dt><b>MF</b></dt> 
<dd>Specifies the location of the <b>metafont</b> program.</dd> 
<dt><b>FONTFORGE_VERBOSE</b></dt> 
<dd>Turns on verbose mode in scripting. Each statement is printed as it is executed.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.FontForge/autosave</dt> 
<dd>Crash recovery directory.</dd> 
<dt>/usr/share/fontforge/*.ui</dt> 
<dd>Translations for user interfaces.</dd> 
<dt>/usr/share/fontforge/doc/*.html</dt> 
<dd>Optional location for online documentation.</dd> 
<dt>/usr/share/fontforge/*.cidmap</dt> 
<dd>&quot;Encoding&quot; files for Adobe's cid formats, from http://fontforge.sourceforge.net/cidmaps.tgz.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sfddiff/">sfddiff</a></b>(1)</p>
<p>The HTML version of the <b>FontForge</b> manual, available online at: http://fontforge.sourceforge.net/.</p> <h2>NOTE</h2>
<p><b>FontForge</b> used to be called <b>PfaEdit</b>.</p> <h2>AUTHORS</h2>
<p><b>FontForge</b> is Copyright © 2000–2014 by George Williams, and is currently maintained by the FontForge development team. See /usr/share/doc/fontforge/AUTHORS for a comprehensive list of contributors.</p> <h2>LICENSE</h2>
<p>FontForge is licensed under GPLv3+: GNU GPL version 3 or later (http://gnu.org/licenses/gpl.html) with many parts covered by a BSD license (http://fontforge.org/license.html). Please read the LICENSE file included in the FontForge distribution for details, or see https://github.com/fontforge/fontforge/blob/master/LICENSE.</p>
<p>FontForge is available as a whole under the terms of the GNU GPL (http://www.gnu.org/copyleft/gpl.html), version 3 or any later version. However, almost all of its parts are available under the &quot;revised BSD license&quot; (http://www.law.yi.org/~sfllaw/talks/bsd.pdf) because FontForge was mostly written by George Williams, using that license.</p>
<p>The Revised BSD License is very permissive, and allows for code to be combined with other code under other licenses.</p>
<p>There are many useful libraries available under copyleft libre licenses, such as the LGPL and GPL, which FontForge started to use in 2012.</p>
<p>For example, Pango and Cairo are available under the LGPL.</p>
<p>Some features added since 2012 are licensed by their individual developers under the GPLv3.</p> <h2>BUGS</h2>
<p>See the FontForge Github Issue Tracker, at https://github.com/fontforge/fontforge/issues/.</p>
