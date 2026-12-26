---

title: "dh_md5sums(1)"
name: "dh_md5sums"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_md5sums/"
description: "dh_md5sums – generate DEBIAN/md5sums file"
---

<p>dh_md5sums – generate DEBIAN/md5sums file</p> <h2>SYNOPSIS</h2>
<pre><code>dh_md5sums [debhelper options] [-x] [-Xitem] [--include-conffiles]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_md5sums</b> is a debhelper program that is responsible for generating a <i>DEBIAN/md5sums</i> file, which lists the md5sums of each file in the package. These files are used by <b>dpkg --verify</b> or the <b>debsums</b>(1) program.</p>
<p>All files in <i>DEBIAN/</i> are omitted from the <i>md5sums</i> file, as are all conffiles (unless you use the <b>--include-conffiles</b> switch).</p>
<p>The md5sums file is installed with proper permissions and ownerships.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i>, <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being listed in the md5sums file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
