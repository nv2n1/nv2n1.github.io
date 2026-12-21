---
title: "full(4)"
name: "full"
section: "4"
letter: "f"
url: "/docs/linux/man/4-full/"
description: "full – always full device"
---

<p>full – always full device</p> <h2>CONFIGURATION</h2>
<p>If your system does not have <i>/dev/full</i> created already, it can be created with the following commands:</p>

<pre>mknod -m 666 /dev/full c 1 7
chown root:root /dev/full
</pre><h2>DESCRIPTION</h2>
<p>The file <i>/dev/full</i> has major device number 1 and minor device number 7.</p>
<p>Writes to the <i>/dev/full</i> device fail with an <b>ENOSPC</b> error. This can be used to test how a program handles disk-full errors.</p>
<p>Reads from the <i>/dev/full</i> device will return \0 characters.</p>
<p>Seeks on <i>/dev/full</i> will always succeed.</p> <h2>FILES</h2>
<p><i>/dev/full</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/4-null/">null</a></b>(4), <b><a href="/docs/linux/man/4-zero/">zero</a></b>(4)</p>
