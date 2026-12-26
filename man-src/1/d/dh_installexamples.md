---

title: "dh_installexamples(1)"
name: "dh_installexamples"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installexamples/"
description: "dh_installexamples – install example files into package build directories"
---

<p>dh_installexamples – install example files into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installexamples [debhelper options] [-A] [-Xitem] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installexamples</b> is a debhelper program that is responsible for installing examples into <i>usr/share/doc/package/examples</i> in package build directories.</p>
<p>From debhelper compatibility level 11 on, <b>dh_install</b> will fall back to looking in <i>debian/tmp</i> for files, if it does not find them in the current directory (or wherever you've told it to look using <b>--sourcedir</b>).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.examples</dt> 
<dd>Lists example files or directories to be installed. <p>If upstream provides an <i>examples</i> directory, you will often want to use <b>examples/*</b> rather than <b>examples</b> in this file. The latter would create <i>/usr/share/doc/package/examples/examples</i>, which is rarely what you want.</p> <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>Install any files specified by command line parameters in ALL packages acted on.</dd> 
<dt><b>--sourcedir=</b><i>dir</i></dt> 
<dd>Look in the specified directory for files to be installed. This option requires compat 11 or later (it is silently ignored in compat 10 or earlier). <p>Note that this is not the same as the <b>--sourcedirectory</b> option used by the <b>dh_auto_</b><i>*</i> commands. You rarely need to use this option, since <b>dh_installexamples</b> automatically looks for files in <i>debian/tmp</i> in debhelper compatibility level 11 and above.</p> </dd> 
<dt><b>--doc-main-package=</b><i>main-package</i></dt> 
<dd>Set the main package for a documentation package. This is used to install the documentation of the documentation package in <i>/usr/share/doc/main-package</i> as recommended by the Debian policy manual 3.9.7 in §12.3. <p>In compat 11 (or later), this option is only useful if debhelper's auto-detection of the main package is wrong. The option can also be used to silence a warning from debhelper when the auto-detection fails but the default happens to be correct.</p> <p>This option cannot be used when <b>dh_installexamples</b> is instructed to act on multiple packages. If you need this option, you will generally need to combine it with <b>-p</b> to ensure exactly one package is acted on.</p> <p>The <b>X-Doc-Main-Package</b> field can be used instead since <b>debhelper/13.28</b>. It has similar semantics but does not require command line options.</p> </dd> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being installed.</dd> 
<dt><i>file</i> ...</dt> 
<dd>Install these files (or directories) as examples into the first package acted on. (Or into all packages if <b>-A</b> is specified.)</dd>
</dl> <h2>NOTES</h2>
<p>Note that <b>dh_installexamples</b> will happily copy entire directory hierarchies if you ask it to (similar to <b>cp -a</b>). If it is asked to install a directory, it will install the complete contents of the directory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
