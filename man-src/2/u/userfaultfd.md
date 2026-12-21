---

title: "userfaultfd(2)"
name: "userfaultfd"
section: "2"
letter: "u"
url: "/docs/linux/man/2-userfaultfd/"
description: "userfaultfd – create a file descriptor for handling page faults in user space"
---

<p>userfaultfd – create a file descriptor for handling page faults in user space</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;             /* Definition of O_* constants */
#include &lt;sys/syscall.h&gt;       /* Definition of SYS_* constants */
#include &lt;linux/userfaultfd.h&gt; /* Definition of UFFD_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_userfaultfd, int flags);</code></pre><p>Note: glibc provides no wrapper for userfaultfd(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>userfaultfd</b>() creates a new userfaultfd object that can be used for delegation of page-fault handling to a user-space application, and returns a file descriptor that refers to the new object. The new userfaultfd object is configured using <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2).</p>
<p>Once the userfaultfd object is configured, the application can use <b><a href="/docs/linux/man/2-read/">read</a></b>(2) to receive userfaultfd notifications. The reads from userfaultfd may be blocking or non-blocking, depending on the value of <i>flags</i> used for the creation of the userfaultfd or subsequent calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2).</p>
<p>The following values may be bitwise ORed in <i>flags</i> to change the behavior of <b>userfaultfd</b>():</p>
<dl> 
<dt><b>O_CLOEXEC</b></dt> 
<dd>Enable the close-on-exec flag for the new userfaultfd file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><b>O_NONBLOCK</b></dt> 
<dd>Enables non-blocking operation for the userfaultfd object. See the description of the <b>O_NONBLOCK</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><b>UFFD_USER_MODE_ONLY</b></dt> 
<dd>This is an userfaultfd-specific flag that was introduced in Linux 5.11. When set, the userfaultfd object will only be able to handle page faults originated from the user space on the registered regions. When a kernel-originated fault was triggered on the registered range with this userfaultfd, a <b>SIGBUS</b> signal will be delivered.</dd>
</dl>
<p>When the last file descriptor referring to a userfaultfd object is closed, all memory ranges that were registered with the object are unregistered and unread events are flushed.</p>
<p>Userfaultfd supports three modes of registration:</p>
<dl> 
<dt><b>UFFDIO_REGISTER_MODE_MISSING</b> (since Linux 4.10)</dt> 
<dd>When registered with <b>UFFDIO_REGISTER_MODE_MISSING</b> mode, user-space will receive a page-fault notification when a missing page is accessed. The faulted thread will be stopped from execution until the page fault is resolved from user-space by either an <b>UFFDIO_COPY</b> or an <b>UFFDIO_ZEROPAGE</b> ioctl.</dd> 
<dt><b>UFFDIO_REGISTER_MODE_MINOR</b> (since Linux 5.13)</dt> 
<dd>When registered with <b>UFFDIO_REGISTER_MODE_MINOR</b> mode, user-space will receive a page-fault notification when a minor page fault occurs. That is, when a backing page is in the page cache, but page table entries don't yet exist. The faulted thread will be stopped from execution until the page fault is resolved from user-space by an <b>UFFDIO_CONTINUE</b> ioctl.</dd> 
<dt><b>UFFDIO_REGISTER_MODE_WP</b> (since Linux 5.7)</dt> 
<dd>When registered with <b>UFFDIO_REGISTER_MODE_WP</b> mode, user-space will receive a page-fault notification when a write-protected page is written. The faulted thread will be stopped from execution until user-space write-unprotects the page using an <b>UFFDIO_WRITEPROTECT</b> ioctl.</dd> 
<dt><b>UFFDIO_REGISTER_MODE_RWP</b> (since Linux 7.2)</dt> 
<dd>When registered with <b>UFFDIO_REGISTER_MODE_RWP</b> mode, user space will receive a page-fault notification on any access —read or write— to a page present within the range. By default, the faulted thread will be stopped from execution until user space removes the protection using a <b>UFFDIO_RWPROTECT</b> ioctl; if <b>UFFD_FEATURE_RWP_ASYNC</b> was negotiated, the kernel restores access in place and the faulted thread continues without blocking.</dd>
<dd><b>UFFDIO_REGISTER_MODE_RWP</b> and <b>UFFDIO_REGISTER_MODE_WP</b> cannot be combined on the same range; attempting to register with both bits set fails with <b>EINVAL</b>. See the &quot;Userfaultfd read-write-protect mode&quot; section below.</dd></dl>
<p>Multiple modes can be enabled at the same time for the same memory range.</p>
<p>Since Linux 4.14, a userfaultfd page-fault notification can selectively embed faulting thread ID information into the notification. One needs to enable this feature explicitly using the <b>UFFD_FEATURE_THREAD_ID</b> feature bit when initializing the userfaultfd context. By default, thread ID reporting is disabled.</p> <h3>Usage</h3>
<p>The userfaultfd mechanism is designed to allow a thread in a multithreaded program to perform user-space paging for the other threads in the process. When a page fault occurs for one of the regions registered to the userfaultfd object, the faulting thread is put to sleep and an event is generated that can be read via the userfaultfd file descriptor. The fault-handling thread reads events from this file descriptor and services them using the operations described in <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2). When servicing the page fault events, the fault-handling thread can trigger a wake-up for the sleeping thread.</p>
<p>It is possible for the faulting threads and the fault-handling threads to run in the context of different processes. In this case, these threads may belong to different programs, and the program that executes the faulting threads will not necessarily cooperate with the program that handles the page faults. In such non-cooperative mode, the process that monitors userfaultfd and handles page faults needs to be aware of the changes in the virtual memory layout of the faulting process to avoid memory corruption.</p>
<p>Since Linux 4.11, userfaultfd can also notify the fault-handling threads about changes in the virtual memory layout of the faulting process. In addition, if the faulting process invokes <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), the userfaultfd objects associated with the parent may be duplicated into the child process and the userfaultfd monitor will be notified (via the <b>UFFD_EVENT_FORK</b> described below) about the file descriptor associated with the userfault objects created for the child process, which allows the userfaultfd monitor to perform user-space paging for the child process. Unlike page faults which have to be synchronous and require an explicit or implicit wakeup, all other events are delivered asynchronously and the non-cooperative process resumes execution as soon as the userfaultfd manager executes <b><a href="/docs/linux/man/2-read/">read</a></b>(2). The userfaultfd manager should carefully synchronize calls to <b>UFFDIO_COPY</b> with the processing of events.</p>
<p>The current asynchronous model of the event delivery is optimal for single threaded non-cooperative userfaultfd manager implementations.</p>
<p>Since Linux 5.7, userfaultfd is able to do synchronous page dirty tracking using the new write-protect register mode. One should check against the feature bit <b>UFFD_FEATURE_PAGEFAULT_FLAG_WP</b> before using this feature. Similar to the original userfaultfd missing mode, the write-protect mode will generate a userfaultfd notification when the protected page is written. The user needs to resolve the page fault by unprotecting the faulted page and kicking the faulted thread to continue. For more information, please refer to the &quot;Userfaultfd write-protect mode&quot; section.</p>
<p>Since Linux 7.2, userfaultfd can do read-write-protection tracking, which traps every access (read or write) to a page present within a registered range. One should check against the feature bit <b>UFFD_FEATURE_RWP</b> before using this feature, and optionally negotiate <b>UFFD_FEATURE_RWP_ASYNC</b> to have the kernel auto-restore page permissions on fault without delivering a notification. This mode is intended for working-set tracking by VM memory managers and similar callers; cold pages can then be evicted using independent kernel interfaces. For more information, please refer to the &quot;Userfaultfd read-write-protect mode&quot; section.</p> <h3>Userfaultfd operation</h3>
<p>After the userfaultfd object is created with <b>userfaultfd</b>(), the application must enable it using the <b>UFFDIO_API</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation. This operation allows a two-step handshake between the kernel and user space to determine what API version and features the kernel supports, and then to enable those features user space wants. This operation must be performed before any of the other <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations described below (or those operations fail with the <b>EINVAL</b> error).</p>
<p>After a successful <b>UFFDIO_API</b> operation, the application then registers memory address ranges using the <b>UFFDIO_REGISTER</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation. After successful completion of a <b>UFFDIO_REGISTER</b> operation, a page fault occurring in the requested memory range, and satisfying the mode defined at the registration time, will be forwarded by the kernel to the user-space application. The application can then use various (e.g., <b>UFFDIO_COPY</b>, <b>UFFDIO_ZEROPAGE</b>, or <b>UFFDIO_CONTINUE</b>) <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations to resolve the page fault.</p>
<p>Since Linux 4.14, if the application sets the <b>UFFD_FEATURE_SIGBUS</b> feature bit using the <b>UFFDIO_API</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), no page-fault notification will be forwarded to user space. Instead a <b>SIGBUS</b> signal is delivered to the faulting process. With this feature, userfaultfd can be used for robustness purposes to simply catch any access to areas within the registered address range that do not have pages allocated, without having to listen to userfaultfd events. No userfaultfd monitor will be required for dealing with such memory accesses. For example, this feature can be useful for applications that want to prevent the kernel from automatically allocating pages and filling holes in sparse files when the hole is accessed through a memory mapping.</p>
<p>The <b>UFFD_FEATURE_SIGBUS</b> feature is implicitly inherited through <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) if used in combination with <b>UFFD_FEATURE_FORK</b>.</p>
<p>Details of the various <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations can be found in <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2).</p>
<p>Since Linux 4.11, events other than page-fault may enabled during <b>UFFDIO_API</b> operation.</p>
<p>Up to Linux 4.11, userfaultfd can be used only with anonymous private memory mappings. Since Linux 4.11, userfaultfd can be also used with hugetlbfs and shared memory mappings.</p> <h3>Userfaultfd write-protect mode (since Linux 5.7)</h3>
<p>Since Linux 5.7, userfaultfd supports write-protect mode for anonymous memory. The user needs to first check availability of this feature using <b>UFFDIO_API</b> ioctl against the feature bit <b>UFFD_FEATURE_PAGEFAULT_FLAG_WP</b> before using this feature.</p>
<p>Since Linux 5.19, the write-protection mode was also supported on shmem and hugetlbfs memory types. It can be detected with the feature bit <b>UFFD_FEATURE_WP_HUGETLBFS_SHMEM</b>.</p>
<p>To register with userfaultfd write-protect mode, the user needs to initiate the <b>UFFDIO_REGISTER</b> ioctl with mode <b>UFFDIO_REGISTER_MODE_WP</b> set. Note that it is legal to monitor the same memory range with multiple modes. For example, the user can do <b>UFFDIO_REGISTER</b> with the mode set to <b>UFFDIO_REGISTER_MODE_MISSING | UFFDIO_REGISTER_MODE_WP</b>. When there is only <b>UFFDIO_REGISTER_MODE_WP</b> registered, user-space will <i>not</i> receive any notification when a missing page is written. Instead, user-space will receive a write-protect page-fault notification only when an existing but write-protected page got written.</p>
<p>After the <b>UFFDIO_REGISTER</b> ioctl completed with <b>UFFDIO_REGISTER_MODE_WP</b> mode set, the user can write-protect any existing memory within the range using the ioctl <b>UFFDIO_WRITEPROTECT</b> where <i>uffdio_writeprotect.mode</i> should be set to <b>UFFDIO_WRITEPROTECT_MODE_WP</b>.</p>
<p>When a write-protect event happens, user-space will receive a page-fault notification whose <i>uffd_msg.pagefault.flags</i> will be with <b>UFFD_PAGEFAULT_FLAG_WP</b> flag set. Note: since only writes can trigger this kind of fault, write-protect notifications will always have the <b>UFFD_PAGEFAULT_FLAG_WRITE</b> bit set along with the <b>UFFD_PAGEFAULT_FLAG_WP</b> bit.</p>
<p>To resolve a write-protection page fault, the user should initiate another <b>UFFDIO_WRITEPROTECT</b> ioctl, whose <i>uffd_msg.pagefault.flags</i> should have the flag <b>UFFDIO_WRITEPROTECT_MODE_WP</b> cleared upon the faulted page or range.</p> <h3>Userfaultfd minor fault mode (since Linux 5.13)</h3>
<p>Since Linux 5.13, userfaultfd supports minor fault mode. In this mode, fault messages are produced not for major faults (where the page was missing), but rather for minor faults, where a page exists in the page cache, but the page table entries are not yet present. The user needs to first check availability of this feature using the <b>UFFDIO_API</b> ioctl with the appropriate feature bits set before using this feature: <b>UFFD_FEATURE_MINOR_HUGETLBFS</b> since Linux 5.13, or <b>UFFD_FEATURE_MINOR_SHMEM</b> since Linux 5.14.</p>
<p>To register with userfaultfd minor fault mode, the user needs to initiate the <b>UFFDIO_REGISTER</b> ioctl with mode <b>UFFD_REGISTER_MODE_MINOR</b> set.</p>
<p>When a minor fault occurs, user-space will receive a page-fault notification whose <i>uffd_msg.pagefault.flags</i> will have the <b>UFFD_PAGEFAULT_FLAG_MINOR</b> flag set.</p>
<p>To resolve a minor page fault, the handler should decide whether or not the existing page contents need to be modified first. If so, this should be done in-place via a second, non-userfaultfd-registered mapping to the same backing page (e.g., by mapping the shmem or hugetlbfs file twice). Once the page is considered &quot;up to date&quot;, the fault can be resolved by initiating an <b>UFFDIO_CONTINUE</b> ioctl, which installs the page table entries and (by default) wakes up the faulting thread(s).</p>
<p>Minor fault mode supports only hugetlbfs-backed (since Linux 5.13) and shmem-backed (since Linux 5.14) memory.</p> <h3>Userfaultfd read-write-protect mode (since Linux 7.2)</h3>
<p>Since Linux 7.2, userfaultfd supports read-write-protect mode. Unlike write-protect mode, every access —read or write— to a protected page generates a userfaultfd notification. It works on anonymous, shmem, and hugetlbfs mappings.</p>
<p>The user needs to first check availability of this feature using the <b>UFFDIO_API</b> ioctl against the feature bit <b>UFFD_FEATURE_RWP</b> before using this mode. See <b>UFFDIO_API</b>(2const) for the recommended discovery sequence.</p>
<p>To register with userfaultfd read-write-protect mode, the user needs to initiate the <b>UFFDIO_REGISTER</b> ioctl with mode <b>UFFDIO_REGISTER_MODE_RWP</b> set. <b>UFFDIO_REGISTER_MODE_RWP</b> cannot be combined with <b>UFFDIO_REGISTER_MODE_WP</b>; however it can be combined with <b>UFFDIO_REGISTER_MODE_MISSING</b> when the caller also wants notifications for fresh page populations.</p>
<p>After registration, the user can read-write-protect any existing memory within the range using the <b>UFFDIO_RWPROTECT</b> ioctl where <i>uffdio_rwprotect.mode</i> is set to <b>UFFDIO_RWPROTECT_MODE_RWP</b>. Read-write protection only affects pages that are currently populated in the range; unpopulated addresses remain unpopulated and fall through to the normal missing-page path on first access.</p>
<p>For anonymous mappings, protection is preserved across page reclaim (the marker rides on the swap entry) and migration. For shmem and file-backed mappings, protection is dropped when the backing page is reclaimed and must be re-armed by the caller. Protection is also <i>not</i> preserved across operations that explicitly drop the underlying page: <b>MADV_DONTNEED</b> on anonymous memory, hole-punch on shmem, truncation of a file mapping. Callers must re-arm the range with <b>UFFDIO_RWPROTECT</b> after any such operation.</p>
<p>When an access fault happens against a protected page, user space will receive a page-fault notification whose <i>uffd_msg.pagefault.flags</i> field has the <b>UFFD_PAGEFAULT_FLAG_RWP</b> bit set.</p>
<p>To resolve a read-write-protect page fault, the user initiates another <b>UFFDIO_RWPROTECT</b> ioctl whose <i>uffdio_rwprotect.mode</i> has the <b>UFFDIO_RWPROTECT_MODE_RWP</b> flag cleared. This restores the original VMA permissions on the affected pages and wakes any blocked threads (unless <b>UFFDIO_RWPROTECT_MODE_DONTWAKE</b> is also set).</p>
<p>If <b>UFFD_FEATURE_RWP_ASYNC</b> was negotiated alongside <b>UFFD_FEATURE_RWP</b>, the kernel resolves access faults in place without delivering a notification: page permissions are restored automatically and the faulting thread continues. Callers can later reconstruct which pages were touched by inspecting the <b>PAGE_IS_ACCESSED</b> bit returned by the <b>PAGEMAP_SCAN</b> ioctl described in <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2) and <i>Documentation/admin-guide/mm/pagemap.rst</i> in the Linux kernel source.</p>
<p>The async mode can be toggled at runtime using the <b>UFFDIO_SET_MODE</b> ioctl, which lets a single userfaultfd switch between async detection and synchronous eviction without re-registering the range.</p> <h3>Reading from the userfaultfd structure</h3>
<p>Each <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from the userfaultfd file descriptor returns one or more <i>uffd_msg</i> structures, each of which describes a page-fault event or an event required for the non-cooperative userfaultfd usage:</p>

<pre>struct uffd_msg {
    __u8  event;            /* Type of event */
    ...
    union {
        struct {
            __u64 flags;    /* Flags describing fault */
            __u64 address;  /* Faulting address */
            union {
                __u32 ptid; /* Thread ID of the fault */
            } feat;
        } pagefault;
        struct {            /* Since Linux 4.11 */
            __u32 ufd;      /* Userfault file descriptor
                               of the child process */
        } fork;
        struct {            /* Since Linux 4.11 */
            __u64 from;     /* Old address of remapped area */
            __u64 to;       /* New address of remapped area */
            __u64 len;      /* Original mapping size */
        } remap;
        struct {            /* Since Linux 4.11 */
            __u64 start;    /* Start address of removed area */
            __u64 end;      /* End address of removed area */
        } remove;
        ...
    } arg;
    /* Padding fields omitted */
} __packed;
</pre><p>If multiple events are available and the supplied buffer is large enough, <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns as many events as will fit in the supplied buffer. If the buffer supplied to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) is smaller than the size of the <i>uffd_msg</i> structure, the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) fails with the error <b>EINVAL</b>.</p>
<p>The fields set in the <i>uffd_msg</i> structure are as follows:</p>
<dl> 
<dt><i>event</i></dt> 
<dd>The type of event. Depending of the event type, different fields of the <i>arg</i> union represent details required for the event processing. The non-page-fault events are generated only when appropriate feature is enabled during API handshake with <b>UFFDIO_API</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2).</dd>
<dd>The following values can appear in the <i>event</i> field:</dd></dl> <dl> 
<dt><b>UFFD_EVENT_PAGEFAULT</b> (since Linux 4.3)</dt> 
<dd>A page-fault event. The page-fault details are available in the <i>pagefault</i> field.</dd> 
<dt><b>UFFD_EVENT_FORK</b> (since Linux 4.11)</dt> 
<dd>Generated when the faulting process invokes <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) (or <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) without the <b>CLONE_VM</b> flag). The event details are available in the <i>fork</i> field.</dd> 
<dt><b>UFFD_EVENT_REMAP</b> (since Linux 4.11)</dt> 
<dd>Generated when the faulting process invokes <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2). The event details are available in the <i>remap</i> field.</dd> 
<dt><b>UFFD_EVENT_REMOVE</b> (since Linux 4.11)</dt> 
<dd>Generated when the faulting process invokes <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) with <b>MADV_DONTNEED</b> or <b>MADV_REMOVE</b> advice. The event details are available in the <i>remove</i> field.</dd> 
<dt><b>UFFD_EVENT_UNMAP</b> (since Linux 4.11)</dt> 
<dd>Generated when the faulting process unmaps a memory range, either explicitly using <b><a href="/docs/linux/man/2-munmap/">munmap</a></b>(2) or implicitly during <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) or <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2). The event details are available in the <i>remove</i> field.</dd>
</dl> <dl> 
<dt><i>pagefault.address</i></dt> 
<dd>The address that triggered the page fault.</dd> 
<dt><i>pagefault.flags</i></dt> 
<dd>A bit mask of flags that describe the event. For <b>UFFD_EVENT_PAGEFAULT</b>, the following flag may appear:</dd>
</dl> <dl> 
<dt><b>UFFD_PAGEFAULT_FLAG_WP</b></dt> 
<dd>If this flag is set, then the fault was a write-protect fault.</dd> 
<dt><b>UFFD_PAGEFAULT_FLAG_MINOR</b></dt> 
<dd>If this flag is set, then the fault was a minor fault.</dd> 
<dt><b>UFFD_PAGEFAULT_FLAG_RWP</b> (since Linux 7.2)</dt> 
<dd>If this flag is set, then the fault was a read-write-protect fault.</dd> 
<dt><b>UFFD_PAGEFAULT_FLAG_WRITE</b></dt> 
<dd>If this flag is set, then the fault was a write fault.</dd>
</dl>
<p>If neither <b>UFFD_PAGEFAULT_FLAG_WP</b>, <b>UFFD_PAGEFAULT_FLAG_MINOR</b>, nor <b>UFFD_PAGEFAULT_FLAG_RWP</b> are set, then the fault was a missing fault.</p> <dl> 
<dt><i>pagefault.feat.pid</i></dt> 
<dd>The thread ID that triggered the page fault.</dd> 
<dt><i>fork.ufd</i></dt> 
<dd>The file descriptor associated with the userfault object created for the child created by <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2).</dd> 
<dt><i>remap.from</i></dt> 
<dd>The original address of the memory range that was remapped using <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2).</dd> 
<dt><i>remap.to</i></dt> 
<dd>The new address of the memory range that was remapped using <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2).</dd> 
<dt><i>remap.len</i></dt> 
<dd>The original size of the memory range that was remapped using <b><a href="/docs/linux/man/2-mremap/">mremap</a></b>(2).</dd> 
<dt><i>remove.start</i></dt> 
<dd>The start address of the memory range that was freed using <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) or unmapped</dd> 
<dt><i>remove.end</i></dt> 
<dd>The end address of the memory range that was freed using <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2) or unmapped</dd>
</dl>
<p>A <b><a href="/docs/linux/man/2-read/">read</a></b>(2) on a userfaultfd file descriptor can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The userfaultfd object has not yet been enabled using the <b>UFFDIO_API</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation</dd>
</dl>
<p>If the <b>O_NONBLOCK</b> flag is enabled in the associated open file description, the userfaultfd file descriptor can be monitored with <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7). When events are available, the file descriptor indicates as readable. If the <b>O_NONBLOCK</b> flag is not enabled, then <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) (always) indicates the file as having a <b>POLLERR</b> condition, and <b><a href="/docs/linux/man/2-select/">select</a></b>(2) indicates the file descriptor as both readable and writable.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>userfaultfd</b>() returns a new file descriptor that refers to the userfaultfd object. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An unsupported value was specified in <i>flags</i>.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient kernel memory was available.</dd> 
<dt><b>EPERM</b> (since Linux 5.2)</dt> 
<dd>The caller is not privileged (does not have the <b>CAP_SYS_PTRACE</b> capability in the initial user namespace), and <i>/proc/sys/vm/unprivileged_userfaultfd</i> has the value 0.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 4.3.</p>
<p>Support for hugetlbfs and shared memory areas and non-page-fault events was added in Linux 4.11</p>
<p>Read-write-protect mode (<b>UFFDIO_REGISTER_MODE_RWP</b>, <b>UFFD_FEATURE_RWP</b>, <b>UFFDIO_RWPROTECT</b>) was added in Linux 7.2, together with <b>UFFD_FEATURE_RWP_ASYNC</b> and the <b>UFFDIO_SET_MODE</b> runtime mode toggle.</p> <h2>NOTES</h2>
<p>The userfaultfd mechanism can be used as an alternative to traditional user-space paging techniques based on the use of the <b>SIGSEGV</b> signal and <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2). It can also be used to implement lazy restore for checkpoint/restore mechanisms, as well as post-copy migration to allow (nearly) uninterrupted execution when transferring virtual machines and Linux containers from one host to another.</p> <h2>BUGS</h2>
<p>If the <b>UFFD_FEATURE_EVENT_FORK</b> is enabled and a system call from the <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) family is interrupted by a signal or failed, a stale userfaultfd descriptor might be created. In this case, a spurious <b>UFFD_EVENT_FORK</b> will be delivered to the userfaultfd monitor.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of the userfaultfd mechanism. The program creates two threads, one of which acts as the page-fault handler for the process, for the pages in a demand-page zero region created using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</p>
<p>The program takes one command-line argument, which is the number of pages that will be created in a mapping whose page faults will be handled via userfaultfd. After creating a userfaultfd object, the program then creates an anonymous private mapping of the specified size and registers the address range of that mapping using the <b>UFFDIO_REGISTER</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation. The program then creates a second thread that will perform the task of handling page faults.</p>
<p>The main thread then walks through the pages of the mapping fetching bytes from successive pages. Because the pages have not yet been accessed, the first access of a byte in each page will trigger a page-fault event on the userfaultfd file descriptor.</p>
<p>Each of the page-fault events is handled by the second thread, which sits in a loop processing input from the userfaultfd file descriptor. In each loop iteration, the second thread first calls <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) to check the state of the file descriptor, and then reads an event from the file descriptor. All such events should be <b>UFFD_EVENT_PAGEFAULT</b> events, which the thread handles by copying a page of data into the faulting region using the <b>UFFDIO_COPY</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operation.</p>
<p>The following is an example of what we see when running the program:</p>

<pre>$<b> ./userfaultfd_demo 3</b>;
Address returned by mmap() = 0x7fd30106c000
fault_handler_thread():
    poll() returns: nready = 1; POLLIN = 1; POLLERR = 0
    UFFD_EVENT_PAGEFAULT event: flags = 0; address = 7fd30106c00f
        (uffdio_copy.copy returned 4096)
Read address 0x7fd30106c00f in main(): A
Read address 0x7fd30106c40f in main(): A
Read address 0x7fd30106c80f in main(): A
Read address 0x7fd30106cc0f in main(): A
fault_handler_thread():
    poll() returns: nready = 1; POLLIN = 1; POLLERR = 0
    UFFD_EVENT_PAGEFAULT event: flags = 0; address = 7fd30106d00f
        (uffdio_copy.copy returned 4096)
Read address 0x7fd30106d00f in main(): B
Read address 0x7fd30106d40f in main(): B
Read address 0x7fd30106d80f in main(): B
Read address 0x7fd30106dc0f in main(): B
fault_handler_thread():
    poll() returns: nready = 1; POLLIN = 1; POLLERR = 0
    UFFD_EVENT_PAGEFAULT event: flags = 0; address = 7fd30106e00f
        (uffdio_copy.copy returned 4096)
Read address 0x7fd30106e00f in main(): C
Read address 0x7fd30106e40f in main(): C
Read address 0x7fd30106e80f in main(): C
Read address 0x7fd30106ec0f in main(): C
</pre><h3>Program source</h3>

<pre>/* userfaultfd_demo.c
   Licensed under the GNU General Public License version 2 or later.
*/
#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;linux/userfaultfd.h&gt;
#include &lt;poll.h&gt;
#include &lt;pthread.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;unistd.h&gt;
static int page_size;
static void *
fault_handler_thread(void *arg)
{
    long  uffd;   /* userfaultfd file descriptor */
    static int      fault_cnt = 0; /* Number of faults so far handled */
    static char     *page = NULL;
    static struct uffd_msg  msg;  /* Data read from userfaultfd */
    uffd = (long) arg;
    /* Create a page that will be copied into the faulting region.  */
    if (page == NULL) {
        page = mmap(NULL, page_size, PROT_READ | PROT_WRITE,
                    MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
        if (page == MAP_FAILED)
            err(EXIT_FAILURE, &quot;mmap&quot;);
    }
    /* Loop, handling incoming events on the userfaultfd
       file descriptor.  */
    for (;;) {
        int                 nready;
        ssize_t             nread;
        struct pollfd       pollfd;
        struct uffdio_copy  uffdio_copy;
        /* See what poll() tells us about the userfaultfd.  */
        pollfd.fd = uffd;
        pollfd.events = POLLIN;
        nready = poll(&amp;pollfd, 1, -1);
        if (nready == -1)
            err(EXIT_FAILURE, &quot;poll&quot;);
        printf(&quot;\nfault_handler_thread():\n&quot;);
        printf(&quot;    poll() returns: nready = %d; &quot;
               &quot;POLLIN = %d; POLLERR = %d\n&quot;, nready,
               (pollfd.revents &amp; POLLIN) != 0,
               (pollfd.revents &amp; POLLERR) != 0);
        /* Read an event from the userfaultfd.  */
        nread = read(uffd, &amp;msg, sizeof(msg));
        if (nread == 0) {
            printf(&quot;EOF on userfaultfd!\n&quot;);
            exit(EXIT_FAILURE);
        }
        if (nread == -1)
            err(EXIT_FAILURE, &quot;read&quot;);
        /* We expect only one kind of event; verify that assumption.  */
        if (msg.event != UFFD_EVENT_PAGEFAULT) {
            fprintf(stderr, &quot;Unexpected event on userfaultfd\n&quot;);
            exit(EXIT_FAILURE);
        }
        /* Display info about the page-fault event.  */
        printf(&quot;    UFFD_EVENT_PAGEFAULT event: &quot;);
        printf(&quot;flags = %w64x; &quot;, msg.arg.pagefault.flags);
        printf(&quot;address = %w64x\n&quot;, msg.arg.pagefault.address);
        /* Copy the page pointed to by 'page' into the faulting
           region.  Vary the contents that are copied in, so that it
           is more obvious that each fault is handled separately.  */
        memset(page, 'A' + fault_cnt % 20, page_size);
        fault_cnt++;
        uffdio_copy.src = (unsigned long) page;
        /* We need to handle page faults in units of pages(!).
           So, round faulting address down to page boundary.  */
        uffdio_copy.dst = (unsigned long) msg.arg.pagefault.address &amp;
                                           ~(page_size - 1);
        uffdio_copy.len = page_size;
        uffdio_copy.mode = 0;
        uffdio_copy.copy = 0;
        if (ioctl(uffd, UFFDIO_COPY, &amp;uffdio_copy) == -1)
            err(EXIT_FAILURE, &quot;ioctl-UFFDIO_COPY&quot;);
        printf(&quot;        (uffdio_copy.copy returned %w64d)\n&quot;,
               uffdio_copy.copy);
    }
}
int
main(int argc, char *argv[])
{
    int        s;
    char       *addr;   /* Start of region handled by userfaultfd */
    long       uffd;    /* userfaultfd file descriptor */
    size_t     size, i;  /* Size of region handled by userfaultfd */
    pthread_t  thr;     /* ID of thread that handles page faults */
    struct uffdio_api       uffdio_api;
    struct uffdio_register  uffdio_register;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s num-pages\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    page_size = sysconf(_SC_PAGE_SIZE);
    size = strtoull(argv[1], NULL, 0) * page_size;
    /* Create and enable userfaultfd object.  */
    uffd = syscall(SYS_userfaultfd, O_CLOEXEC | O_NONBLOCK);
    if (uffd == -1)
        err(EXIT_FAILURE, &quot;userfaultfd&quot;);
    /* NOTE: Two-step feature handshake is not needed here, since this
       example doesn't require any specific features.
       Programs that *do* should call UFFDIO_API twice: once with
       `features = 0` to detect features supported by this kernel, and
       again with the subset of features the program actually wants to
       enable.  */
    uffdio_api.api = UFFD_API;
    uffdio_api.features = 0;
    if (ioctl(uffd, UFFDIO_API, &amp;uffdio_api) == -1)
        err(EXIT_FAILURE, &quot;ioctl-UFFDIO_API&quot;);
    /* Create a private anonymous mapping.  The memory will be
       demand-zero paged--that is, not yet allocated.  When we
       actually touch the memory, it will be allocated via
       the userfaultfd.  */
    addr = mmap(NULL, size, PROT_READ | PROT_WRITE,
                MAP_PRIVATE | MAP_ANONYMOUS, -1, 0);
    if (addr == MAP_FAILED)
        err(EXIT_FAILURE, &quot;mmap&quot;);
    printf(&quot;Address returned by mmap() = %p\n&quot;, addr);
    /* Register the memory range of the mapping we just created for
       handling by the userfaultfd object.  In mode, we request to track
       missing pages (i.e., pages that have not yet been faulted in).  */
    uffdio_register.range.start = (unsigned long) addr;
    uffdio_register.range.len = size;
    uffdio_register.mode = UFFDIO_REGISTER_MODE_MISSING;
    if (ioctl(uffd, UFFDIO_REGISTER, &amp;uffdio_register) == -1)
        err(EXIT_FAILURE, &quot;ioctl-UFFDIO_REGISTER&quot;);
    /* Create a thread that will process the userfaultfd events.  */
    s = pthread_create(&amp;thr, NULL, fault_handler_thread, (void *) uffd);
    if (s != 0) {
        errc(EXIT_FAILURE, s, &quot;pthread_create&quot;);
    }
    /* Main thread now touches memory in the mapping, touching
       locations 1024 bytes apart.  This will trigger userfaultfd
       events for all pages in the region.  */
    i = 0xf;    /* Ensure that faulting address is not on a page
                   boundary, in order to test that we correctly
                   handle that case in fault_handling_thread().  */
    while (i &lt; size) {
        char  c;
        c = addr[i];
        printf(&quot;Read address %p in %s(): &quot;, addr + i, __func__);
        printf(&quot;%c\n&quot;, c);
        i += 1024;
        usleep(100000);         /* Slow things down a little */
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_userfaultfd/">ioctl_userfaultfd</a></b>(2), <b><a href="/docs/linux/man/2-madvise/">madvise</a></b>(2), <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)</p>
<p><i>Documentation/admin-guide/mm/userfaultfd.rst</i> in the Linux kernel source tree</p>
