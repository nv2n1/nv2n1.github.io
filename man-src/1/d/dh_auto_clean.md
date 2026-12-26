---

title: "dh_auto_clean(1)"
name: "dh_auto_clean"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_auto_clean/"
description: "dh_auto_clean – automatically cleans up after a build"
---

<p>dh_auto_clean – automatically cleans up after a build</p> <h2>SYNOPSIS</h2>
<pre><code>dh_auto_clean [build system options] [debhelper options] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_auto_clean</b> is a debhelper program that tries to automatically clean up after a package build. It does so by running the appropriate command for the build system it detects the package uses. For example, if there's a <i>Makefile</i> and it contains a <b>distclean</b>, <b>realclean</b>, or <b>clean</b> target, then this is done by running <b>make</b> (or <b>MAKE</b>, if the environment variable is set). If there is a <i>setup.py</i> or <i>Build.PL</i>, it is run to clean the package.</p>
<p>This is intended to work for about 90% of packages. If it doesn't work, or tries to use the wrong clean target, you're encouraged to skip using <b>dh_auto_clean</b> at all, and just run <b>make clean</b> manually.</p> <h2>OPTIONS</h2>
<p>See &quot;BUILD SYSTEM OPTIONS&quot; in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) for a list of common build system selection and control options.</p>
<dl> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to the program that is run, after the parameters that <b>dh_auto_clean</b> usually passes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
