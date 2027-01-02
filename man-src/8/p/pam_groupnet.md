---
title: "pam_groupnet(8)"
name: "pam_groupnet"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_groupnet/"
description: "pam_groupnet – join/create a specific network namespace at login"
---

<p>pam_groupnet – join/create a specific network namespace at login</p> <h2>SYNOPSIS</h2>
<pre><code>pam_groupnet.so</code></pre><h2>DESCRIPTION</h2>
<p>The pam_groupnet PAM module allow each user in <i>groupnet</i> group to join a specific network namespace.</p>
<p>If the specified network namespace exists, pam runs the user shell in that namespace. If such a namespace does does not exist, it is created during the login process.</p>
<p>The system administrator can specify the network namespace to join by creating groups starting with <i>groupnet-</i>. The text written after the dash will be used as the network namespace name to join or create. Users will join the network namespace at login.</p>
<p>If a user is part of multiple groups starting with <i>groupnet-</i>, the first one that matches is used. Group testing order is as returned by <i><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a>(3)</i>.</p>
 <h2>OPTIONS</h2>
<p><b>group=</b><b></b><i>groupname</i></p>
<p>the module operates on users in the group <i>groupname-</i> instead of <i>groupnet-</i>.</p>
<p><b>lodown</b></p>
<p>leave the localhost <i>lo</i> interface in the state DOWN.</p>
<p><b>rootshared</b></p>
<p>Leave the root filesystem <i>/</i> as shared so mounts can propagate out to the parent namespace. Warning: this feature can create security vulnerabilities if not properly used.</p>
 <h2>RETURN VALUES</h2>
<p>PAM_IGNORE</p>
<p>User does not belong to any <i>groupnet-*</i> group.</p>
<p>PAM_ABORT</p>
<p>Error in retrieving the user id or in the namespace creation/joining.</p>
<p>PAM_SUCCESS</p>
<p>Success.</p> <h2>EXAMPLES</h2>
<p>Add the following line to /etc/pam.d/sshd or /etc/pam.d/login</p>

<p>session required pam_groupnet.so</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>AUTHOR</h2>
<p>pam_groupnet was written by Renzo Davoli and Eduard Caizer, University of Bologna</p>
