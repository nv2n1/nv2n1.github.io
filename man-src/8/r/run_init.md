---
title: "run_init(8)"
name: "run_init"
section: "8"
letter: "r"
url: "/docs/linux/man/8-run_init/"
description: "run_init – run an init script in the proper SELinux context"
---

<p>run_init – run an init script in the proper SELinux context</p> <h2>SYNOPSIS</h2>
<pre><code>run_init SCRIPT [[ARGS]...]</code></pre><h2>DESCRIPTION</h2>
<p>Run a init script under the proper context, which is specified in /etc/selinux/POLICYTYPE/contexts/initrc_context. It is generally used interactively as it requires either shadow or PAM user authentication (depending on compile-time options). It should be possible to configure PAM such that interactive input is not required. Check your PAM documentation.</p> <h2>FILES</h2>
<p>/etc/passwd - user account information <br/> /etc/shadow - encrypted passwords and age information <br/> /etc/selinux/POLICYTYPE/contexts/initrc_context - contains the context to run init scripts under</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newrole/">newrole</a></b>(1), <b><a href="/docs/linux/man/1-runcon/">runcon</a></b>(1)</p> <h2>AUTHORS</h2>
<pre>Wayne Salamon (wsalamon@tislabs.com) 
Dan Walsh (dwalsh@redhat.com) </pre>
