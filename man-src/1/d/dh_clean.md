---

title: "dh_clean(1)"
name: "dh_clean"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_clean/"
description: "dh_clean – clean up package build directories"
---

<p>dh_clean – clean up package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_clean [debhelper options] [-k] [-d] [-Xitem] [path ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_clean</b> is a debhelper program that is responsible for cleaning up. It should be the last step of the <b>clean</b> target and other debhelper commands generally assume that <b>dh_clean</b> will clean up after them.</p>
<p>It removes the package build directories, and removes some other files including <i>debian/files</i>, and any detritus left behind by other debhelper commands. It also removes common files and directories that should not appear in a Debian diff: <br/> #*# *~ DEADJOE *.orig *.rej *.SUMS __pycache__ TAGS .deps/* *.P *-stamp</p>
<p>It does not run &quot;make clean&quot; to clean up after the build process. Use <b><a href="/docs/linux/man/1-dh_auto_clean/">dh_auto_clean</a></b>(1) to do things like that.</p> <h2>FILES</h2>
<dl> 
<dt><i>debian/clean</i></dt> 
<dd>Can list other paths to be removed. <p>Note that directories listed in this file <b>must</b> end with a trailing slash. Any content in these directories will be removed as well.</p> <p>Supports substitution variables in compat 13 and later as documented in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7).</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>This is deprecated, use <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) instead. <p>The option is removed in compat 12.</p> </dd> 
<dt><b>-d</b>, <b>--dirs-only</b></dt> 
<dd>Only clean the package build directories, do not clean up any other files at all.</dd> 
<dt><b>-X</b><i>item</i> <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being deleted, even if they would normally be deleted. You may use this option multiple times to build up a list of things to exclude.</dd> 
<dt><i>path</i> ...</dt> 
<dd>Delete these <i>path</i>s too. <p>Note that directories passed as arguments <b>must</b> end with a trailing slash. Any content in these directories will be removed as well.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
