---

title: "dh_installpam(1)"
name: "dh_installpam"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installpam/"
description: "dh_installpam – install pam support files"
---

<p>dh_installpam – install pam support files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installpam [debhelper options] [--name=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installpam</b> is a debhelper program that is responsible for installing files used by PAM into package build directories.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.pam</dt> 
<dd>Installed into <i>etc/pam.d/package</i> in the package build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Look for files named debian/<i>package</i>.<i>name</i>.pam and install them as <i>etc/pam.d/name</i>, instead of using the usual files and installing them using the package name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
