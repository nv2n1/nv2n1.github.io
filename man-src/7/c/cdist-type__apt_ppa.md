---
title: "cdist-type__apt_ppa(7)"
name: "cdist-type__apt_ppa"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_ppa/"
description: "cdist-type__apt_ppa – Manage ppa repositories"
---

<p>cdist-type__apt_ppa – Manage ppa repositories</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows manage ubuntu ppa repositories.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>The state the ppa should be in, either 'present' or 'absent'. Defaults to 'present'</dd>
</dl><h2>OPTIONAL PARAMETERS</h2>
<p>None.</p> <h2>EXAMPLES</h2> 
<pre># Enable a ppa repository
__apt_ppa ppa:sans-intern/missing-bits
# same as
__apt_ppa ppa:sans-intern/missing-bits --state present
# Disable a ppa repository
__apt_ppa ppa:sans-intern/missing-bits --state absent
</pre>
<h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2011-2014 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
