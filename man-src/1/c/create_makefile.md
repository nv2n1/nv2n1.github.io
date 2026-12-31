---

title: "create_makefile(1)"
name: "create_makefile"
section: "1"
letter: "c"
url: "/docs/linux/man/1-create_makefile/"
description: "create_makefile – Creates Makefile.in and Makefile from a Makefile.am"
---

<p>create_makefile – Creates Makefile.in and Makefile from a Makefile.am</p> <h2>SYNOPSIS</h2>
<pre><code>create_makefile [relativepath/Makefile] [relativepath]</code></pre><h2>DESCRIPTION</h2>
<p><b>create_makefile</b> creates the Makefile.in and Makefile in a subdirectory containing a Makefile.am. This script saves time compared to re-running configure completely</p>
<p>Note that you must supply the path to the desired Makefile Makefile.am (though the final /Makefile may be omitted).</p>
<p>This script may be run from the toplevel directory (the one containing configure) or from one of it's subdirectories.</p>
<p>If the source directory is different from the build directory (see the environment variables below), it will be assumed that the Makefile.am and Makefile.in belong beneath the source directory and that the Makefile belongs beneath the build directory.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>ENVIRONMENT</h2>
<p>One of the following variables (but not both) should be set if the source directory is different from the build directory. If the build directory is simply a subdirectory of the source directory, the simpler variable <b>OBJ_SUBDIR</b> should be used.</p>
<p><b>OBJ_SUBJDIR</b></p>
<p>Indicates that the build directory is in the given subdirectory of the source directory. For instance, if the source directory is kdesdk and the build directory is kdesdk/obj-i386-linux, then <b>OBJ_SUBDIR</b> should be set to <i>obj-i386-linux</i>.</p>
<p><b>OBJ_REPLACEMENT</b></p>
<p>A <b>sed</b> expression that is used to transform the source directory into the build directory. For instance, if the source directory is ~/src/kdesdk and the build directory is ~/src/kdesdk-obj, then <b>OBJ_REPLACEMENT</b> should be set to <i>s#kdesdk#kdesdk-obj#</i>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-create_makefiles/">create_makefiles</a>(1)</p> <h2>AUTHORS</h2>
<p>create_makefile was written by David Faure &lt;faure@kde.org&gt; and others. This manual page was prepared by Ben Burton &lt;bab@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
