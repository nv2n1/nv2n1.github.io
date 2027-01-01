---
title: "pam_oddjob_mkhomedir(8)"
name: "pam_oddjob_mkhomedir"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_oddjob_mkhomedir/"
description: "pam_oddjob_mkhomedir.so – PAM module to create users home directory via oddjob"
---

<p>pam_oddjob_mkhomedir.so – PAM module to create users home directory via oddjob</p>
 <h2>SYNOPSIS</h2>
<pre><code>session optional /lib/security/pam_oddjob_mkhomedir.so</code></pre><h2>DESCRIPTION</h2>
<p>The <i>pam_oddjob_mkhomedir.so</i> module checks if the user's home directory exists, and if it does not, it invokes the <i>mkhomedirfor</i> method of the <i>com.redhat.oddjob_mkhomedir</i> service for the <b>PAM_USER</b> if the module is running with superuser privileges. Otherwise, it invokes the <i>mkmyhomedir</i> method.</p>
<p>The location of the skeleton directory and the default umask are determined by the values of <b>HOME_MODE</b> or <b>UMASK</b> (as a fallback) variables in <i>/etc/login.defs</i>, so they can not be specified as arguments to this module.</p>
<p>If <i>D-Bus</i> has not been configured to allow the calling application to invoke these methods provided as part of the <i>com.redhat.oddjob_mkhomedir</i> interface of the <i>/</i> object provided by the <i>com.redhat.oddjob_mkhomedir</i> service, then <i>oddjobd</i> will not receive the request and an error will be returned by <i>D-Bus</i>.</p>
<p>If <i>oddjobd</i> has not been configured to provide these methods, or the user is not authorized to use them, then <i>oddjobd</i> will ignore the module's requests.</p>
 <h2>OPTIONS</h2>
<p>The module takes no options. What <i>oddjobd</i> does in response to the module's request is controlled by the daemon's configuration file, typically <i>/etc/oddjobd.conf.d/oddjobd-mkhomedir.conf</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-oddjob_request/">oddjob_request</a></b>(1) <b><a href="/docs/linux/man/5-oddjob-conf/">oddjob.conf</a></b>(5) <b><a href="/docs/linux/man/5-oddjobd-conf/">oddjobd.conf</a></b>(5) <b><a href="/docs/linux/man/8-oddjobd/">oddjobd</a></b>(8)</p>
