---
title: "update-fonts-scale(8)"
name: "update-fonts-scale"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-fonts-scale/"
description: "update-fonts-scale – generate fonts.scale files"
---

<p>update-fonts-scale – generate fonts.scale files</p> <h2>SYNOPSIS</h2>
<pre><code>update-fonts-scale [OPTION] directory ...</code></pre><h2>DESCRIPTION</h2>
<p><b>update-fonts-scale</b> assembles a <i>fonts.scale</i> file in an X font directory using one or more scale files found in a subdirectory of <i>/etc/X11/fonts/</i>. It is typically invoked only from the post-installation and post-removal scripts of a package containing scalable fonts usable by the X Window System whose X LFD font names are not in the font files themselves, but may be invoked at any time to reconstruct <i>fonts.scale</i> files. For each <i>directory</i>, which is either an absolute path to an X font directory or (preferably) simply the last component of its path (such as ‘75dpi’ or ‘misc’), <b>update-fonts-scale</b> will assemble either <i>/usr/lib/X11/fonts/</i>directory<i>/fonts.scale</i> or <i>/usr/share/fonts/X11/</i>directory<i>/fonts.scale</i> from the index files found at <i>/etc/X11/fonts/</i>directory<i>/</i>package<i>.scale</i>, where <i>package</i> is the name of the package installing the fonts.</p>
<p>This enables multiple packages to provide names for fonts in the same directory. No font package actually provides the <i>fonts.scale</i> file in the X font directory itself, so there is no danger of overwriting one package's font names with those of another.</p>
<p>For instance, the two packages ‘xfonts-scalable’ (real) and ‘xfonts-nifty’ (hypothetical) may both install fonts into the directory <i>/usr/lib/X11/fonts/Type1</i>. They each place their <i>fonts.scale</i> files in <i>/etc/X11/fonts/Type1/xfonts-scalable.scale</i> and <i>/etc/X11/fonts/Type1/xfonts-nifty.scale</i> (respectively). <b>update-fonts-scale</b> concatenates these two files (as well as any others that match <i>/etc/X11/fonts/Type1/*.scale</i>) into <i>/usr/lib/X11/fonts/Type1/fonts.scale</i>.</p>
<p>The format for <i>fonts.scale</i> files is given in the <b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x) manual page.</p>
<p>An example of how to use <b>update-fonts-scale</b> in package maintainer scripts is provided in the Debian Policy Manual.</p> <h2>OPTIONS</h2>
<p><b>-h, <b>--help</b></b> <b>displays a brief usage message and exits.</b></p> <h2>OPERANDS</h2>
<p><b>update-fonts-scale</b> takes one or more X font directory names to operate on as operands. Only the final path component of the directory name should be specified; e.g.,</p>
<p><b>update-fonts-scale 75dpi</b></p><p>is correct, while ‘<b>update-fonts-scale /usr/X11R6/lib/X11/fonts/75dpi</b>’ and ‘<b>update-fonts-scale /usr/lib/X11/fonts/75dpi</b>’ are not.</p><h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>indicates the width of the terminal device in character cells. This value is used for formatting diagnostic messages. If not set, the terminal is queried using <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1) to determine its width. If that fails, a value of ‘80’ is assumed.</dd> 
<dt><b>DEBUG</b></dt> 
<dd>determines whether low-level diagnostic messages are issued to standard error output. A null (empty) or unset value indicates that they are not, and a non-null value indicates that they are.</dd>
</dl> <h2>DIAGNOSTICS</h2> <h3>Errors</h3>
<dl> 
<dt><b>usage error: one or more font directories must be provided</b></dt> 
<dd><b>update-fonts-scale</b> was invoked without operands. Supply one or more X font directory names to operate on.</dd> 
<dt><b>usage error: unrecognized option</b></dt> 
<dd><b>update-fonts-scale</b> was invoked with an unrecognized option argument. Use only the options documented in “OPTIONS”, above.</dd> 
<dt><b>fatal error: path to X font directory must be used</b></dt> 
<dd>A directory name was supplied that was not an X font directory name. Supply X font directory names only.</dd>
</dl> <h3>Warnings</h3>
<dl> 
<dt><b>warning: absolute path </b><i>directory</i><b> was provided</b></dt> 
<dd>Usage of absolute paths is deprecated. Use only the final component of the X font directory name for <i>directory</i>.</dd> 
<dt><b>warning: </b><i>directory</i><b> does not exist or is not a directory</b></dt> 
<dd>The supplied <i>directory</i> was invalid. <b>update-fonts-scale</b> skipped it.</dd>
</dl> <h3>Notes</h3>
<p>Notes are only displayed under special circumstances; see “ENVIRONMENT”. above.</p>
<dl> 
<dt><b>note: </b><i>index</i><b> references nonexistent font file </b><i>filename</i></dt> 
<dd>The index file <i>/etc/X11/fonts/</i>directory<i>/</i>package<i>.scale</i>, refers to a nonexistent font file, <i>filename</i>. This is normal when <i>package</i> has been removed, but not purged from the system. In other circumstances, it likely indicates an error in <i>package</i>.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd><b>update-fonts-scale</b> ran successfully.</dd> 
<dt>1</dt> 
<dd><b>update-fonts-scale</b> experienced a fatal error; see the section on diagnostic messages above.</dd> 
<dt>2</dt> 
<dd><b>update-fonts-scale</b> was invoked with invalid arguments.</dd>
</dl> <h2>BUGS</h2>
<p>See the Debian Bug Tracking System ⟨URL: https://bugs.debian.org/xfonts-utils ⟩. If you wish to report a bug in <b>update-fonts-scale</b>, please see <i>/usr/share/doc/debian/bug-reporting.txt</i> or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>update-fonts-scale</b> was written by Branden Robinson.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x)</p>
