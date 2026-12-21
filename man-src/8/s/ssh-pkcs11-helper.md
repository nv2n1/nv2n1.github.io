---
title: "ssh-pkcs11-helper(8)"
name: "ssh-pkcs11-helper"
section: "8"
letter: "s"
url: "/docs/linux/man/8-ssh-pkcs11-helper/"
description: "ssh-pkcs11-helper – OpenSSH helper for PKCS#11 support"
---

<p><code>ssh-pkcs11-helper</code> – OpenSSH helper for PKCS#11 support</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ssh-pkcs11-helper</code></td> <td>[<code>-v</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ssh-pkcs11-helper</code> is used by <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), and <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) to access keys provided by a PKCS#11 token.</p>
<p><code>ssh-pkcs11-helper</code> is not intended to be invoked directly by the user.</p>
<p>A single option is supported:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Verbose mode. Causes <code>ssh-pkcs11-helper</code> to print debugging messages about its progress. This is helpful in debugging problems. Multiple <code>-v</code> options increase the verbosity. The maximum is 3. <p>Note that <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), and <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1) will automatically pass the <code>-v</code> flag to <code>ssh-pkcs11-helper</code> when they have themselves been placed in debug mode.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-ssh-agent/">ssh-agent</a>(1), <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1)</p> <h2>HISTORY</h2>
<p><code>ssh-pkcs11-helper</code> first appeared in OpenBSD 4.7.</p> <h2>AUTHORS</h2>
<p>Markus Friedl &lt;<a href="mailto:markus@openbsd.org">markus@openbsd.org</a>&gt;</p>
