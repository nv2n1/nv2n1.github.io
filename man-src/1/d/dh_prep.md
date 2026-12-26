---

title: "dh_prep(1)"
name: "dh_prep"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_prep/"
description: "dh_prep – perform cleanups in preparation for building a binary package"
---

<p>dh_prep – perform cleanups in preparation for building a binary package</p> <h2>SYNOPSIS</h2>
<pre><code>dh_prep [debhelper options] [-Xitem]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_prep</b> is a debhelper program that performs some file cleanups in preparation for building a binary package. (This is what <b>dh_clean -k</b> used to do.) It removes the package build directories, <i>debian/tmp</i>, and some temp files that are generated when building a binary package.</p>
<p>It is typically run at the top of the <b>binary-arch</b> and <b>binary-indep</b> targets, or at the top of a target such as install that they depend on.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-X</b><i>item</i> <b>--exclude=</b><i>item</i></dt> 
<dd>Exclude files that contain <i>item</i> anywhere in their filename from being deleted, even if they would normally be deleted. You may use this option multiple times to build up a list of things to exclude.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
