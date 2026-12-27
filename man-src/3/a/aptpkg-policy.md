---
title: "AptPkg::Policy(3)"
name: "aptpkg-policy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-policy/"
description: "AptPkg::Policy – APT package version policy class"
---

<p>AptPkg::Policy – APT package version policy class</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::Policy;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::Policy module provides an interface to <b>APT</b>'s package version policy.</p> <h3>AptPkg::Policy</h3>
<p>The AptPkg::Policy package implements the <b>APT</b> pkgPolicy class.</p>
<p>An instance of the AptPkg::Policy class may be fetched using the &quot;policy&quot; method from an AptPkg::Cache object.</p>
<p>The following methods are implemented:</p>
<dl> 
<dt>priority(<i>VER</i>|<i>FILE</i>)</dt> 
<dd>Return the pin priority for the given <i>VER</i> (AptPkg::Cache::Version) or <i>FILE</i> (AptPkg::Cache::PkgFile) object.</dd> 
<dt>candidate(<i>PKG</i>)</dt> 
<dd>Returns the installation candidate version for <i>PKG</i>. Returns an AptPkg::Cache::Version object.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>AptPkg::Cache</b>(3pm), <b>AptPkg</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
