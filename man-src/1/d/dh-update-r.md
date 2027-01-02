---
title: "dh-update-R(1)"
name: "dh-update-r"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh-update-r/"
description: "dh-update-R – Updates d/control for a debian R package"
---

<p>dh-update-R – Updates d/control for a debian R package</p> <h2>SYNOPSIS</h2>
<p>dh-update-R [options]</p><pre><code> Options:
    --help
    --desc Update the package description</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print this help message.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>dh-update-R</b> should be run from the root of an unpacked R tarball (ie, the directory containing DESCRIPTION), where there is already a debian/ directory. This tools attempts to update files in debian/ after a new upstream version has been imported.</p>
