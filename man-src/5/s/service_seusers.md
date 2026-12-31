---
title: "service_seusers(5)"
name: "service_seusers"
section: "5"
letter: "s"
url: "/docs/linux/man/5-service_seusers/"
description: "service_seusers – The SELinux GNU/Linux user and service to SELinux user mapping configuration files"
---

<p>service_seusers – The SELinux GNU/Linux user and service to SELinux user mapping configuration files</p> <h2>DESCRIPTION</h2>
<p>These are optional files that allow services to define an SELinux user when authenticating via SELinux-aware login applications such as <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8). </p>
<p>There is one file for each GNU/Linux user name that will be required to run a service with a specific SELinux user name.</p>
<p>The path for each configuration file is formed by the path returned by <b><a href="/docs/linux/man/3-selinux_policy_root/">selinux_policy_root</a></b>(3) with <i>/logins/username</i> appended (where <i>username</i> is a file representing the GNU/Linux user name). The default services directory is located at:</p>
<p><i>/etc/selinux/{SELINUXTYPE}/logins</i></p>
<p>Where <i>{SELINUXTYPE}</i> is the entry from the selinux configuration file <i>config</i> (see <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5)).</p>
<p><b>getseuser</b>(3) reads this file to map services to an SELinux user. </p> <h2>FILE FORMAT</h2>
<p>Each line within the <i>username</i> file is formatted as follows with each component separated by a colon:</p>
<p><i>service</i><b>:</b><i>seuser</i><b>[<b>:</b><i>range</i>]</b></p>
<p>Where:</p>
<p><i>service</i></p><p>The service name used by the application.</p><p><i>seuser</i></p><p>The SELinux user name.</p><p><i>range</i></p><p>The range for MCS/MLS policies.</p> <h2>EXAMPLES</h2>
<p>Example 1 - for the 'root' user:</p>
<p># ./logins/root
<br/>
ipa:user_u:s0
<br/>
this_service:unconfined_u:s0</p>
<p>Example 2 - for GNU/Linux user 'rch':</p>
<p># ./logins/rch
<br/>
ipa:unconfined_u:s0
<br/>
that_service:unconfined_u:s0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8), <b><a href="/docs/linux/man/3-selinux_policy_root/">selinux_policy_root</a></b>(3), <b>getseuser</b>(3), <b><a href="/docs/linux/man/5-selinux_config/">selinux_config</a></b>(5) </p>
