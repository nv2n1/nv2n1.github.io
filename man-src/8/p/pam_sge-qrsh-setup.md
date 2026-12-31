---
title: "pam_sge-qrsh-setup(8)"
name: "pam_sge-qrsh-setup"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_sge-qrsh-setup/"
description: "pam_sge-qrsh-setup – PAM module for tight integration with Grid Engine"
---

<p>pam_sge-qrsh-setup – PAM module for tight integration with Grid Engine</p> <h2>SYNOPSIS</h2>
<pre><code>pam_sge-qrsh-setup</code></pre><h2>DESCRIPTION</h2>
<p>This PAM module provides tight integration of SSH communication into Grid Engine when <i><a href="/docs/linux/man/1-ssh/">ssh</a></i>(1) is used with <b>qrsh</b> etc. It may also work with other communication methods that run daemons which use PAM. See <i>remote_communication</i>(5). It provides to the spawned processes the group id from <i>$SGE_ROOT</i><b>/default/spool/</b><i>hostname</i><b>/active_jobs/</b><i>job_id</i><b>/addgrpid</b> and the environment from <i>$SGE_ROOT</i><b>/default/spool/</b><i>hostname</i><b>/active_jobs/</b><i>job_id</i><b>/environment.</b></p>
<p>It assumes the use of a wrapper for <b>rshd</b>. A suitable one is distributed as <b>util/resources/wrappers/rshd-wrapper</b> under the Grid Engine root directory.</p> <h2>OPTIONS</h2>
<p>The module has no options.</p> <h2>EXAMPLE</h2>
<p>On a typical GNU/Linux system, add the following line to <b>/etc/pam.d/sshd</b>, e.g. at the top of the file.</p>

<p><br/> auth required /opt/sge/lib/lx-amd64/pam_sge-qrsh-setup.so</p><p>On some systems it might be necessary to copy pam_sge-qrsh-setup.so into, say, <b>/lib/security</b> and instead use it as</p>
<p><br/> auth required pam_sge-qrsh-setup.so</p> <h2>FILES</h2>
<p><b>/var/run/sge-qrsh-setup</b> <br/> <b>$SGE_ROOT/util/resources/wrappers/rshd-wrapper</b></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ssh/">ssh</a></i>(1), <i>remote_communication</i>(5), <i><a href="/docs/linux/man/7-pam/">pam</a></i>(7), <i>pam.conf</i>(4).</p> <h2>AUTHOR</h2>
<p>Andreas Haupt, man page by Dave Love.</p>
