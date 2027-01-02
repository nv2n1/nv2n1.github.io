---
title: "figlet-toilet(1)"
name: "figlet-toilet"
section: "1"
letter: "f"
url: "/docs/linux/man/1-figlet-toilet/"
description: "TOIlet – display large colourful characters"
---

<p>TOIlet – display large colourful characters</p> <h2>SYNOPSIS</h2>
<p>toilet [ -hkosctvSW ] [ -d fontdirectory ]</p><dl> 
 
<dd>[ <b>-f</b> <i>fontfile</i> ] [ <b>-F</b> <i>filter</i> ] [ <b>-w</b> <i>outputwidth</i> ]</dd> 
 
<dd>[ <b>-I</b> <i>infocode</i> ] [ <b>-E</b> <i>format</i> ] [ <i>message</i> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>TOIlet</b> prints text using large characters made of smaller characters. It is similar in many ways to <b>FIGlet</b> with additional features such as Unicode handling, colour fonts, filters and various export formats.</p> <h2>USAGE</h2>
<p><b>TOIlet</b> either reads its input from the command line or from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --font &lt;name&gt;</b></dt> 
<dd>Use the given font instead of the default value. Fonts are <b>.flf</b> or <b>.tlf</b> files stored in the <b>/usr/share/figlet</b> directory. Fonts are looked first in the font directory, then in the current directory. There is also a special built-in font called <i>term</i> that serves as a fallback if no font is available.</dd> 
<dt><b>-d, --directory &lt;dir&gt;</b></dt> 
<dd>Specify the directory in which to look for fonts. The default value is set at build time and usually defaults to <b>/usr/share/figlet.</b></dd> 
<dt><b>-s, -S, -k, -W, -o</b></dt> 
<dd>Select character composition rules. <b>-S</b> sets smushing (nicely merging glyphs), <b>-k</b> sets kerning (rendering subcharacters as close to each other as possible), <b>-W</b> renders characters at their full width and <b>-o</b> sets overlapping (glyphs slightly overlap the previous one). <b>-s</b> (default behaviour) uses the font's smushing information if any, otherwise forces overlapping, or does nothing if the glyph only has one subcharacter.</dd> 
<dt><b>-w, --width &lt;width&gt;</b></dt> 
<dd>Set the output width. By default, <b>TOIlet</b> will wrap its output at 80 character columns.</dd> 
<dt><b>-t, --termwidth</b></dt> 
<dd>Set the output width to the terminal width.</dd> 
<dt><b>-c, --center</b></dt> 
<dd>Center the output text horizontally within the terminal width.</dd> 
<dt><b>-F, --filter &lt;filters&gt;</b></dt> 
 
<dt><b>-F, --filter list</b></dt> 
 
<dt><b>--gay, --metal</b></dt> 
<dd>Specify a list of filters to be applied to the output. <i>&lt;filters&gt;</i> is a colon-separated list of filters such as <i>crop:rotate:gay</i> and the special argument <i>list</i> outputs a list of available filters. <p><b>--gay</b> and <b>--metal</b> are shortcuts to commonly used filters that are guaranteed to exist. Several <b>-F</b> flags can also be specified on the command line, in which case filters will be applied in order of appearance.</p> </dd> 
<dt><b>-E, --export &lt;format&gt;</b></dt> 
 
<dt><b>-E, --export list</b></dt> 
 
<dt><b>--irc, --html</b></dt> 
<dd>Specify the output format. By default, <b>TOIlet</b> will output UTF-8 text using ANSI colour codes suitable for most terminals such as XTerm or rxvt. <i>&lt;format&gt;</i> is the name of the export format as recognised by libcaca. The special argument <i>list</i> outputs a list of available export formats. <p><b>--irc</b> and <b>--html</b> are shortcuts to commonly used export formats that are guaranteed to exist.</p> </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><b>-I, --infocode &lt;code&gt;</b></dt> 
<dd>Print a <b>FIGlet</b> infocode. This flag is only here for <b>FIGlet</b> compatibility, see the <b>figlet</b> manpage for more information about it.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>toilet Hello World</p>
<p>toilet Hello | toilet</p>
<p>tail -f /var/log/messages | toilet -f term --gay</p> <h2>BUGS</h2>
<p><b>FIGlet</b> compatibility is not complete yet.</p> <h2>AUTHOR</h2>
<p><b>TOIlet</b> and this manual page were written by Sam Hocevar &lt;sam@hocevar.net&gt;. There is a webpage available at http://caca.zoy.org/wiki/toilet .</p> <h2>SEE ALSO</h2>
<p>figlet(6)</p>
