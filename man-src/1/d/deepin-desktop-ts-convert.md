---
title: "deepin-desktop-ts-convert(1)"
name: "deepin-desktop-ts-convert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deepin-desktop-ts-convert/"
description: "deepin-desktop-ts-convert – convert between .desktop file and .ts file to ease translation"
---

<p>deepin-desktop-ts-convert – convert between .desktop file and .ts file to ease translation</p> <h2>SYNOPSIS</h2>
<pre><code>deepin-desktop-ts-convert init desktopFile outputTsDir
deepin-desktop-ts-convert desktop2ts desktopFile outputTsDir
deepin-desktop-ts-convert ts2desktop desktopFile tsDir outputDesktopFile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>deepin-desktop-ts-convert</b> command as provided by <b>deepin-gettext-tools</b> package.</p>
<p><b>deepin-desktop-ts-convert</b> is a utility that helps developers convert translatable strings in desktop files into ts files to ease translation work. Translated strings in ts files can be merged back to original desktop file too with the help of this utility.</p>
<p>Such workflow is adopted by most Deepin software.</p> <h2>USAGE</h2>
<p>To initialise conversion, use <i>deepin-desktop-ts-convert init</i> subcommand. In which case source ts file will be put into <i>outputTsDir/desktop.ts</i> and translation ts files should be named as <i>outputTsDir/desktop_&lt;lang&gt;.ts</i>.</p>
 <pre>deepin-desktop-ts-convert init desktopFile outputTsDir</pre> <p>To update ts files from a new version of desktop file, use <i>deepin-desktop-ts-convert desktop2ts</i> subcommand. The updated ts file given as outputTsDir/desktop.ts file.</p>
 <pre>deepin-desktop-ts-convert desktop2ts desktopFile outputTsDir</pre> <p>To generate translated desktop files, use <i>deepin-desktop-ts-convert ts2desktop</i> subcommand.</p>
 <pre>deepin-desktop-ts-convert ts2desktop desktopFile tsDir outputDesktopFile</pre> <h2>SEE ALSO</h2>
<p><b>deepin-update-pot</b>(1), <b>deepin-generate-mo</b>(1), <b>deepin-policy-ts-convert</b>(1).</p>
<p>The programs are further documented in the <i>README.md</i> as provided with this debian package under <i>/usr/share/doc/deepin-gettext-tools/</i> directory.</p> <h2>AUTHOR</h2>
<p><b>deepin-gettext-tools</b> is written by Deepin Technology Co., Ltd.</p>
<p>This manual page was written by <a href="mailto:073plan@gmail.com">Boyuan Yang</a> for the Debian Project (but may be used by others).</p>
