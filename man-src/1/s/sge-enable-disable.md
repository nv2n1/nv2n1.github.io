---

title: "sge-enable-disable(1)"
name: "sge-enable-disable"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sge-enable-disable/"
description: "sge-disable-submits, sge-enable-submits – Prevent/allow Grid Engine job submission by non-privileged users"
---

<p>sge-disable-submits, sge-enable-submits – Prevent/allow Grid Engine job submission by non-privileged users</p> <h2>SYNOPSIS</h2>
<p>sge-disable-submits [-h|--help]</p><p>sge-enable-submits [-h|--help]</p><h2>DESCRIPTION</h2>
<p><b>sge-disable-submits</b> Limits the Grid Engine global configuration to users in ACL 'testing' to prevent normal users submitting further jobs. <b>sge-enable-submits</b> undoes the effect of <b>sge-disable-submits</b>, allowing normal users to submit jobs again. You must previously have created the 'testing' ACL with <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1).</p>
<p>These operations are useful when you want to drain the Grid Engine installation completely of jobs, say around maintenance periods.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd><b>-h</b>,<b>--help</b> Print usage information.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1)</p> <h2>AUTHOR</h2>
<p>Dave Love &lt;d.love@liverpool.ac.uk&gt;</p>
