---
title: "update-fonts-dir(8)"
name: "update-fonts-dir"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-fonts-dir/"
description: "update-fonts-dir – compile fonts.dir files"
---

<p>update-fonts-dir – compile fonts.dir files</p> <h2>SYNOPSIS</h2>
<pre><code>update-fonts-dir [OPTION] directory ...</code></pre><h2>DESCRIPTION</h2>
<p><b>update-fonts-dir</b> creates a <i>fonts.dir</i> file in an X font directory by invoking <b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x) with the appropriate arguments. It is typically invoked only from the post-installation and post-removal scripts of a <i>package</i> containing fonts for the X Window System, but may be invoked at any time to reconstruct <i>fonts.dir</i> files. For each <i>directory</i>, which is simply the last component of its path (such as ‘75dpi’ or ‘misc’), <b>update-fonts-dir</b> will generate either <i>/usr/lib/X11/fonts/</i>directory<i>/fonts.dir</i> or <i>/usr/share/fonts/X11/</i>directory<i>/fonts.dir</i> from the <i>fonts.scale</i> and font files found within it.</p>
<p>This enables multiple packages to provide names for fonts in the same directory. No font package actually provides the <i>fonts.dir</i> file in the X font directory itself, so there is no danger of overwriting one package's font names with those of another.</p>
<p>For instance, the two packages ‘xfonts-base’ (real) and ‘xfonts-nifty’ (hypothetical) may both install fonts into the directory <i>/usr/lib/X11/fonts/misc</i>, and <b>update-fonts-dir</b> will ensure that the <i>fonts.dir</i> file in that directory contains information about the font files provided by both packages.</p>
<p>The format of <i>fonts.dir</i> files is described in the <b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x) manual page.</p>
<p>An example of how to use <b>update-fonts-dir</b> in package maintainer scripts is provided in the Debian Policy Manual.</p> <h2>OPTIONS</h2>
<p><b>-h, <b>--help</b></b> <b>displays a brief usage message and exits.</b></p>
<p><b>-7, <b>--x11r7-layout</b></b> <b>switches the font layout to the one introduced in X11R7: fonts in</b> <i>/usr/share/fonts/X11/</i>directory (default is: fonts in <i>/usr/lib/X11/fonts/</i>directory)</p> <h2>OPERANDS</h2>
<p><b>update-fonts-dir</b> takes one or more X font directory names to operate on as operands. Only the final path component of the directory name should be specified; e.g.,</p>
<p><b>update-fonts-dir 75dpi</b></p><p>is correct, while ‘<b>update-fonts-dir /usr/X11R6/lib/X11/fonts/75dpi</b>’ and ‘<b>update-fonts-dir /usr/lib/X11/fonts/75dpi</b>’ are not.</p><h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>indicates the width of the terminal device in character cells. This value is used for formatting diagnostic messages. If not set, the terminal is queried using <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1) to determine its width. If that fails, a value of ‘80’ is assumed.</dd>
</dl> <h2>DIAGNOSTICS</h2> <h3>Errors</h3>
<dl> 
<dt><b>usage error: one or more font directories must be provided</b></dt> 
<dd><b>update-fonts-dir</b> was invoked without operands. Supply one or more X font directory names to operate on.</dd> 
<dt><b>usage error: unrecognized option</b></dt> 
<dd><b>update-fonts-dir</b> was invoked with an unrecognized option argument. Use only the options documented in “OPTIONS”, above.</dd> 
<dt><b>fatal error: path to X font directory must be used</b></dt> 
<dd>A directory name was supplied that was not an X font directory name. Supply X font directory names only.</dd>
</dl> <h3>Warnings</h3>
<dl> 
<dt><b>warning: absolute path </b><i>directory</i><b> was provided</b></dt> 
<dd>Usage of absolute paths is deprecated. Use only the final component of the X font directory name for <i>directory</i>.</dd> 
<dt><b>warning: </b><i>directory</i><b> does not exist or is not a directory</b></dt> 
<dd>The supplied <i>directory</i> was invalid. <b>update-fonts-dir</b> skipped it.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd><b>update-fonts-dir</b> ran successfully.</dd> 
<dt>1</dt> 
<dd><b>update-fonts-dir</b> experienced a fatal error; see the section on diagnostic messages above.</dd> 
<dt>2</dt> 
<dd><b>update-fonts-dir</b> was invoked with invalid arguments.</dd>
</dl> <h2>BUGS</h2>
<p>See the Debian Bug Tracking System ⟨URL: https://bugs.debian.org/xfonts-utils ⟩. If you wish to report a bug in <b>update-fonts-dir</b>, please see <i>/usr/share/doc/debian/bug-reporting.txt</i> or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>update-fonts-dir</b> was written by Branden Robinson.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x)</p>
