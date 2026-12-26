---

title: "dh_movefiles(1)"
name: "dh_movefiles"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_movefiles/"
description: "dh_movefiles – move files out of debian/tmp into subpackages"
---

<p>dh_movefiles – move files out of debian/tmp into subpackages</p> <h2>SYNOPSIS</h2>
<pre><code>dh_movefiles [debhelper options] [--sourcedir=dir] [-Xitem] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_movefiles</b> is a debhelper program that is responsible for moving files out of <i>debian/tmp</i> or some other directory and into other package build directories. This may be useful if your package has a <i>Makefile</i> that installs everything into <i>debian/tmp</i>, and you need to break that up into subpackages.</p>
<p>Note: <b>dh_install</b> is a much better program, and you are recommended to use it instead of <b>dh_movefiles</b>.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.files</dt> 
<dd>Lists the files to be moved into a package, separated by whitespace. The filenames listed should be relative to <i>debian/tmp/</i>. You can also list directory names, and the whole directory will be moved.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--sourcedir=</b><i>dir</i></dt> 
<dd>Instead of moving files out of <i>debian/tmp</i> (the default), this option makes it move files out of some other directory. Since the entire contents of the sourcedir is moved, specifying something like <b>--sourcedir=/</b> is very unsafe, so to prevent mistakes, the sourcedir must be a relative filename; it cannot begin with a `<b>/</b>'.</dd> 
<dt><b>-Xitem</b>, <b>--exclude=item</b></dt> 
<dd>Exclude files that contain <b>item</b> anywhere in their filename from being installed.</dd> 
<dt><i>file</i> ...</dt> 
<dd>Lists files to move. The filenames listed should be relative to <i>debian/tmp/</i>. You can also list directory names, and the whole directory will be moved. It is an error to list files here unless you use <b>-p</b>, <b>-i</b>, or <b>-a</b> to tell <b>dh_movefiles</b> which subpackage to put them in.</dd>
</dl> <h2>NOTES</h2>
<p>Note that files are always moved out of <i>debian/tmp</i> by default (even if you have instructed debhelper to use a compatibility level higher than one, which does not otherwise use debian/tmp for anything at all). The idea behind this is that the package that is being built can be told to install into <i>debian/tmp</i>, and then files can be moved by <b>dh_movefiles</b> from that directory. Any files or directories that remain are ignored, and get deleted by <b>dh_clean</b> later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
