---

title: "dh_auto_configure(1)"
name: "dh_auto_configure"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_auto_configure/"
description: "dh_auto_configure – automatically configure a package prior to building"
---

<p>dh_auto_configure – automatically configure a package prior to building</p> <h2>SYNOPSIS</h2>
<pre><code>dh_auto_configure [build system options] [debhelper options] [-- params]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_auto_configure</b> is a debhelper program that tries to automatically configure a package prior to building. It does so by running the appropriate command for the build system it detects the package uses. For example, it looks for and runs a <i>./configure</i> script, <i>Makefile.PL</i>, <i>Build.PL</i>, or <i>cmake</i>. A standard set of parameters is determined and passed to the program that is run. Some build systems, such as make, do not need a configure step; for these <b>dh_auto_configure</b> will exit without doing anything.</p>
<p>This is intended to work for about 90% of packages. If it doesn't work, you're encouraged to skip using <b>dh_auto_configure</b> at all, and just run <i>./configure</i> or its equivalent manually.</p> <h2>OPTIONS</h2>
<p>See &quot;BUILD SYSTEM OPTIONS&quot; in <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7) for a list of common build system selection and control options.</p>
<dl> 
<dt><b>--</b> <i>params</i></dt> 
<dd>Pass <i>params</i> to the program that is run, after the parameters that <b>dh_auto_configure</b> usually passes. For example:  <pre>  dh_auto_configure -- --with-foo --enable-bar
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
