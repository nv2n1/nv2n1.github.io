---
title: "cvm-pwfile(8)"
name: "cvm-pwfile"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvm-pwfile/"
description: "cvm-pwfile – POSIX-style passwd file module"
---

<p>cvm-pwfile – POSIX-style passwd file module</p> <h2>SYNOPSIS</h2>
<pre><code>cvm-pwfile</code></pre><h2>CREDENTIALS</h2>
<p>Pass phrase</p> <h2>DESCRIPTION</h2>
<p>This module loads entries from an alternate password file using the <b><a href="/docs/linux/man/3-fgetpwent/">fgetpwent</a></b>(3) API, which requires the file to be formatted the same as the UNIX <i>/etc/passwd</i> file. No group name lookups are done.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>CVM_PWFILE_PATH</b></dt> 
<dd>the path to the passwd file containing the credential information.</dd> 
<dt><b>CVM_PWFILE_PWCMP (optional)</b></dt> 
<dd>The <i>password comparison module</i> to use. If it is not set, the default password comparison mode is plain-text. To use UNIX crypt style passwords, like <i>/etc/passwd</i> does, set this to &quot;crypt&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>cvm-qmail(8), cvm-unix(8), cvm-sql(8), cvm-vmailmgr(8), cvm-benchclient(8), cvm-checkpassword(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/pwcmp/pwcmp.html <br/> http://untroubled.org/cvm/cvm.html</p>
