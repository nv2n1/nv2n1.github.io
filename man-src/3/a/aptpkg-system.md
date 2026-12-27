---
title: "AptPkg::System(3)"
name: "aptpkg-system"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aptpkg-system/"
description: "AptPkg::System – APT system abstraction class"
---

<p>AptPkg::System – APT system abstraction class</p> <h2>SYNOPSIS</h2>
<pre><code>use AptPkg::System;</code></pre><h2>DESCRIPTION</h2>
<p>The AptPkg::System module provides an interface to <b>APT</b>'s system abstraction mechanism.</p> <h3>AptPkg::System</h3>
<p>The AptPkg::System package implements the <b>APT</b> pkgSystem class.</p>
<p>An instance of the AptPkg::System class appropriate for the particular back-end packaging system (deb, rpm, etc.) may be fetched using the system method from AptPkg::Config.</p>
<p>A global instance of the libapt-pkg _system instance is provided as $AptPkg::System::_system, and may be imported.</p>
<p>The following methods are implemented:</p>
<dl> 
<dt>label</dt> 
<dd>Return the description of the packaging system, for example:  <pre>    Debian dpkg interface
    </pre> <p>for Debian systems.</p> </dd> 
<dt>lock</dt> 
<dd>Lock the packaging system.</dd> 
<dt>unlock(<i>QUIET</i>)</dt> 
<dd>Unlock the packaging system, ignoring errors if <i>QUIET</i> is non-zero.</dd> 
<dt>versioning</dt> 
<dd>Return an instance of the AptPkg::Version class for this system.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>AptPkg::Config</b>(3pm), <b>AptPkg::Version</b>(3pm), <b>AptPkg</b>(3pm).</p> <h2>AUTHOR</h2>
<p>Brendan O'Dea &lt;bod@debian.org&gt;</p>
