---

title: "dh_installppp(1)"
name: "dh_installppp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installppp/"
description: "dh_installppp – install ppp ip-up and ip-down files"
---

<p>dh_installppp – install ppp ip-up and ip-down files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installppp [debhelper options] [--name=name]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installppp</b> is a debhelper program that is responsible for installing ppp ip-up and ip-down scripts into package build directories.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.ppp.ip-up</dt> 
<dd>Installed into etc/ppp/ip-up.d/<i>package</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.ppp.ip-down</dt> 
<dd>Installed into etc/ppp/ip-down.d/<i>package</i> in the package build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Look for files named <i>debian/package.name.ppp.ip-*</i> and install them as <i>etc/ppp/ip-*/name</i>, instead of using the usual files and installing them as the package name.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
