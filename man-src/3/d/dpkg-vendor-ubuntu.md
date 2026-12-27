---
title: "Dpkg::Vendor::Ubuntu(3)"
name: "dpkg-vendor-ubuntu"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-vendor-ubuntu/"
description: "Dpkg::Vendor::Ubuntu – Ubuntu vendor class"
---

<p>Dpkg::Vendor::Ubuntu – Ubuntu vendor class</p> <h2>DESCRIPTION</h2>
<p>This vendor class customizes the behavior of dpkg scripts for Ubuntu specific behavior and policies.</p>
<p><b>Note</b>: This is a private module, its API can change at any time.</p> <h2>PUBLIC FUNCTIONS</h2>
<dl> 
<dt>$bugs = Dpkg::Vendor::Ubuntu::find_launchpad_closes($changes)</dt> 
<dd>Takes one string as argument and finds &quot;LP: #123456, #654321&quot; statements, which are references to bugs on Launchpad. Returns all closed bug numbers in an array reference.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a semi-private module. Only documented functions are public.</p>
