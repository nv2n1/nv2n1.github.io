---
title: "update-fonts-alias(8)"
name: "update-fonts-alias"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-fonts-alias/"
description: "update-fonts-alias – compile fonts.alias files"
---

<p>update-fonts-alias – compile fonts.alias files</p> <h2>SYNOPSIS</h2>
<pre><code>update-fonts-alias [OPTION] directory ...</code></pre><h2>DESCRIPTION</h2>
<p><b>update-fonts-alias</b> assembles a <i>fonts.alias</i> file in an X font directory using one or more alias files found in a subdirectory of <i>/etc/X11/fonts/</i>. It is typically invoked only from the post-installation and post-removal scripts of a <i>package</i> containing X Window System fonts that provide aliases for their XLFD names, but may be invoked at any time to reconstruct <i>fonts.alias</i> files. For each <i>directory</i>, which is simply the last component of its path (such as ‘75dpi’ or ‘misc’), <b>update-fonts-alias</b> will assemble either <i>/usr/lib/X11/fonts/</i>directory<i>/fonts.alias</i> or <i>/usr/share/fonts/X11/</i>directory<i>/fonts.alias</i> from the files found in <i>/etc/X11/fonts/</i>directory<i>/</i>package<i>.alias</i>.</p>
<p>This enables multiple packages to provide aliases for fonts in the same directory. No font package actually provides the <i>fonts.alias</i> file in the X font directory itself, so there is no danger of overwriting one package's aliases with those of another.</p>
<p>For instance, the two packages ‘xfonts-base’ and ‘xfonts-base-transcoded’ may both install fonts into the directory <i>/usr/lib/X11/fonts/misc</i>. They each place their <i>fonts.alias</i> files in <i>/etc/X11/fonts/misc/xfonts-base.alias</i> and <i>/etc/X11/fonts/misc/xfonts-base-transcoded.alias</i> (respectively). <b>update-fonts-alias</b> concatenates these two files (as well as any others that match <i>/etc/X11/fonts/misc/*.alias</i>) into <i>/usr/lib/X11/fonts/misc/fonts.alias</i>.</p>
<p>The format of <i>fonts.alias</i> files is described in the <b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x) manual page.</p>
<p>An example of how to use <b>update-fonts-alias</b> in package maintainer scripts is provided in the Debian Policy Manual.</p> <h2>OPTIONS</h2>
<p><b>-h, <b>--help</b></b> <b>displays a brief usage message and exits.</b></p> <h2>OPERANDS</h2>
<p><b>update-fonts-alias</b> takes one or more X font directory names to operate on as operands. Only the final path component of the directory name should be specified; e.g.,</p>
<p><b>update-fonts-alias 75dpi</b></p><p>is correct, while ‘<b>update-fonts-alias /usr/X11R6/lib/X11/fonts/75dpi</b>’ and ‘<b>update-fonts-alias /usr/lib/X11/fonts/75dpi</b>’ are not.</p><h2>ENVIRONMENT</h2>
<dl> 
<dt><b>COLUMNS</b></dt> 
<dd>indicates the width of the terminal device in character cells. This value is used for formatting diagnostic messages. If not set, the terminal is queried using <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1) to determine its width. If that fails, a value of ‘80’ is assumed.</dd>
</dl> <h2>DIAGNOSTICS</h2> <h3>Errors</h3>
<dl> 
<dt><b>usage error: one or more font directories must be provided</b></dt> 
<dd><b>update-fonts-alias</b> was invoked without operands. Supply one or more X font directory names to operate on.</dd> 
<dt><b>usage error: unrecognized option</b></dt> 
<dd><b>update-fonts-alias</b> was invoked with an unrecognized option argument. Use only the options documented in “OPTIONS”, above.</dd> 
<dt><b>fatal error: path to X font directory must be used</b></dt> 
<dd>A directory name was supplied that was not an X font directory name. Supply X font directory names only.</dd>
</dl> <h3>Warnings</h3>
<dl> 
<dt><b>warning: absolute path </b><i>directory</i><b> was provided</b></dt> 
<dd>Usage of absolute paths is deprecated. Use only the final component of the X font directory name for <i>directory</i>.</dd> 
<dt><b>warning: </b><i>directory</i><b> does not exist or is not a directory</b></dt> 
<dd>The supplied <i>directory</i> was invalid. <b>update-fonts-alias</b> skipped it.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd><b>update-fonts-alias</b> ran successfully.</dd> 
<dt>1</dt> 
<dd><b>update-fonts-alias</b> experienced a fatal error; see the section on diagnostic messages above.</dd> 
<dt>2</dt> 
<dd><b>update-fonts-alias</b> was invoked with invalid arguments.</dd>
</dl> <h2>BUGS</h2>
<p>See the Debian Bug Tracking System ⟨URL: https://bugs.debian.org/xfonts-utils ⟩. If you wish to report a bug in <b>update-fonts-alias</b>, please see <i>/usr/share/doc/debian/bug-reporting.txt</i> or the <b>reportbug</b>(1) command.</p> <h2>AUTHOR</h2>
<p><b>update-fonts-alias</b> was written by Branden Robinson.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></b>(1x)</p>
