---
title: "cdist-type__ssh_authorized_key(7)"
name: "cdist-type__ssh_authorized_key"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__ssh_authorized_key/"
description: "cdist-type__ssh_authorized_key – Manage a single ssh authorized key entry"
---

<p>cdist-type__ssh_authorized_key – Manage a single ssh authorized key entry</p> <h2>DESCRIPTION</h2>
<p>Manage a single authorized key entry in an authorized_key file. This type was created to be used by the __ssh_authorized_keys type.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>file</b></dt> 
<dd>The authorized_keys file where the given key should be managed.</dd> 
<dt><b>key</b></dt> 
<dd>The ssh key which shall be managed in this authorized_keys file. Must be a string containing the ssh keytype, base 64 encoded key and optional trailing comment which shall be added to the given authorized_keys file.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>comment</b></dt> 
<dd>Use this comment instead of the one which may be trailing in the key.</dd> 
<dt><b>option</b></dt> 
<dd>An option to set for this authorized_key entry. Can be specified multiple times. See <a href="/docs/linux/man/8-sshd/">sshd</a>(8) for available options.</dd> 
<dt><b>state</b></dt> 
<dd>If the managed key should be 'present' or 'absent', defaults to 'present'.</dd>
</dl><h2>MESSAGES</h2> <dl> 
<dt><b>added to <i>file</i> (<i>entry</i>)</b></dt> 
<dd>The key <i>entry</i> (with optional comment) was added to <i>file</i>.</dd> 
<dt><b>removed from <i>file</i> (<i>entry</i>)</b></dt> 
<dd>The key <i>entry</i> (with optional comment) was removed from <i>file</i>.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__ssh_authorized_key some-id \
   --file &quot;/home/user/.ssh/autorized_keys&quot; \
   --key &quot;$(cat ~/.ssh/id_rsa.pub)&quot;
__ssh_authorized_key some-id \
   --file &quot;/home/user/.ssh/autorized_keys&quot; \
   --key &quot;$(cat ~/.ssh/id_rsa.pub)&quot; \
   --option 'command=&quot;/path/to/script&quot;' \
   --option 'environment=&quot;FOO=bar&quot;' \
   --comment 'one to rule them all'
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__ssh_authorized_keys</b>(7), <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2014 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
