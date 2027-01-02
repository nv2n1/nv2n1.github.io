---
title: "cdist-type__dpkg_architecture(7)"
name: "cdist-type__dpkg_architecture"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__dpkg_architecture/"
description: "cdist-type__dpkg_architecture – Handles foreign architectures on debian-like systems managed by dpkg"
---

<p>cdist-type__dpkg_architecture – Handles foreign architectures on debian-like systems managed by <i>dpkg</i></p> <h2>DESCRIPTION</h2>
<p>This type handles foreign architectures on systems managed by <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1). The object id is the name of the architecture accepted by <i>dpkg</i>, which should be added or removed.</p>
<p>If the architecture is not setup on the system, it adds a new architecture as a new foreign architecture in <i>dpkg</i>. Then, it updates the apt package index to make packages from the new architecture available.</p>
<p>If the architecture should be removed, it will remove it if it is not the base architecture on where the system was installed on. Before it, it will purge every package based on the &quot;to be removed&quot; architecture via <i>apt</i> to be able to remove the selected architecture.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd><b>present</b> or <b>absent</b>. Defaults to <b>present</b>.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>added</b></dt> 
<dd>Added the specified architecture</dd> 
<dt><b>removed</b></dt> 
<dd>Removed the specified architecture</dd>
</dl><h2>ABORTS</h2>
<p>Aborts in the following cases:</p>
<p>If <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) is not available. It will abort with a proper error message.</p>
<p>If the architecture is the same as the base architecture the system is build upon it (returned by <b>dpkg --print-architecture</b>) and it should be removed.</p>
<p>It will fail if it can not execute <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8). It is assumed that it is already installed.</p> <h2>EXAMPLES</h2> 
<pre># add i386 (32 bit) architecture
__dpkg_architecture i386
# remove it again :)
__dpkg_architecture i386 --state absent
</pre>
<h2>SEE ALSO</h2>
<p>Multiarch on Debian systems &lt;https://wiki.debian.org/Multiarch&gt;</p>
<p>How to setup multiarch on Debian &lt;https://wiki.debian.org/Multiarch/HOWTO&gt;</p>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) <b>cdist-type__package_dpkg</b>(7) <b>cdist-type__package_apt</b>(7)</p>
<p>Useful commands:</p> 
<pre># base architecture installed on this system
dpkg --print-architecture
# extra architectures added
dpkg --print-foreign-architectures
</pre>
<h2>AUTHORS</h2>
<p>Matthias Stecher &lt;matthiasstecher at gmx.de&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Matthias Stecher. You can redistribute it and/or modify it under the terms of the GNU General Public License as ublished by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
