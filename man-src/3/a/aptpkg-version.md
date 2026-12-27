---
title: "AptPkg::Version(3)"
name: "aptpkg-version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-version/"
description: "AptPkg::Version – APT package versioning class"
---

<p>AptPkg::Version – APT package versioning class</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::Version;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::Version module provides an interface to <b>APT</b>'s package version handling.</p> <h3>AptPkg::Version</h3>
<p>The AptPkg::Version package implements the <b>APT</b> pkgVersioningSystem class.</p>
<p>An instance of the AptPkg::Version class may be fetched using the &quot;versioning&quot; method from an AptPkg::System object.</p>
<p>The following methods are implemented:</p>
<dl> 
<dt>label</dt> 
<dd>Return the description of the versioning system, for example:  <pre>    Standard .deb
    </pre> <p>for Debian systems.</p> </dd> 
<dt>compare(<i>A</i>, <i>B</i>)</dt> 
<dd>Compare package version <i>A</i> with <i>B</i>, returning a negative value if <i>A</i> is an earlier version than <i>B</i>, zero if the same or a positive value if <i>A</i> is later.</dd> 
<dt>rel_compare(<i>A</i>, <i>B</i>)</dt> 
<dd>Compare distribution release numbers.</dd> 
<dt>check_dep(<i>PKG</i>, <i>OP</i>, <i>DEP</i>)</dt> 
<dd>Check that the package version <i>PKG</i> satisfies the relation <i>OP</i> to the dependency version <i>DEP</i>. <p>The relation <i>OP</i> is specified in the Debian syntax regardless of the versioning system:</p>  <pre>    &lt;&lt;  strictly earlier
    &lt;=  earlier or equal
    =   exactly equal
    &gt;=  later or equal
    &gt;&gt;  strictly later
    </pre> </dd> 
<dt>upstream(<i>VER</i>)</dt> 
<dd>Return the upstream component of the given version string.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>AptPkg::Config</b>(3pm), <b>AptPkg::System</b>(3pm), <b>AptPkg</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
