---
title: "deb-postinst(5)"
name: "deb-postinst"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-postinst/"
description: "deb-postinst – package post-installation maintainer script"
---

<p>deb-postinst – package post-installation maintainer script</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/postinst</code></pre><h2>DESCRIPTION</h2>
<p>A package can perform several post-installation actions via maintainer scripts, by including an executable <i>postinst</i> file in its control archive (i.e. <i>DEBIAN/postinst</i> during package creation).</p>
<p>The script can be called in the following ways:</p>
<dl> 
<dt><i>postinst</i> <b>configure</b> <i>old-version</i></dt> 
<dd>After the package was installed.</dd> 
<dt><i>postinst</i> <b>triggered</b> &quot;<i>trigger-name...</i>&quot;</dt> 
<dd>After the package was triggered. The list of space-separated <i>trigger-name</i>s is passed as the second argument.</dd> 
<dt><i>old-postinst</i> <b>abort-upgrade</b> <i>new-version</i></dt> 
<dd>If <i>prerm</i> fails during <b>upgrade</b> or fails on <b>failed-upgrade</b>.</dd> 
<dt><i>old-postinst</i> <b>abort-remove</b></dt> 
<dd>If <i>prerm</i> fails during <b>remove</b>.</dd> 
<dt><i>postinst</i> <b>abort-deconfigure</b> <b>in-favour</b> <i>new-package</i> <i>new-version</i></dt> 
 
<dt>       [ <b>removing</b> <i>old-package</i> <i>old-version</i> ]</dt> 
<dd>If <i>prerm</i> fails during <b>deconfigure in-favour</b> of a package.</dd> 
<dt><i>postinst</i> <b>abort-remove</b> <b>in-favour</b> <i>new-package</i> <i>new-version</i></dt> 
<dd>If <i>prerm</i> fails during <b>remove in-favour</b> for replacement due to conflict.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
