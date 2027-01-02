---
title: "cdist-type__ssh_dot_ssh(7)"
name: "cdist-type__ssh_dot_ssh"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__ssh_dot_ssh/"
description: "cdist-type__ssh_dot_ssh – Manage .ssh directory"
---

<p>cdist-type__ssh_dot_ssh – Manage .ssh directory</p> <h2>DESCRIPTION</h2>
<p>Adds or removes .ssh directory to a user home.</p>
<p>This type is being used by __ssh_authorized_keys.</p> <h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>state</b></dt> 
<dd>if the directory should be 'present' or 'absent', defaults to 'present'.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># Ensure root has ~/.ssh with the right permissions
__ssh_dot_ssh root
# Nico does not need ~/.ssh anymore
__ssh_dot_ssh nico --state absent
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__ssh_authorized_keys</b>(7)</p> <h2>AUTHORS</h2>
<p>Nico Schottelius &lt;&lt;nico-cdist--@--schottelius.org&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Nico Schottelius. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
