---
title: "cdist-type__ssh_authorized_keys(7)"
name: "cdist-type__ssh_authorized_keys"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__ssh_authorized_keys/"
description: "cdist-type__ssh_authorized_keys – Manage ssh authorized_keys files"
---

<p>cdist-type__ssh_authorized_keys – Manage ssh authorized_keys files</p> <h2>DESCRIPTION</h2>
<p>Adds or removes ssh keys from a authorized_keys file.</p>
<p>This type uses the __ssh_dot_ssh type to manage the directory containing the authorized_keys file. You can disable this feature with the --noparent boolean parameter.</p>
<p>The existence, ownership and permissions of the authorized_keys file itself are also managed. This can be disabled with the --nofile boolean parameter. It is then left to the user to ensure that the file exists and that ownership and permissions work with ssh.</p> <h2>REQUIRED MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>key</b></dt> 
<dd>An ssh key which shall be managed in this authorized_keys file. Must be a string containing the ssh keytype, base 64 encoded key and optional trailing comment which shall be added to the given authorized_keys file. Can be specified multiple times.</dd>
</dl><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>comment</b></dt> 
<dd>Use this comment instead of the one which may be trailing in each key.</dd> 
<dt><b>file</b></dt> 
<dd>An alternative destination file, defaults to ~$owner/.ssh/authorized_keys.</dd> 
<dt><b>option</b></dt> 
<dd>An option to set for all authorized_key entries in the key parameter. Can be specified multiple times. See <a href="/docs/linux/man/8-sshd/">sshd</a>(8) for available options.</dd> 
<dt><b>owner</b></dt> 
<dd>The user owning the authorized_keys file, defaults to object_id.</dd> 
<dt><b>state</b></dt> 
<dd>If the given keys should be 'present' or 'absent', defaults to 'present'.</dd>
</dl><h2>BOOLEAN PARAMETERS</h2> <dl> 
<dt><b>noparent</b></dt> 
<dd>Don't create or change ownership and permissions of the directory containing the authorized_keys file.</dd> 
<dt><b>nofile</b></dt> 
<dd>Don't manage existence, ownership and permissions of the the authorized_keys file.</dd> 
<dt><b>remove-unknown</b></dt> 
<dd>Remove undefined keys.</dd>
</dl><h2>EXAMPLES</h2> 
<pre># add your ssh key to remote root's authorized_keys file
__ssh_authorized_keys root \
   --key &quot;$(cat ~/.ssh/id_rsa.pub)&quot;
# same as above, but make sure your key is only key in
# root's authorized_keys file
__ssh_authorized_keys root \
   --key &quot;$(cat ~/.ssh/id_rsa.pub)&quot; \
   --remove-unknown
# allow key to login as user-name
__ssh_authorized_keys user-name \
   --key &quot;ssh-rsa AXYZAAB3NzaC1yc2...&quot;
# allow key to login as user-name with options and expicit comment
__ssh_authorized_keys user-name \
   --key &quot;ssh-rsa AXYZAAB3NzaC1yc2...&quot; \
   --option no-agent-forwarding \
   --option 'from=&quot;*.example.com&quot;' \
   --comment 'backup server'
# same as above, but with explicit owner and two keys
# note that the options are set for all given keys
__ssh_authorized_keys some-fancy-id \
   --owner user-name \
   --key &quot;ssh-rsa AXYZAAB3NzaC1yc2...&quot; \
   --key &quot;ssh-rsa AZXYAAB3NzaC1yc2...&quot; \
   --option no-agent-forwarding \
   --option 'from=&quot;*.example.com&quot;' \
   --comment 'backup server'
# authorized_keys file in non standard location
__ssh_authorized_keys some-fancy-id \
   --file /etc/ssh/keys/user-name/authorized_keys \
   --owner user-name \
   --key &quot;ssh-rsa AXYZAAB3NzaC1yc2...&quot;
# same as above, but directory and authorized_keys file is created elswhere
__ssh_authorized_keys some-fancy-id \
   --file /etc/ssh/keys/user-name/authorized_keys \
   --owner user-name \
   --noparent \
   --nofile \
   --key &quot;ssh-rsa AXYZAAB3NzaC1yc2...&quot;
</pre>
<h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2012-2014 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
