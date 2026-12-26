---
title: "deb-prerm(5)"
name: "deb-prerm"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-prerm/"
description: "deb-prerm – package pre-removal maintainer script"
---

<p>deb-prerm – package pre-removal maintainer script</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/prerm</code></pre><h2>DESCRIPTION</h2>
<p>A package can perform several pre-removal actions via maintainer scripts, by including an executable <i>prerm</i> file in its control archive (i.e. <i>DEBIAN/prerm</i> during package creation).</p>
<p>The script can be called in the following ways:</p>
<dl> 
<dt><i>prerm</i> <b>remove</b></dt> 
<dd>Before the package is removed.</dd> 
<dt><i>old-prerm</i> <b>upgrade</b> <i>new-version</i></dt> 
<dd>Before an upgrade.</dd> 
<dt><i>new-prerm</i> <b>failed-upgrade</b> <i>old-version</i> <i>new-version</i></dt> 
<dd>If the above <b>upgrade</b> fails. <p>The <i>new-version</i> is passed only since dpkg 1.18.5.</p> </dd> 
<dt><i>prerm</i> <b>deconfigure</b> <b>in-favour</b> <i>new-package</i> <i>new-version</i></dt> 
 
<dt>    [ <b>removing</b> <i>old-package</i> <i>old-version</i> ]</dt> 
<dd>Before package is deconfigured while dependency is replaced due to conflict.</dd> 
<dt><i>prerm</i> <b>remove</b> <b>in-favour</b> <i>new-package</i> <i>new-version</i></dt> 
<dd>Before the package is replaced due to conflict.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1).</p>
