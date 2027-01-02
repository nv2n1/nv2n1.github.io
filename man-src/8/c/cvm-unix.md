---
title: "cvm-unix(8)"
name: "cvm-unix"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvm-unix/"
description: "cvm-unix – UNIX/POSIX-standard module"
---

<p>cvm-unix – UNIX/POSIX-standard module</p> <h2>SYNOPSIS</h2>
<pre><code>cvm-unix</code></pre><h2>CREDENTIALS</h2>
<p>Pass phrase</p> <h2>DESCRIPTION</h2>
<p>This module uses the POSIX standard <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3) and <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3) APIs to validate credentials. If the system has either the <i>getuserpw</i> or the <i>getspnam</i> APIs, they will also be used to locate the encrypted password.</p> <h2>CONFIGURATION VARIABLES</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p>cvm-pwfile(8), cvm-qmail(8), cvm-sql(8), cvm-vmailmgr(8), cvm-benchclient(8), cvm-checkpassword(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/cvm/cvm.html</p>
