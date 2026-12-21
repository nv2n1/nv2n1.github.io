---
title: "ssh-keysign(8)"
name: "ssh-keysign"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ssh-keysign/"
description: "ssh-keysign – OpenSSH helper for host-based authentication"
---

<p><code>ssh-keysign</code> – OpenSSH helper for host-based authentication</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-keysign</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-keysign</code> is used by <a href="/docs/linux/man/1-ssh/">ssh</a>(1) to access the local host keys and generate the digital signature required during host-based authentication.</p>
<p><code>ssh-keysign</code> is disabled by default and can only be enabled in the global client configuration file /etc/ssh/ssh_config by setting <code>EnableSSHKeysign</code> to “yes”.</p>
<p><code>ssh-keysign</code> is not intended to be invoked by the user, but from <a href="/docs/linux/man/1-ssh/">ssh</a>(1). See <a href="/docs/linux/man/1-ssh/">ssh</a>(1) and <a href="/docs/linux/man/8-sshd/">sshd</a>(8) for more information about host-based authentication.</p> <h2>FILES</h2>
<dl> 
<dt>/etc/ssh/ssh_config</dt> 
<dd>Controls whether <code>ssh-keysign</code> is enabled.  </dd> 
<dt>/etc/ssh/ssh_host_ecdsa_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_ed25519_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_mldsa44_ed25519_key</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_rsa_key</dt> 
<dd>These files contain the private parts of the host keys used to generate the digital signature. They should be owned by root, readable only by root, and not accessible to others. Since they are readable only by root, <code>ssh-keysign</code> must be set-uid root if host-based authentication is used.  </dd> 
<dt>/etc/ssh/ssh_host_ecdsa_key-cert.pub</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_ed25519_key-cert.pub</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_mldsa44_ed25519_key-cert.pub</dt> <dd style="width: auto;"> </dd> 
<dt>/etc/ssh/ssh_host_rsa_key-cert.pub</dt> 
<dd>If these files exist, they are assumed to contain public certificate information corresponding with the private keys above.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5), <a href="/docs/linux/man/8-sshd/">sshd</a>(8)</p> <h2>HISTORY</h2>
<p><code>ssh-keysign</code> first appeared in OpenBSD 3.2.</p> <h2>AUTHORS</h2>
<p>Markus Friedl &lt;<a href="mailto:markus@openbsd.org">markus@openbsd.org</a>&gt;</p>
