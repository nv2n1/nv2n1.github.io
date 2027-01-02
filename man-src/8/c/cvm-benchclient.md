---
title: "cvm-benchclient(8)"
name: "cvm-benchclient"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cvm-benchclient/"
description: "cvm-benchclient – testing the performance of a CV module"
---

<p>cvm-benchclient – testing the performance of a CV module</p> <h2>SYNOPSIS</h2>
<pre><code>cvm-benchclient count CVM account credential [ credential ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cvm-benchclient</b> will invoke the named CV module <i>count</i> times without pausing. If the module fails to validate the credentials, <b>cvm-benchclient</b> exits immediately with a non-zero exit code, as reported by the module.</p> <h2>SEE ALSO</h2>
<p>cvm-pwfile(8), cvm-qmail(8), cvm-unix(8), cvm-sql(8), cvm-vmailmgr(8), cvm-checkpassword(8), cvm-testclient(8)</p>
<p> <br/> http://untroubled.org/cvm/cvm.html</p>
