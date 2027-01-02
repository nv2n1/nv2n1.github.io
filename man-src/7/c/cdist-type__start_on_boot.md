---
title: "cdist-type__start_on_boot(7)"
name: "cdist-type__start_on_boot"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__start_on_boot/"
description: "cdist-type__start_on_boot – Manage stuff to be started at boot"
---

<p>cdist-type__start_on_boot – Manage stuff to be started at boot</p> <h2>DESCRIPTION</h2>
<p>This cdist type allows you to enable or disable stuff to be started at boot of your operating system.</p>
<p>Warning: This type has not been tested intensively and is not fully supported.</p> <h2>REQUIRED PARAMETERS</h2>
<p>None.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>Either &quot;present&quot; or &quot;absent&quot;, defaults to &quot;present&quot;</dd> 
<dt><b>target_runlevel</b></dt> 
<dd>Runlevel which should be modified, defaults to &quot;default&quot; (only used on gentoo systems).</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure snmpd is started at boot
__start_on_boot snmpd
# Same, but more explicit
__start_on_boot snmpd --state present
# Ensure legacy configuration management will not be started
__start_on_boot puppet --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__process</b>(7)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2019 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
