---

title: "dh_installmime(1)"
name: "dh_installmime"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installmime/"
description: "dh_installmime – install mime files into package build directories"
---

<p>dh_installmime – install mime files into package build directories</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installmime [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installmime</b> is a debhelper program that is responsible for installing mime files into package build directories.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.mime</dt> 
<dd>Installed into usr/lib/mime/packages/<i>package</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.sharedmimeinfo</dt> 
<dd>Installed into /usr/share/mime/packages/<i>package</i>.xml in the package build directory.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joeyh@debian.org&gt;</p>
