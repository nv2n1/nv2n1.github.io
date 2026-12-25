---
title: "NS_GET_OWNER_UID(2)"
name: "ns_get_owner_uid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-ns_get_owner_uid/"
description: "ns_get_owner_uid – discovering the owner of a user namespace"
---

<p>NS_GET_OWNER_UID – discovering the owner of a user namespace</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/nsfs.h&gt;  /* Definition of NS_GET_OWNER_UID */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, NS_GET_OWNER_UID, uid_t *uid);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>NS_GET_OWNER_UID</b> operation can be used to discover the owner user ID of a user namespace (i.e., the effective user ID of the process that created the user namespace).</p>
<p><i>fd</i> refers to a <i>/proc/</i>pid<i>/ns/user</i> file.</p>
<p>The owner user ID is returned in the <i>uid_t</i> pointed to by the third argument.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> does not refer to a user namespace.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.11.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_nsfs/">ioctl_nsfs</a></b>(2)</p>
