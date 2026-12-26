---
title: "deb-postrm(5)"
name: "deb-postrm"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-postrm/"
description: "deb-postrm – package post-removal maintainer script"
---

<p>deb-postrm – package post-removal maintainer script</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/postrm</code></pre><h2>DESCRIPTION</h2>
<p>A package can perform several post-removal actions via maintainer scripts, by including an executable <i>postrm</i> file in its control archive (i.e. <i>DEBIAN/postrm</i> during package creation).</p>
<p>The script can be called in the following ways:</p>
<dl> 
<dt><i>postrm</i> <b>remove</b></dt> 
<dd>After the package was removed.</dd> 
<dt><i>postrm</i> <b>purge</b></dt> 
<dd>After the package was purged.</dd> 
<dt><i>old-postrm</i> <b>upgrade</b> <i>new-version</i></dt> 
<dd>After the package was upgraded.</dd> 
<dt><i>new-postrm</i> <b>failed-upgrade</b> <i>old-version</i> <i>new-version</i></dt> 
<dd>If the above <b>upgrade</b> call fails. <p>The <i>new-version</i> is passed only since dpkg 1.18.5.</p> </dd> 
<dt><i>postrm</i> <b>disappear</b> <i>overwriter-package</i> <i>overwriter-version</i></dt> 
<dd>After all of the packages files have been replaced.</dd> 
<dt><i>new-postrm</i> <b>abort-install</b></dt> 
<dd>If <i>preinst</i> fails during <b>install</b>.</dd> 
<dt><i>new-postrm</i> <b>abort-install</b> <i>old-version</i> <i>new-version</i></dt> 
<dd>If <i>preinst</i> fails during <b>install</b> for an upgrade of a removed package. <p>The <i>new-version</i> is passed only since dpkg 1.18.5.</p> </dd> 
<dt><i>new-postrm</i> <b>abort-upgrade</b> <i>old-version</i> <i>new-version</i></dt> 
<dd>If <i>preinst</i> fails during <b>upgrade</b>. <p>The <i>new-version</i> is passed only since dpkg 1.18.5.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
