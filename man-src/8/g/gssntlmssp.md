---
title: "gssntlmssp(8)"
name: "gssntlmssp"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gssntlmssp/"
description: "gssntlmssp – GSSAPI NTLM Security Service Provider mechanism"
---

<p>gssntlmssp – GSSAPI NTLM Security Service Provider mechanism</p> <h2>SYNOPSIS</h2>
<pre><code>gssntlmssp_v1 2.16.840.1.113730.3.8.15.X /usr/lib64/gssntlmssp/gssntlmssp.so [options]</code></pre><h2>DESCRIPTION</h2>
<p>A GSSAPI NTLM mechanism that allows to perform NTLM authentication in GSSAPI programs.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>NTLM_USER_FILE</p>
<p>A file containing users and their password hashes. The file formats supported are the one used by Heimdal for its NTLM backend, and the samba password file format.</p>
<p>NETBIOS_COMPUTER_NAME</p>
<p>Set the NETBIOS (short) Computer name used in NTLM packets</p>
<p>NETBIOS_DOMAIN_NAME</p>
<p>Set the NETBIOS (short) Domain name used in NTLM packets</p>
<p>NTLMUSER</p>
<p>Set the NTLM User name used for authentication on initiation of the security context</p>
<p>USER</p>
<p>The default source for the User name used on initiation of the security context</p>
<p>LM_COMPAT_LEVEL</p>
<p>The LM Compatibility Level enforced during security context negotiation. The default level is 3</p>
<p>GSSNTLMSSP_DEBUG</p>
<p>The name of a file to send debug logs</p>
<p>GSSNTLMSSP_WB_TLS_CTX</p>
<p>This variable is used to control whether thread local contexts are used for winbindd communication or whether a single process context is used. Setting the value of this variable to 0 disables per-thread contexts. Because creating Winbindd contexts is an expensive operation this is used as an optimization in applications that can insure a single thread is used, or already handle their own locking. The default behavior is to create a context for each thread, this behavior can be restored by setting the environment variable back to the value 1</p> <h2>SEE ALSO</h2>
<p><b>gssapi</b>(8).</p> <h2>AUTHORS</h2>
<p><b>GSS-NTLMSSP - http://ssimo.org/gss-ntlmssp</b></p>
