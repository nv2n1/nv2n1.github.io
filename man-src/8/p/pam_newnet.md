---
title: "pam_newnet(8)"
name: "pam_newnet"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_newnet/"
description: "pam_newnet – create a new network namespace at login"
---

<p>pam_newnet – create a new network namespace at login</p> <h2>SYNOPSIS</h2>
<pre><code>pam_newnet.so</code></pre><h2>DESCRIPTION</h2>
<p>The pam_newnet PAM module creates a new network namespace at login for users in the <i>newnet</i> group.</p>
<p>Users in the <i>newnet</i> group can log-in through a network connection (e.g. by ssh) but their processes cannot communicate. The only interface they can see is the localhost of the namespace created at login time.</p>
<p>When pam_newnet is used together with a specific <b>cado(1)</b> configuration users can configure their own networking services. (see https://github.com/rd235/cado)</p>
<p>The nsutils tools, and more specfically <b>netnsjoin(1)</b>, allow users to assign placeholders to keep namespaces alive, assign meaningful tags for an easier management, and later join any of their own namespaces (see https://github.com/rd235/nsutils)</p>
 <h2>OPTIONS</h2>
<p><b>group=</b><b></b><i>groupname</i></p>
<p>the module operates on users in the group <i>groupname</i> instead of <i>newnet</i>.</p>
<p><b>lodown</b></p>
<p>leave the localhost <i>lo</i> interface in the state DOWN.</p>
 <h2>RETURN VALUES</h2>
<p>PAM_IGNORE</p>
<p>User does not belong to the <i>newnet</i> group.</p>
<p>PAM_ABORT</p>
<p>Error in retrieving the user id or in the namespace creation.</p>
<p>PAM_SUCCESS</p>
<p>Success.</p> <h2>EXAMPLES</h2>
<p>Add the following lines to /etc/pam.d/sshd or /etc/pam.d/login</p>

<p>session required pam_newnet.so</p><p>session required pam_newnet.so group=lonet lodown</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/7-pam/">pam</a></b>(7)</p> <h2>AUTHOR</h2>
<p>pam_newnet was written by Renzo Davoli and Eduard Caizer, University of Bologna</p>
