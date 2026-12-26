---

title: "dh_installdirs(1)"
name: "dh_installdirs"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installdirs/"
description: "dh_installdirs – create subdirectories in package build directories"
---

<p>dh_installdirs – create subdirectories in package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installdirs [debhelper options] [-A] [--sourcedir=dir] [--create-in-sourcedir] [dir ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installdirs</b> is a debhelper program that is responsible for creating subdirectories in package build directories.</p>
<p>Many packages can get away with omitting the call to <b>dh_installdirs</b> completely. Notably, other <b>dh_*</b> commands are expected to create directories as needed.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.dirs</dt> 
<dd>Lists directories to be created in <i>package</i>. <p>Generally, there is no need to list directories created by the upstream build system or directories needed by other <b>debhelper</b> commands.</p> <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Create any directories specified by command line parameters in ALL packages acted on, not just the first.</dd> 
<dt><b>--create-in-sourcedir</b>, <b>--no-create-in-sourcedir</b></dt> 
<dd>Whether to create the specified directories in the source directory (usually <i>debian/tmp</i>) <i>in addition to</i> in the package build directory (usually <i>debian/package</i>). <p>The default is <b>--no-create-in-sourcedir</b>.</p> </dd> 
<dt><b>--sourcedir=</b><i>dir</i></dt> 
<dd>Consider <i>dir</i> the source directory for the packages acted on instead of the default (which is usually <i>debian/tmp</i>). <p>Please note that this option is dependent on the <b>--create-in-sourcedir</b> option (when <b>--no-create-in-sourcedir</b> is in effect, this option does nothing in <b>dh_installdirs</b>).</p> </dd> 
<dt><i>dir</i> ...</dt> 
<dd>Create these directories in the package build directory of the first package acted on. (Or in all packages if <b>-A</b> is specified.)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
