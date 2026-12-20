---
title: "null(4)"
name: "null"
section: "4"
letter: "n"
url: "/docs/linux/man/4-null/"
description: "null, zero – data sink"
---

<p>null, zero &#8211; data sink</p> <h2>DESCRIPTION</h2>
<p>Data written to the <i>/dev/null</i> and <i>/dev/zero</i> special files is discarded.</p>
<p>Reads from <i>/dev/null</i> always return end of file (i.e., <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns 0), whereas reads from <i>/dev/zero</i> always return bytes containing zero ('\0' characters).</p>
<p>These devices are typically created by:</p>

<pre>mknod -m 666 /dev/null c 1 3
mknod -m 666 /dev/zero c 1 5
chown root:root /dev/null /dev/zero
</pre>

<h2>FILES</h2>
<p><i>/dev/null</i> <br/> <i>/dev/zero</i></p> <h2>NOTES</h2>
<p>If these devices are not writable and readable for all users, many programs will act strangely.</p>
<p>Since Linux 2.6.31, reads from <i>/dev/zero</i> are interruptible by signals. (This change was made to help with bad latencies for large reads from <i>/dev/zero</i>.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chown/">chown</a></b>(1), <b><a href="/docs/linux/man/1-mknod/">mknod</a></b>(1), <b><a href="/docs/linux/man/4-full/">full</a></b>(4)</p>
