---
title: "g.mkfontcap(1)"
name: "g-mkfontcap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-mkfontcap/"
description: "g.mkfontcap – Generates the font configuration file by scanning various directories for fonts."
---

<p><i></i><b>g.mkfontcap</b> - Generates the font configuration file by scanning various directories for fonts.</p> <h2>KEYWORDS</h2>
<p>general, display</p> <h2>SYNOPSIS</h2>
<p>g.mkfontcap g.mkfontcap --help g.mkfontcap [-s] [extradirs=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Write font configuration file to standard output instead of $GISBASE/etc</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>extradirs</b>=<i>string</i></dt> 
<dd>List of extra directories to scan <br/> Comma-separated list of extra directories to scan for Freetype-compatible fonts as well as the defaults (see documentation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.mkfontcap</i> is a utility to generate a GRASS font configuration file (&quot;fontcap&quot;) containing details of the fonts available on the current system. If Freetype is not installed, the font list will be limited to the set of Hershey stroke fonts supplied with GRASS. With Freetype enabled however, the module will recursively scan all files within a predefined hierarchy to find Freetype-compatible scalable fonts. The list of directories scanned is currently: <br/>
</p>
<pre>    /usr/lib/X11/fonts
    /usr/share/X11/fonts
    /usr/share/fonts
    /usr/local/share/fonts
    ${HOME}/Library/Fonts
    /Library/Fonts
    /System/Library/Fonts
    ${WINDIR}/Fonts
</pre>
<p>These correspond to directories where fonts can be found on some common operating systems. Extra directories to search can easily by added using the <b>extradirs</b> parameter, which accepts a comma-separated list. An extra directory may optionally contain an environment variable <i>at the start</i> of the string, if enclosed in ${xxx} syntax (see examples above).</p>
<p>The module will normally write to the standard fontcap file location, $GISBASE/etc/fontcap. If the environment variable GRASS_FONT_CAP is set, the output will instead be written to the file specified by that variable. This is useful if you don’t have permission to modify $GISBASE/etc/fontcap: in this case you can use e.g. <br/>
</p>
<pre># use local file version instead of system copy
GRASS_FONT_CAP=$HOME/.gfontcap
export GRASS_FONT_CAP
g.mkfontcap
</pre>
<p>to create a personal copy and then to make GRASS use that file instead of the system copy.</p>
<p>The output list of fonts is sorted first by type (Stroke fonts first, followed by Freetype) and within each type by the short name of the font.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.font</i> <i></i></p> <h2>AUTHOR</h2>
<p>Paul Kelly</p> <h2>SOURCE CODE</h2>
<p>Available at: g.mkfontcap source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
