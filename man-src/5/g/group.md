---
title: "group(5)"
name: "group"
section: "5"
letter: "g"
url: "/docs/linux/man/5-group/"
description: "group – user group file"
---

<p>group – user group file</p> <h2>DESCRIPTION</h2>
<p>The <i>/etc/group</i> file is a text file that defines the groups on the system. There is one entry per line, with the following format:</p>

<pre>group_name:password:GID:user_list
</pre><p>The fields are as follows:</p>
<dl> 
<dt><i>group_name</i></dt> 
<dd>the name of the group.</dd> 
<dt><i>password</i></dt> 
<dd>the (encrypted) group password. If this field is empty, no password is needed.</dd> 
<dt><i>GID</i></dt> 
<dd>the numeric group ID.</dd> 
<dt><i>user_list</i></dt> 
<dd>a list of the usernames that are members of this group, separated by commas.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/group</i></p> <h2>BUGS</h2>
<p>As the 4.2BSD <b><a href="/docs/linux/man/3-initgroups/">initgroups</a></b>(3) man page says: no one seems to keep <i>/etc/group</i> up-to-date.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chgrp/">chgrp</a></b>(1), <b><a href="/docs/linux/man/1-gpasswd/">gpasswd</a></b>(1), <b><a href="/docs/linux/man/1-groups/">groups</a></b>(1), <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1), <b><a href="/docs/linux/man/1-sg/">sg</a></b>(1), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrnam/">getgrnam</a></b>(3), <b><a href="/docs/linux/man/5-gshadow/">gshadow</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5), <b><a href="/docs/linux/man/8-vigr/">vigr</a></b>(8)</p>
