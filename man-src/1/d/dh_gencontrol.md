---

title: "dh_gencontrol(1)"
name: "dh_gencontrol"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_gencontrol/"
description: "dh_gencontrol – generate and install control file"
---

<p>dh_gencontrol – generate and install control file</p> <h2>SYNOPSIS</h2>
<pre><code>dh_gencontrol [debhelper options] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_gencontrol</b> is a debhelper program that is responsible for generating control files, and installing them into the <i>DEBIAN</i> directory with the proper permissions.</p>
<p>This program is merely a wrapper around <b><a href="/docs/linux/man/1-dpkg-gencontrol/">dpkg-gencontrol</a></b>(1), which calls it once for each package being acted on (plus related dbgsym packages), and passes in some additional useful flags.</p>
<p><b>Note</b> that if you use <b>dh_gencontrol</b>, you must also use <b><a href="/docs/linux/man/1-dh_builddeb/">dh_builddeb</a></b>(1) to build the packages. Otherwise, your build may fail to build as <b>dh_gencontrol</b> (via <b><a href="/docs/linux/man/1-dpkg-gencontrol/">dpkg-gencontrol</a></b>(1)) declares which packages are built. As debhelper automatically generates dbgsym packages, it some times adds additional packages, which will be built by <b><a href="/docs/linux/man/1-dh_builddeb/">dh_builddeb</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to <b><a href="/docs/linux/man/1-dpkg-gencontrol/">dpkg-gencontrol</a></b>(1).</dd> 
<dt><b>-u</b><i>params</i>, <b>--dpkg-gencontrol-params=</b><i>params</i></dt> 
<dd>This is another way to pass <i>params</i> to <b><a href="/docs/linux/man/1-dpkg-gencontrol/">dpkg-gencontrol</a></b>(1). It is deprecated; use <b>--</b> instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
