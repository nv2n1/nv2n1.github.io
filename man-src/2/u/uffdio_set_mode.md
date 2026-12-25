---
title: "UFFDIO_SET_MODE(2)"
name: "uffdio_set_mode"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_set_mode/"
description: "uffdio_set_mode – toggle userfaultfd runtime mode bits"
---

<p>UFFDIO_SET_MODE – toggle userfaultfd runtime mode bits</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_SET_MODE, struct uffdio_set_mode *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_set_mode {
    __u64  enable;   /* Feature bits to set */
    __u64  disable;  /* Feature bits to clear */
};</code></pre><h2>DESCRIPTION</h2>
<p>Toggle userfaultfd features that may be flipped at runtime.</p>
<p>Bits set in <i>.enable</i> turn the named features on; bits set in <i>.disable</i> turn them off. The two fields must not overlap. Today only <b>UFFD_FEATURE_RWP_ASYNC</b> is a valid bit in either field; any other bit causes the ioctl to fail with <b>EINVAL</b>. Enabling <b>UFFD_FEATURE_RWP_ASYNC</b> also requires <b>UFFD_FEATURE_RWP</b> to have been negotiated at <b><a href="/docs/linux/man/2-uffdio_api/">UFFDIO_API</a></b>(2const) time.</p>
<p>The operation is serialized against in-flight page faults, so the new mode takes effect only after every fault that started before the call has finished, and any fault that starts after the call observes the new mode. This allows a single userfaultfd to switch between lightweight async detection and synchronous eviction without re-registering its ranges.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>A bit other than <b>UFFD_FEATURE_RWP_ASYNC</b> was specified in <i>.enable</i> or <i>.disable</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The fields <i>.enable</i> and <i>.disable</i> overlap.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><b>UFFD_FEATURE_RWP_ASYNC</b> was requested without <b>UFFD_FEATURE_RWP</b> having been negotiated.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>argp</i> refers to an address that is outside the calling process's accessible address space.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 7.2.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
