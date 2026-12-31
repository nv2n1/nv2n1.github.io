---
title: "rquota(3)"
name: "rquota"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rquota/"
description: "rquota – implement quotas on remote machines"
---

<p>rquota – implement quotas on remote machines</p> <h2>PROTOCOL</h2>
<p><b>/usr/include/rpcsvc/rquota.x</b></p> <h2>DESCRIPTION</h2>
<p>The <b>rquota()</b> protocol inquires about quotas on remote machines. It is used in conjunction with <small>NFS,</small> since <small>NFS</small> itself does not implement quotas.</p> <h2>PROGRAMMING</h2>
<p><b>#include &lt;rpcsvc/rquota.h&gt;</b></p>
<p>The following <small>XDR</small> routines are available in <b>librpcsvc</b>:</p>
<pre><b>xdr_getquota_arg</b>
<b>xdr_getquota_rslt</b>
<b>xdr_rquota</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-quota/">quota</a></b>(1), <b><a href="/docs/linux/man/2-quotactl/">quotactl</a></b>(2)</p>
