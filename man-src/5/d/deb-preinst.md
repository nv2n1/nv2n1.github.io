---
title: "deb-preinst(5)"
name: "deb-preinst"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-preinst/"
description: "deb-preinst – package pre-installation maintainer script"
---

<p>deb-preinst – package pre-installation maintainer script</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/preinst</code></pre><h2>DESCRIPTION</h2>
<p>A package can perform several pre-installation actions via maintainer scripts, by including an executable <i>preinst</i> file in its control archive (i.e. <i>DEBIAN/preinst</i> during package creation).</p>
<p>The script can be called in the following ways:</p>
<dl> 
<dt><i>new-preinst</i> <b>install</b></dt> 
<dd>Before the package is installed.</dd> 
<dt><i>new-preinst</i> <b>install</b> <i>old-version</i> <i>new-version</i></dt> 
<dd>Before a removed package is upgraded. <p>The <i>new-version</i> is passed only since dpkg 1.18.5.</p> </dd> 
<dt><i>new-preinst</i> <b>upgrade</b> <i>old-version</i> <i>new-version</i></dt> 
<dd>Before the package is upgraded. <p>The <i>new-version</i> is passed only since dpkg 1.18.5.</p> </dd> 
<dt><i>old-preinst</i> <b>abort-upgrade</b> <i>new-version</i></dt> 
<dd>If <i>postrm</i> fails during upgrade or fails on failed upgrade.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
