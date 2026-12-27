---
title: "Dpkg::BuildAPI(3)"
name: "dpkg-buildapi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-buildapi/"
description: "Dpkg::BuildAPI – handle build API versions"
---

<p>Dpkg::BuildAPI – handle build API versions</p> <h2>DESCRIPTION</h2>
<p>The Dpkg::BuildAPI module provides functions to fetch the current dpkg build API level.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$level = get_build_api([$ctrl])</dt> 
<dd>Get the build API level, from the environment variable <b>DPKG_BUILD_API</b>, or if not defined and a $ctrl Dpkg::Control::Info object passed as an argument, from its build dependency fields. If no $ctrl object gets passed the previous value obtained is returned.</dd> 
<dt><b>reset_build_api()</b></dt> 
<dd>Reset the cached build API level.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
