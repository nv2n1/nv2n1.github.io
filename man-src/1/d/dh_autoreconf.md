---

title: "dh_autoreconf(1)"
name: "dh_autoreconf"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_autoreconf/"
description: "dh_autoreconf – Call autoreconf -f -i and keep track of the changed files."
---

<p>dh_autoreconf – Call autoreconf -f -i and keep track of the changed files.</p> <h2>SYNOPSIS</h2>
<pre><code>dh_autoreconf [debhelper options] [-Xitem] [--mode=mode] [program -- params]</code></pre><h2>DESCRIPTION</h2>
<p>The dh_autoreconf and dh_autoreconf_clean commands are usually invoked non-interactively as described in <b><a href="/docs/linux/man/7-dh-autoreconf/">dh-autoreconf</a></b>(7).</p>
<p>The <b>dh_autoreconf</b> command is invoked before a package build. It lets <i>program</i> prepare the source tree, tracking created or modified files.</p>
<p>The <b>dh_autoreconf_clean</b> command is invoked later, when cleaning a source tree, usually after a build. It removes all files previously created or modified by <i>program</i>.</p>
<p>By default, <i>program</i> is <b>autoreconf --force --install -verbose</b>, without the verbose option if the <b>terse</b> build option is active, or <b>xdt-autogen</b> when <b>configure.ac</b> contains <b>XDT_</b> macros.</p>
<p>Please note that dh_autoreconf can only be run once. Thus, if you need to run multiple commands, use a script or similar. An example is given in <b><a href="/docs/linux/man/7-dh-autoreconf/">dh-autoreconf</a></b>(7).</p> <h2>FILES</h2>
<dl> 
<dt>debian/autoreconf</dt> 
<dd>This file can contain a list of directories. If present, dh_autoreconf will only scan the given directories for changes. If no special command is given to dh_autoreconf, it will also forward the directory list to autoreconf which causes it to be run only on those sub directories.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i> <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain &quot;item&quot; anywhere in their filename from being checked for changes. This means that those files won't be deleted by &quot;dh_autoreconf_clean&quot; even if there are changes. You may use this option multiple times to build up a list of things to exclude. <p>Starting with version 3, the directories of common version control systems such as cvs, git, hg, svn, and bzr are excluded automatically.</p> </dd> 
<dt><b>--mode=</b><i>mode</i></dt> 
<dd>Change the way in which modifications to files are detected. The default mode is <i>md5</i> for using MD5 checksums, but there is also <i>timesize</i> for using the time of the last modification and the file size.</dd> 
<dt><b>--as-needed</b></dt> 
<dd>Enable support for -Wl,--as-needed in all ltmain.sh files identical to the one of the libtool package. This only works in the MD5 mode (the default one). The changes are reverted in dh_autoreconf_clean. You should not prevent LIBTOOLIZE from running with this, as it only works correctly with libtoolize running. <p>Since libtool 2.6.0, ltmain.sh supports -Wl,--as-needed by itself and this option does nothing. It is only kept for backwards compatibility and may be removed in a future release.</p> </dd> 
<dt><b>-D</b><i>dir</i> <b>--sourcedirectory</b>=<i>dir</i></dt> 
<dd>Run everything in the source directory. Supported only in debhelper compat level 10 for backwards compatibility.</dd> 
<dt><i>program</i> <b>--</b> <i>params</i></dt> 
<dd>Run the program given by <i>program</i> with the arguments given by <i>params</i> instead of autoreconf -f -i. If you need to run multiple commands, put them in a script and pass the script instead (or add a target to debian/rules). <p>An upstream script named <b>bootstrap</b> is usually a good candidate.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>For each tool executed by <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), one can export a variable with the uppercase name of the tool to the specific program which shall be run, including <b>true</b> to prevent the tool in question from being run. The following example shows the beginning of a debian/rules for a package where automake 1.11 shall be run instead of the default automake version and libtoolize shall not be run:</p>

<pre>    #!/usr/bin/make -f
    export AUTOMAKE = automake-1.11
    export LIBTOOLIZE = true
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh_autoreconf_clean/">dh_autoreconf_clean</a></b>(1), <b><a href="/docs/linux/man/7-dh-autoreconf/">dh-autoreconf</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Julian Andres Klode &lt;jak@debian.org&gt;</p>
