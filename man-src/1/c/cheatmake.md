---

title: "cheatmake(1)"
name: "cheatmake"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cheatmake/"
description: "cheatmake – fool make into not rebuilding certain files"
---

<p>cheatmake – fool <b>make</b> into not rebuilding certain files</p> <h2>SYNOPSIS</h2>
<pre><code>cheatmake [hidechangefile] [show] [whyfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>cheatmake</b> is used to save time when recompiling. It can fool make into skipping files that haven't changed in a meaningful way. This can be used for instance when you change a comment in a file but none of the actual code.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>OPTIONS</h2>
<p><b>hidechange</b> <i>file</i></p>
<p>Hides the fact that file was changed by setting the timestamp into the past. Use with care!</p>
<p><b>show</b></p>
<p>Lists what files <b>make</b> currently needs to rebuild</p>
<p><b>why</b> <i>file</i></p>
<p>Explains why make must rebuild file</p> <h2>ENVIRONMENT</h2>
<p>One of the following variables (but not both) should be set if the source directory is different from the build directory. If the build directory is simply a subdirectory of the source directory, the simpler variable <b>OBJ_SUBDIR</b> should be used.</p>
<p><b>OBJ_SUBJDIR</b></p>
<p>Indicates that the build directory is in the given subdirectory of the source directory. For instance, if the source directory is kdesdk and the build directory is kdesdk/obj-i386-linux, then <b>OBJ_SUBDIR</b> should be set to <i>obj-i386-linux</i>.</p>
<p><b>OBJ_REPLACEMENT</b></p>
<p>A <b>sed</b> expression that is used to transform the source directory into the build directory. For instance, if the source directory is kdesdk/obj-i386-linux, then <b>OBJ_REPLACEMENT</b> should be set to <i>s#kdesdk#kdesdk-obj#</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-make/">make</a>(1)</p> <h2>AUTHORS</h2>
<p><b>cheatmake</b> was written by David Faure &lt;faure@kde.org&gt;. This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux® system (but may be used by others).</p>
