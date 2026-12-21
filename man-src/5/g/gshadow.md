---
title: "gshadow(5)"
name: "gshadow"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gshadow/"
description: "gshadow – shadowed group file"
---

<p>gshadow – shadowed group file</p> <h2>DESCRIPTION</h2>
<p>/etc/gshadow contains the shadowed information for group accounts.</p>
<p>This file must not be readable by regular users if password security is to be maintained.</p>
<p>Each line of this file contains the following colon-separated fields:</p>
<p><b>group name</b></p>
<p>It must be a valid group name, which exists on the system.</p>
<p><b>encrypted password</b></p>
<p>Refer to <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) for details on how this string is interpreted.</p><p>If the password field contains some string that is not a valid result of <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), for instance ! or *, users will not be able to use a unix password to access the group (but group members do not need the password).</p>
<p>The password is used when a user who is not a member of the group wants to gain the permissions of this group (see <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1)).</p>
<p>This field may be empty, in which case only the group members can gain the group permissions.</p>
<p>A password field which starts with an exclamation mark means that the password is locked. The remaining characters on the line represent the password field before the password was locked.</p>
<p>This password supersedes any password specified in /etc/group.</p> <p><b>administrators</b></p>
<p>It must be a comma-separated list of user names.</p><p>Administrators can change the password or the members of the group.</p>
<p>Administrators also have the same permissions as the members (see below).</p> <p><b>members</b></p>
<p>It must be a comma-separated list of user names.</p><p>Members can access the group without being prompted for a password.</p>
<p>You should use the same list of users as in /etc/group.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p> <h2>SEE ALSO</h2>
<p><b>gpasswd</b>(5), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/8-grpck/">grpck</a></b>(8), <b><a href="/docs/linux/man/8-grpconv/">grpconv</a></b>(8), <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1).</p>
