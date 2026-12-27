---
title: "pam_cifscreds(8)"
name: "pam_cifscreds"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_cifscreds/"
description: "pam_cifscreds – PAM module to manage NTLM credentials in kernel keyring"
---

<p>pam_cifscreds - PAM module to manage NTLM credentials in kernel keyring</p> <h2>SYNOPSIS</h2>
<p>Edit the PAM configuration files for the systems that you want to automatically register NTLM credentials for, e.g. /etc/pam.d/login, and modify as follows:</p><pre><code>    ...
    auth       substack     system-auth
+++ auth       optional     pam_cifscreds.so
    auth       include      postlogin
    ...
    ...
    session    include      system-auth
+++ session    optional     pam_cifscreds.so domain=DOMAIN
    session    include      postlogin
    ...</code></pre><p>Change DOMAIN to the name of you Windows domain, or use host= as described below.</p><h2>DESCRIPTION</h2>
<p>The <b>pam_cifscreds</b> PAM module is a tool for automatically adding credentials (username and password) for the purpose of establishing sessions in multiuser mounts.</p>
<p>When a cifs filesystem is mounted with the &quot;multiuser&quot; option, and does not use krb5 authentication, it needs to be able to get the credentials for each user from somewhere. The <b>pam_cifscreds</b> module can be used to provide these credentials to the kernel automatically at login.</p>
<p>In the session section of the PAM configuration file, the module can either an NT domain name or a list of hostname or addresses.</p> <h2>OPTIONS</h2>
<p><b>pam_cifscreds</b> supports a couple options which can be set in the PAM configuration files. You must have one (and only one) of <b>domain=</b> or <b>host=</b>.</p> <dl> 
<dt><b>debug</b></dt> 
<dd>Turns on some extra debug logging.</dd> 
<dt><b>domain=&lt;NT domain name&gt;</b></dt> 
<dd>Credentials will be added for the specified NT domain name.</dd> 
<dt><b>host=&lt;hostname or IP address&gt;[,...]</b></dt> 
<dd>Credentials will be added for the specified hostnames or IP addresses.</dd>
</dl><h2>NOTES</h2>
<p>The pam_cifscreds PAM module requires a kernel built with support for the <b>login</b> key type. That key type was added in v3.3 in mainline Linux kernels.</p>
<p>Since <b>pam_cifscreds</b> adds keys to the session keyring, it is highly recommended that one use <b>pam_keyinit</b> to ensure that a session keyring is established at login time.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cifscreds/">cifscreds</a>(1), <a href="/docs/linux/man/8-pam_keyinit/">pam_keyinit</a>(8)</p> <h2>AUTHOR</h2>
<p>The pam_cifscreds PAM module was developed by Orion Poplawski &lt;&lt;orion@nwra.com&gt;&gt;.</p>
