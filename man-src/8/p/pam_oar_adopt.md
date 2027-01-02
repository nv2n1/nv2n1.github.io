---
title: "pam_oar_adopt(8)"
name: "pam_oar_adopt"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_oar_adopt/"
description: "pam_oar_adopt – OAR's pam_exec script to manage ssh connections to OAR nodes"
---

<p>pam_oar_adopt – OAR's pam_exec script to manage ssh connections to OAR nodes</p> <h2>SYNOPSIS</h2>
<p>pam_oar_adopt -a for PAM account</p><p>pam_oar_adopt -s for PAM session</p><h2>DESCRIPTION</h2>
<p>This script is part of the OAR resources and jobs manager software.</p>
<p>PAM can be configured to let users <b>ssh</b> (basic ssh, not via <b>oarsh</b>) to OAR nodes and place the created processes in the job's cgroup. It will also prevent any ssh connection to nodes that are not properly reserved.</p>
<p>This uses the <b>pam_exec</b> module with the <b>pam_oar_adopt</b> script and the <b>pam_env</b> module.</p>
<p>Once enabled, if a user has reserved a node and then connects to it using ssh, PAM will find out the job's <b>cgroup</b> and place the ssh remote process in it. It will also load the job's environment variables.</p>
<p>If a user tries to ssh to a node that is either not reserved, or not reserved in full (all compute resources of the node must be reserved) or reserved multiple times (e.g. 2 different jobs reserving each a subset of the node's compute resources, or using the timesharing job type), the connection will fail.</p>
<p>Please note that while using ssh is very convenient, <b>oarsh</b> provides extra features to connect to jobs.</p> <h2>CONFIGURATION</h2>
<p>To <b>enable</b> this feature, one must configure <b>pam_oar_adopt</b> in PAM and activate it in its configuration file (<b>/etc/oar/pam_oar_adopt.conf</b>).</p> <h3>PAM CONFIGURATION</h3>
<p>Make sure the <b>ssh</b> service (on port 22, not OAR's dedicated ssh service on port 6667) enables PAM. <b>/etc/ssh/sshd_config</b> must contain:</p>

<pre> UsePAM yes
</pre>
<p>Follows an example of configuration of PAM with <b>pam_oar_adopt</b> on Debian-like systems:</p>
<dl> 
<dt><b>/etc/pam.d/common-account</b></dt> 
<dd>The following can be set as the first PAM directive in common-account:  <pre> account required      pam_exec.so quiet stdout /usr/sbin/pam_oar_adopt -a
    </pre> </dd> 
<dt><b>/etc/pam.d/common-session</b> and <b>/etc/pam.d/common-session-noninteractive</b></dt> 
<dd>The following can be set as the last PAM directives in common-session and common-session-noninteractive:  <pre> session required   pam_exec.so quiet stdout /usr/sbin/pam_oar_adopt -s
 session optional   pam_env.so readenv=1 envfile=/var/lib/oar/pam.env
    </pre> </dd>
</dl>
<p>On Debian-like systems, one can also use the <b>pam-auth-update</b> command to configure PAM and, by default, this PAM profile is installed with the oar-node package.</p> <h3>PAM_OAR_ADOPT CONFIGURATION</h3>
<p>The <b>/etc/oar/pam_oar_adopt.conf</b> file contains the following configuration options:</p>
<dl> 
<dt><b>MODE</b> weather <b>pam_oar_adopt</b> is enabled or not. Possible values are:</dt> 

</dl> <dl> 
<dt><b>enforced</b>: <b>pam_oar_adopt</b> is enabled and will prevent any ssh connection to nodes that are not properly reserved.</dt> 
 
<dt><b>disabled</b>: <b>pam_oar_adopt</b> is disabled.</dt> 

</dl> <p>By default, <b>pam_oar_adopt</b> is disabled.</p>
<p>[DEPRECATED] For compatibility reasons, if the <b>/etc/oar/pam_oar_adopt_enabled</b> file exists, regardless of <b>/etc/oar/pam_oar_adopt.conf</b>, then <b>pam_oar_adopt</b> is enabled.</p> <dl> 
<dt><b>WARN</b></dt> 
<dd>In <b>disabled</b> mode, <b>pam_oar_adopt</b> will warn users about what would have been done if it was enabled. Possible values are:</dd>
</dl> <dl> 
<dt><b>yes</b>: warn users (default).</dt> 
 
<dt><b>no</b>: do not warn users about <b>pam_oar_adopt</b> doing nothing.</dt> 

</dl> 
<dl> 
<dt><b>USER_UID_MIN</b></dt> 
<dd>In <b>enforced</b> mode, <b>pam_oar_adopt</b> will ignore (not prevent) ssh connections from users with a UID lower than <b>USER_UID_MIN</b>. This is useful to allow system users to connect to nodes without being part of a job. The default value is 1000.</dd>
</dl> <h2>NOTES</h2>
<p>It is a good practice to prevent users to connect to OAR nodes outside of jobs (except system users: at least root and the <b>oar</b> user).</p>
<p>Configuring <b>pam_oar_adopt</b> does it, but it can also be enforced using <b>pam_access</b> or the AllowedUsers directive in <b>/etc/ssh/sshd_config</b>.</p>
<p>Conversely, in an installation where either of OAR's deploy or cosystem job types is used, which requires the oar-node package to also be installed on the deploy or cosystem frontend, it is usually normal to let any user ssh to that frontend regardless of jobs. As a result on such a frontend, <b>pam_oar_adopt</b> should not be installed (on Debian-like systems, one may use <b>pam-auth-update</b> to deactivate the oar-node PAM profile).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-pam/">pam</a></b>(7), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/5-pam-d/">pam.d</a></b>(5), <b><a href="/docs/linux/man/8-pam_exec/">pam_exec</a></b>(8), <b><a href="/docs/linux/man/7-pam_env/">pam_env</a></b>(7), <b><a href="/docs/linux/man/8-pam_access/">pam_access</a></b>(8), <b><a href="/docs/linux/man/8-pam-auth-update/">pam-auth-update</a></b>(8), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5), <b>oarsh</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2025 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
