---
title: "cdist-type__install_coreos(7)"
name: "cdist-type__install_coreos"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__install_coreos/"
description: "cdist-type__install_coreos – Install CoreOS"
---

<p>cdist-type__install_coreos – Install CoreOS</p> <h2>DESCRIPTION</h2>
<p>This type installs CoreOS to a given device using coreos-install &lt;https://raw.githubusercontent.com/coreos/init/master/bin/coreos-install&gt;, which is present in CoreOS ISO by default.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>device</b></dt> 
<dd>A device CoreOS will be installed to.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>ignition</b></dt> 
<dd>Path to ignition config.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__install_coreos \
    --device /dev/sda \
    --ignition ignition.json
</pre>
<h2>AUTHORS</h2>
<p>Ľubomír Kučera &lt;lubomir.kucera.jr at gmail.com&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2018 Ľubomír Kučera. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
