---
title: "pam_sge_authorize(8)"
name: "pam_sge_authorize"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_sge_authorize/"
description: "pam_sge_authorize – PAM module to control access to SGE hosts"
---

<p>pam_sge_authorize – PAM module to control access to SGE hosts</p> <h2>SYNOPSIS</h2>
<pre><code>pam_sge_authorize [options]</code></pre><h2>DESCRIPTION</h2>
<p>This PAM module limits access via <i><a href="/docs/linux/man/1-ssh/">ssh</a></i>(1) etc. to Grid Engine hosts only to users who currently have a job running on the host. The expectation is that this limits their impact on any other users of the host.</p> <h2>OPTIONS</h2>
<p><b>execd_spool_dir=</b><i>dir</i></p>
<p>Specify the spool directory in which to find the <b>active_jobs</b> directory as <i>dir</i><b>/</b><i>hostname</i><b>/active_jobs.</b> Default: <b>/opt/sge/default/spool</b>.</p>
<p><b>bypass_users=</b><b></b><i>user_list</i></p>
<p>The module ignores access by users with unames in the comma-separated <i>user_list</i>. There is a limit of 30 users. root is always allowed access.</p>
<p><b>max_sleep=</b><b></b><i>max_sleep</i></p>
<p>A non-zero <i>max_sleep</i> allows desynchronization of accesses to the spool directory. The module sleeps for a random period <i>t</i>, where 0&lt;=<i>t</i>&lt;=<i>max_sleep</i> microseconds before accessing the spool directory. This probably isn't useful. Default: 0.</p>
<p><b>debug</b></p>
<p>Send debugging information to syslog.</p> <h2>EXAMPLE</h2>
<p>On a typical GNU/Linux system, add something like the following to <b>/etc/pam.d/sshd</b>, e.g. at the top.</p> <pre>account required /opt/sge/lib/lx-amd64/pam_sge_authorize.so \
  bypass_users=foo,bar,baz,qux spool_dir=/opt/sge/execd_spool
</pre><p>On some systems it might be necessary to copy pam_sge_authorize.so into, say, <b>/lib/security</b>, and instead use it as</p><p>auth required pam_sge_authorize.so</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ssh/">ssh</a></i>(1), <i><a href="/docs/linux/man/7-pam/">pam</a></i>(7), <i>pam.conf</i>(4).</p> <h2>AUTHOR</h2>
<p>TACC. Man page by Dave Love, based on material from Bill Barth, TACC.</p>
