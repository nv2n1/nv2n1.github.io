---
title: "Dpkg::BuildInfo(3)"
name: "dpkg-buildinfo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildinfo/"
description: "Dpkg::BuildInfo – handle build information"
---

<p>Dpkg::BuildInfo – handle build information</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::BuildInfo module provides functions to handle the build information.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>@envvars = <b>get_build_env_allowed()</b></dt> 
<dd>Get an array with the allowed list of environment variables that can affect the build, but are still not privacy revealing.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.00 (dpkg 1.21.14)</h3>
<p>Mark the module as public.</p>
