---

title: "dh_installinfo(1)"
name: "dh_installinfo"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installinfo/"
description: "dh_installinfo – install info files"
---

<p>dh_installinfo – install info files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installinfo [debhelper options] [-A] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installinfo</b> is a debhelper program that is responsible for installing info files into <i>usr/share/info</i> in the package build directory.</p>
<p>From debhelper compatibility level 11 on, <b>dh_install</b> will fall back to looking in <i>debian/tmp</i> for files, if it does not find them in the current directory (or wherever you've told it to look using <b>--sourcedir</b>).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.info</dt> 
<dd>List info files to be installed. <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Install all files specified by command line parameters in ALL packages acted on.</dd> 
<dt><b>--sourcedir=</b><i>dir</i></dt> 
<dd>Look in the specified directory for files to be installed. This option requires compat 11 or later (it is silently ignored in compat 10 or earlier). <p>Note that this is not the same as the <b>--sourcedirectory</b> option used by the <b>dh_auto_</b><i>*</i> commands. You rarely need to use this option, since <b>dh_installinfo</b> automatically looks for files in <i>debian/tmp</i> in debhelper compatibility level 11 and above.</p> </dd> 
<dt><i>file</i> ...</dt> 
<dd>Install these info files into the first package acted on. (Or in all packages if <b>-A</b> is specified).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
