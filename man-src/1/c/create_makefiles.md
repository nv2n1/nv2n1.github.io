---

title: "create_makefiles(1)"
name: "create_makefiles"
section: "1"
letter: "c"
url: "/docs/linux/man/1-create_makefiles/"
description: "create_makefiles – Recreates all Makefiles beneath a directory"
---

<p>create_makefiles – Recreates all Makefiles beneath a directory</p> <h2>SYNOPSIS</h2>
<pre><code>create_makefiles [dir]</code></pre><h2>DESCRIPTION</h2>
<p><b>create_makefiles</b> recreates all Makefiles in <i>dir</i> and its (recursed) subdirectories from the corresponding Makefile.am templates.</p>
<p>This script must be run from the toplevel directory (the one containing configure). This script saves time compared to re-running configure completely.</p>
<p>If the source directory is different from the build directory (see the environment variables below), it will be assumed that each Makefile.am and Makefile.in belongs beneath the source directory and that each Makefile belongs beneath the build directory.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>ENVIRONMENT</h2>
<p>One of the following variables (but not both) should be set if the source directory is different from the build directory. If the build directory is simply a subdirectory of the source directory, the simpler variable <b>OBJ_SUBDIR</b> should be used.</p>
<p><b>OBJ_SUBJDIR</b></p>
<p>Indicates that the build directory is in the given subdirectory of the source directory. For instance, if the source directory is kdesdk and the build directory is kdesdk/obj-i386-linux, then <b>OBJ_SUBDIR</b> should be set to <i>obj-i386-linux</i>.</p>
<p><b>OBJ_REPLACEMENT</b></p>
<p>A <b>sed</b> expression that is used to transform the source directory into the build directory. For instance, if the source directory is kdesdk/obj-i386-linux, then <b>OBJ_REPLACEMENT</b> should be set to <i>s#kdesdk#kdesdk-obj#</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-create_makefile/">create_makefile</a>(1) make(2)</p> <h2>AUTHORS</h2>
<p><b>create_makefiles</b> was written by David Faure &lt;faure@kde.org&gt;.</p>
<p>This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
