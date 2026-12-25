---
title: "UFFDIO_API(2)"
name: "uffdio_api"
section: "2"
letter: "u"
url: "/docs/linux/man/2-uffdio_api/"
description: "uffdio_api – enable operation of the userfaultfd and perform API handshake"
---

<p>UFFDIO_API – enable operation of the userfaultfd and perform API handshake</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/userfaultfd.h&gt;  /* Definition of UFFD* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, UFFDIO_API, struct uffdio_api *argp);
#include &lt;linux/userfaultfd.h&gt;

struct uffdio_api {
    __u64 api;       /* Requested API version (input) */
    __u64 features;  /* Requested features (input/output) */
    __u64 ioctls;    /* Available ioctl() operations (output) */
};</code></pre><h2>DESCRIPTION</h2>
<p>Enable operation of the userfaultfd and perform API handshake.</p>
<p>The <i>api</i> field denotes the API version requested by the application. The kernel verifies that it can support the requested API version, and sets the <i>features</i> and <i>ioctls</i> fields to bit masks representing all the available features and the generic <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations available.</p>
<p>Before Linux 4.11, the <i>features</i> field must be initialized to zero before the call to <b>UFFDIO_API</b>, and zero (i.e., no feature bits) is placed in the <i>features</i> field by the kernel upon return from <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2).</p>
<p>Since Linux 4.11, userfaultfd supports features that need to be enabled explicitly. To enable any of the features, one needs to set the corresponding feature bits in <i>features</i> when issuing the <b>UFFDIO_API</b> ioctl.</p>
<p>For historical reasons, a temporary userfaultfd is needed to probe what userfaultfd features the kernel supports. The application needs to create a temporary userfaultfd, issue an <b>UFFDIO_API</b> ioctl with <i>features</i> set to zero. After the <b>UFFDIO_API</b> ioctl returns successfully, <i>features</i> should contain all the userfaultfd features that the kernel supports. The temporary userfaultfd can be safely closed after the probe.</p>
<p>If the application sets unsupported feature bits, the kernel will zero out the returned <i>uffdio_api</i> structure and return <b>EINVAL</b>.</p>
<p>The following feature bits may be set:</p>
<dl> 
<dt><b>UFFD_FEATURE_EVENT_FORK</b> (since Linux 4.11)</dt> 
<dd>When this feature is enabled, the userfaultfd objects associated with a parent process are duplicated into the child process during <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and a <b>UFFD_EVENT_FORK</b> event is delivered to the userfaultfd monitor</dd> 
<dt><b>UFFD_FEATURE_EVENT_REMAP</b> (since Linux 4.11)</dt> 
<dd>If this feature is enabled, when the faulting process invokes <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), the userfaultfd monitor will receive an event of type <b>UFFD_EVENT_REMAP</b>.</dd> 
<dt><b>UFFD_FEATURE_EVENT_REMOVE</b> (since Linux 4.11)</dt> 
<dd>If this feature is enabled, when the faulting process calls <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) with the <b>MADV_DONTNEED</b> or <b>MADV_REMOVE</b> advice value to free a virtual memory area the userfaultfd monitor will receive an event of type <b>UFFD_EVENT_REMOVE</b>.</dd> 
<dt><b>UFFD_FEATURE_EVENT_UNMAP</b> (since Linux 4.11)</dt> 
<dd>If this feature is enabled, when the faulting process unmaps virtual memory either explicitly with <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2), or implicitly during either <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) or <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2), the userfaultfd monitor will receive an event of type <b>UFFD_EVENT_UNMAP</b>.</dd> 
<dt><b>UFFD_FEATURE_MISSING_HUGETLBFS</b> (since Linux 4.11)</dt> 
<dd>If this feature bit is set, the kernel supports registering userfaultfd ranges on hugetlbfs virtual memory areas</dd> 
<dt><b>UFFD_FEATURE_MISSING_SHMEM</b> (since Linux 4.11)</dt> 
<dd>If this feature bit is set, the kernel supports registering userfaultfd ranges on shared memory areas. This includes all kernel shared memory APIs: System V shared memory, <b><a href="/docs/linux/man/5-tmpfs/">tmpfs</a></b>(5), shared mappings of <i>/dev/zero</i>, <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) with the <b>MAP_SHARED</b> flag set, <b><a href="/docs/linux/man/2-memfd_create/">memfd_create</a></b>(2), and so on.</dd> 
<dt><b>UFFD_FEATURE_SIGBUS</b> (since Linux 4.14)</dt> 
<dd>If this feature bit is set, no page-fault events (<b>UFFD_EVENT_PAGEFAULT</b>) will be delivered. Instead, a <b>SIGBUS</b> signal will be sent to the faulting process. Applications using this feature will not require the use of a userfaultfd monitor for processing memory accesses to the regions registered with userfaultfd.</dd> 
<dt><b>UFFD_FEATURE_THREAD_ID</b> (since Linux 4.14)</dt> 
<dd>If this feature bit is set, <i>uffd_msg.pagefault.feat.ptid</i> will be set to the faulted thread ID for each page-fault message.</dd> 
<dt><b>UFFD_FEATURE_PAGEFAULT_FLAG_WP</b> (since Linux 5.10)</dt> 
<dd>If this feature bit is set, userfaultfd supports write-protect faults for anonymous memory. (Note that shmem / hugetlbfs support is indicated by a separate feature.)</dd> 
<dt><b>UFFD_FEATURE_MINOR_HUGETLBFS</b> (since Linux 5.13)</dt> 
<dd>If this feature bit is set, the kernel supports registering userfaultfd ranges in minor mode on hugetlbfs-backed memory areas.</dd> 
<dt><b>UFFD_FEATURE_MINOR_SHMEM</b> (since Linux 5.14)</dt> 
<dd>If this feature bit is set, the kernel supports registering userfaultfd ranges in minor mode on shmem-backed memory areas.</dd> 
<dt><b>UFFD_FEATURE_EXACT_ADDRESS</b> (since Linux 5.18)</dt> 
<dd>If this feature bit is set, <i>uffd_msg.pagefault.address</i> will be set to the exact page-fault address that was reported by the hardware, and will not mask the offset within the page. Note that old Linux versions might indicate the exact address as well, even though the feature bit is not set.</dd> 
<dt><b>UFFD_FEATURE_WP_HUGETLBFS_SHMEM</b> (since Linux 5.19)</dt> 
<dd>If this feature bit is set, userfaultfd supports write-protect faults for hugetlbfs and shmem / tmpfs memory.</dd> 
<dt><b>UFFD_FEATURE_WP_UNPOPULATED</b> (since Linux 6.4)</dt> 
<dd>If this feature bit is set, the kernel will handle anonymous memory the same way as file memory, by allowing the user to write-protect unpopulated page table entries.</dd> 
<dt><b>UFFD_FEATURE_POISON</b> (since Linux 6.6)</dt> 
<dd>If this feature bit is set, the kernel supports resolving faults with the <b>UFFDIO_POISON</b> ioctl.</dd> 
<dt><b>UFFD_FEATURE_WP_ASYNC</b> (since Linux 6.7)</dt> 
<dd>If this feature bit is set, the write protection faults would be asynchronously resolved by the kernel.</dd> 
<dt><b>UFFD_FEATURE_MOVE</b> (since Linux 6.8)</dt> 
<dd>If this feature bit is set, the kernel supports resolving faults with the <b>UFFDIO_MOVE</b> ioctl.</dd> 
<dt><b>UFFD_FEATURE_RWP</b> (since Linux 7.2)</dt> 
<dd>If this feature bit is set, the kernel supports read-write-protection tracking, and the <b>UFFDIO_REGISTER_MODE_RWP</b> registration mode and the <b>UFFDIO_RWPROTECT</b> ioctl become available.</dd> 
<dt><b>UFFD_FEATURE_RWP_ASYNC</b> (since Linux 7.2)</dt> 
<dd>If this feature bit is set, the kernel will resolve read-write-protect faults in place without delivering a notification, automatically restoring page permissions and letting the faulted thread continue. This bit requires <b>UFFD_FEATURE_RWP</b> to be set in the same <b>UFFDIO_API</b> call. The async mode can also be toggled at runtime using the <b><a href="/docs/linux/man/2-uffdio_set_mode/">UFFDIO_SET_MODE</a></b>(2const) ioctl.</dd>
</dl>
<p>The returned <i>argp-&gt;ioctls</i> field can contain the following bits:</p>
<dl> 
<dt><b>1 &lt;&lt; _UFFDIO_API</b></dt> 
<dd>The <b>UFFDIO_API</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_REGISTER</b></dt> 
<dd>The <b>UFFDIO_REGISTER</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_UNREGISTER</b></dt> 
<dd>The <b>UFFDIO_UNREGISTER</b> operation is supported.</dd> 
<dt><b>1 &lt;&lt; _UFFDIO_SET_MODE</b> (since Linux 7.2)</dt> 
<dd>The <b>UFFDIO_SET_MODE</b> operation is supported. This is a file-descriptor-level ioctl and is reported once per userfaultfd, independent of any registered range.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned.</p>
<p>On error, -1 is returned and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>argp</i> refers to an address that is outside the calling process's accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The API version requested in the <i>api</i> field is not supported by this kernel, or the <i>features</i> field passed to the kernel includes feature bits that are not supported by the current kernel version.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>A previous <b>UFFDIO_API</b> call already enabled one or more features for this userfaultfd. Calling <b>UFFDIO_API</b> twice, the first time with no features set, is explicitly allowed as per the two-step feature detection handshake.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The <b>UFFD_FEATURE_EVENT_FORK</b> feature was enabled, but the calling process doesn't have the <b>CAP_SYS_PTRACE</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p> <h2>CAVEATS</h2>
<p>If an error occurs, the kernel may zero the provided <i>uffdio_api</i> structure. The caller should treat its contents as unspecified, and reinitialize it before re-attempting another <b>UFFDIO_API</b> call.</p> <h2>BUGS</h2>
<p>In order to detect available userfault features and enable some subset of those features the userfaultfd file descriptor must be closed after the first <b>UFFDIO_API</b> operation that queries features availability and reopened before the second <b>UFFDIO_API</b> operation that actually enables the desired features.</p> <h2>EXAMPLES</h2>
<p>See <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-userfaultfd/">userfaultfd</a></b>(2)</p>
<p><i>linux.git/Documentation/admin-guide/mm/userfaultfd.rst</i></p>
