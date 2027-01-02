---
title: "pam_usernet(8)"
name: "pam_usernet"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_usernet/"
description: "pam_usernet – join the user own network namespace at login"
---

<p>pam_usernet – join the user own network namespace at login</p> <h2>SYNOPSIS</h2>
<pre><code>pam_usernet.so</code></pre><h2>DESCRIPTION</h2>
<p>The pam_usernet PAM module allow each user in <i>usernet</i> group to have their own network namespace.</p>
<p>If a network namespace having the same name as the username exists, pam runs the user shell in that namespace. If such a namespace does does not exist, it is created during the login process.</p>
<p>The system administrator can create a network namespace for each user in <i>usernet</i> group. Each namespace must be named after each username. Users will get their own network namespace at login.</p>
<p>When pam_usernet is used together with a specific <b>cado(1)</b> configuration users can configure their own networking services. (see https://github.com/rd235/cado)</p>
 <h2>OPTIONS</h2>
<p><b>group=</b><b></b><i>groupname</i></p>
<p>the module operates on users in the group <i>groupname</i> instead of <i>usernet</i>.</p>
<p><b>lodown</b></p>
<p>leave the localhost <i>lo</i> interface in the state DOWN.</p>
<p><b>rootshared</b></p>
<p>Leave the root filesystem <i>/</i> as shared so mounts can propagate out to the parent namespace. Warning: this feature can create security vulnerabilities if not properly used.</p>
 <h2>RETURN VALUES</h2>
<p>PAM_IGNORE</p>
<p>User does not belong to the <i>usernet</i> group.</p>
<p>PAM_ABORT</p>
<p>Error in retrieving the user id or in the namespace creation/joining.</p>
<p>PAM_SUCCESS</p>
<p>Success.</p> <h2>EXAMPLES</h2>
<p>Add the following line to /etc/pam.d/sshd or /etc/pam.d/login</p>

<p>session required pam_usernet.so</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>AUTHOR</h2>
<p>pam_usernet was written by Renzo Davoli and Eduard Caizer, University of Bologna</p>
