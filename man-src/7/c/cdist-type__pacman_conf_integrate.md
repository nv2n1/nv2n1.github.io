---
title: "cdist-type__pacman_conf_integrate(7)"
name: "cdist-type__pacman_conf_integrate"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__pacman_conf_integrate/"
description: "cdist-type__pacman_conf_integrate – Integrate default pacman.conf to cdist conform and vice versa"
---

<p>cdist-type__pacman_conf_integrate – Integrate default pacman.conf to cdist conform and vice versa</p> <h2>DESCRIPTION</h2>
<p>The type allows you to convert the default pacman.conf to a cdist conform one and vice versa</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>'present' or 'absent', defaults to 'present'</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Convert normal to cdist conform
__pacman_conf_integrate convert
# Convert cdist conform to normal
__pacman_conf_integrate convert --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Dominique Roux &lt;&lt;dominique.roux4@gmail.com&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Dominique Roux. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
