---
title: "cdist-type__apt_default_release(7)"
name: "cdist-type__apt_default_release"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_default_release/"
description: "cdist-type__apt_default_release – Configure the default release for apt"
---

<p>cdist-type__apt_default_release – Configure the default release for apt</p> <h2>DESCRIPTION</h2>
<p>Configure the default release for apt, using the APT::Default-Release configuration value.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>release</b></dt> 
<dd>The value to set APT::Default-Release to. <p>This can contain release name, codename or release version. Examples: 'stable', 'testing', 'unstable', 'stretch', 'buster', '4.0', '5.0*'.</p> </dd>
</dl><h2>OPTIONAL PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre>__apt_default_release --release stretch
</pre>
<h2>AUTHORS</h2>
<p>Matthijs Kooijman &lt;&lt;matthijs--@--stdin.nl&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2017 Matthijs Kooijman. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
