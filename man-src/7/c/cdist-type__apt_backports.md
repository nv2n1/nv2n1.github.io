---
title: "cdist-type__apt_backports(7)"
name: "cdist-type__apt_backports"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_backports/"
description: "cdist-type__apt_backports – Install backports"
---

<p>cdist-type__apt_backports – Install backports</p> <h2>DESCRIPTION</h2>
<p>This singleton type installs backports for the current OS release. It aborts if backports are not supported for the specified OS or no version codename could be fetched (like Debian unstable).</p>
<p>The package index will be automatically updated if required.</p>
<p>It supports backports from following OSes:</p> <ul> <li>Debian</li> <li>Devuan</li> <li>Ubuntu</li>
</ul><h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Represents the state of the backports repository. <b>present</b> or <b>absent</b>, defaults to <b>present</b>. <p>Will be directly passed to <b>cdist-type__apt_source</b>(7).</p> </dd> 
<dt><b>mirror</b></dt> 
<dd>The mirror to fetch the backports from. Will defaults to the generic mirror of the current OS. <p>Will be directly passed to <b>cdist-type__apt_source</b>(7).</p> </dd>
</dl><h2>BOOLEAN PARAMETERS</h2>
<p>None.</p> <h2>MESSAGES</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># setup the backports
__apt_backports
__apt_backports --state absent
__apt_backports --state present --mirror &quot;http://ftp.de.debian.org/debian/&quot;
# install a backports package
# currently for the buster release backports
require=&quot;__apt_backports&quot; __package_apt wireguard \
     --target-release buster-backports
</pre>
<h2>ABORTS</h2>
<p>Aborts if the detected os is not Debian.</p>
<p>Aborts if no distribuition codename could be detected. This is common for the unstable distribution, but there is no backports repository for it already.</p> <h2>CAVEATS</h2>
<p>For Ubuntu, it setup all componenents for the backports repository: <b>main</b>, <b>restricted</b>, <b>universe</b> and <b>multiverse</b>. The user may not want to install proprietary packages, which will only be installed if the user explicitly uses the backports target-release. The user may change this behavior to install backports packages without the need of explicitly select it.</p> <h2>SEE ALSO</h2>
<p>Official Debian Backports site &lt;https://backports.debian.org/&gt;</p>
<p><b>cdist-type__apt_source</b>(7)</p> <h2>AUTHORS</h2>
<p>Matthias Stecher &lt;matthiasstecher at gmx.de&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Matthias Stecher. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
