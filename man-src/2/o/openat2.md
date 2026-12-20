---

title: "openat2(2)"
name: "openat2"
section: "2"
letter: "o"
url: "/docs/linux/man/2-openat2/"
description: "openat2 – open and possibly create a file (extended)"
---

<p>openat2 &#8211; open and possibly create a file (extended)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>,&#160;<i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fcntl.h&gt;          /* Definition of O_* and S_* constants */
#include &lt;linux/openat2.h&gt;  /* Definition of RESOLVE_* constants */
#include &lt;sys/syscall.h&gt;    /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
long syscall(SYS_openat2, int dirfd, const char *path,
             struct open_how *how, size_t size);</code></pre><p>Note: glibc provides no wrapper for openat2(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>The <b>openat2</b>() system call is an extension of <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) and provides a superset of its functionality.</p>
<p>The <b>openat2</b>() system call opens the file specified by <i>path</i>. If the specified file does not exist, it may optionally (if <b>O_CREAT</b> is specified in <i>how.flags</i>) be created.</p>
<p>As with <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), if <i>path</i> is relative, then it is interpreted relative to the directory referred to by the file descriptor <i>dirfd</i> (or the current working directory of the calling process, if <i>dirfd</i> is the special value <b>AT_FDCWD</b>). If <i>path</i> is absolute, then <i>dirfd</i> is ignored (unless <i>how.resolve</i> contains <b>RESOLVE_IN_ROOT</b>, in which case <i>path</i> is resolved relative to <i>dirfd</i>).</p>
<p>Rather than taking a single <i>flags</i> argument, an extensible structure (<i>how</i>) is passed to allow for future extensions. The <i>size</i> argument must be specified as <i>sizeof(struct open_how)</i>.</p> <h3>The open_how structure</h3>
<p>The <i>how</i> argument specifies how <i>path</i> should be opened, and acts as a superset of the <i>flags</i> and <i>mode</i> arguments to <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2). This argument is a pointer to an <i>open_how</i> structure, described in <b>open_how</b>(2type).</p>
<p>Any future extensions to <b>openat2</b>() will be implemented as new fields appended to the <i>open_how</i> structure, with a zero value in a new field resulting in the kernel behaving as though that extension field was not present. Therefore, the caller <i>must</i> zero-fill this structure on initialization. (See the &quot;Extensibility&quot; section of the <b>NOTES</b> for more detail on why this is necessary.)</p>
<p>The fields of the <i>open_how</i> structure are as follows:</p>
<dl> <dt><i>flags</i></dt> <dd>This field specifies the file creation and file status flags to use when opening the file. All of the <b>O_*</b> flags defined for <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) are valid <b>openat2</b>() flag values.</dd>
</dl>
<dl>  <dd>Whereas <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) ignores unknown bits in its <i>flags</i> argument, <b>openat2</b>() returns an error if unknown or conflicting flags are specified in <i>how.flags</i>.</dd>  <dd><b>openat2</b>() also supports the below additional flags:</dd>
</dl>
<p>
<dl> <dt><b>OPENAT2_REGULAR</b> (since Linux 7.2)</dt> <dd>Open the file specified by <i>path</i> only if it is a regular file.</dd>
</dl>
</p>
<dl> <dt><i>mode</i></dt> <dd>This field specifies the mode for the new file, with identical semantics to the <i>mode</i> argument of <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2).</dd>
</dl>
<dl>  <dd>Whereas <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) ignores bits other than those in the range <i>07777</i> in its <i>mode</i> argument, <b>openat2</b>() returns an error if <i>how.mode</i> contains bits other than <i>07777</i>. Similarly, an error is returned if <b>openat2</b>() is called with a nonzero <i>how.mode</i> and <i>how.flags</i> does not contain <b>O_CREAT</b> or <b>O_TMPFILE</b>.</dd>
</dl>
<dl> <dt><i>resolve</i></dt> <dd>This is a bit-mask of flags that modify the way in which <b>all</b> components of <i>path</i> will be resolved. (See <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7) for background information.)</dd>
</dl>
<dl>  <dd>The primary use case for these flags is to allow trusted programs to restrict how untrusted paths (or paths inside untrusted directories) are resolved. The full list of <i>resolve</i> flags is as follows:</dd>
</dl>
<p>
<dl> <dt><b>RESOLVE_BENEATH</b></dt> <dd>Do not permit the path resolution to succeed if any component of the resolution is not a descendant of the directory indicated by <i>dirfd</i>. This causes absolute symbolic links (and absolute values of <i>path</i>) to be rejected.</dd>
</dl>
<dl>  <dd>Currently, this flag also disables magic-link resolution (see below). However, this may change in the future. Therefore, to ensure that magic links are not resolved, the caller should explicitly specify <b>RESOLVE_NO_MAGICLINKS</b>.</dd>
</dl>
<dl> <dt><b>RESOLVE_IN_ROOT</b></dt> <dd>Treat the directory referred to by <i>dirfd</i> as the root directory while resolving <i>path</i>. Absolute symbolic links are interpreted relative to <i>dirfd</i>. If a prefix component of <i>path</i> equates to <i>dirfd</i>, then an immediately following <i>..</i> component likewise equates to <i>dirfd</i> (just as <i>/..</i> is traditionally equivalent to <i>/</i>). If <i>path</i> is absolute, it is also interpreted relative to <i>dirfd</i>.</dd>
</dl>
<dl>  <dd>The effect of this flag is as though the calling process had used <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) to (temporarily) modify its root directory (to the directory referred to by <i>dirfd</i>). However, unlike <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) (which changes the filesystem root permanently for a process), <b>RESOLVE_IN_ROOT</b> allows a program to efficiently restrict path resolution on a per-open basis.</dd>  <dd>Currently, this flag also disables magic-link resolution. However, this may change in the future. Therefore, to ensure that magic links are not resolved, the caller should explicitly specify <b>RESOLVE_NO_MAGICLINKS</b>.</dd>
</dl>
<dl> <dt><b>RESOLVE_NO_MAGICLINKS</b></dt> <dd>Disallow all magic-link resolution during path resolution.</dd>
</dl>
<dl>  <dd>Magic links are symbolic link-like objects that are most notably found in <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5); examples include <i>/proc/</i>pid<i>/exe</i> and <i>/proc/</i>pid<i>/fd/*</i>. (See <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7) for more details.)</dd>  <dd>Unknowingly opening magic links can be risky for some applications. Examples of such risks include the following:</dd>
</dl>
<p>
<dl> <dt>&#8226;</dt> <dd>If the process opening a pathname is a controlling process that currently has no controlling terminal (see <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)), then opening a magic link inside <i>/proc/</i>pid<i>/fd</i> that happens to refer to a terminal would cause the process to acquire a controlling terminal.</dd> <dt>&#8226;</dt> <dd>In a containerized environment, a magic link inside <i>/proc</i> may refer to an object outside the container, and thus may provide a means to escape from the container.</dd>
</dl>
</p>
<dl>  <dd>Because of such risks, an application may prefer to disable magic link resolution using the <b>RESOLVE_NO_MAGICLINKS</b> flag.</dd>  <dd>If the trailing component (i.e., basename) of <i>path</i> is a magic link, <i>how.resolve</i> contains <b>RESOLVE_NO_MAGICLINKS</b>, and <i>how.flags</i> contains both <b>O_PATH</b> and <b>O_NOFOLLOW</b>, then an <b>O_PATH</b> file descriptor referencing the magic link will be returned.</dd>
</dl>
<dl> <dt><b>RESOLVE_NO_SYMLINKS</b></dt> <dd>Disallow resolution of symbolic links during path resolution. This option implies <b>RESOLVE_NO_MAGICLINKS</b>.</dd>
</dl>
<dl>  <dd>If the trailing component (i.e., basename) of <i>path</i> is a symbolic link, <i>how.resolve</i> contains <b>RESOLVE_NO_SYMLINKS</b>, and <i>how.flags</i> contains both <b>O_PATH</b> and <b>O_NOFOLLOW</b>, then an <b>O_PATH</b> file descriptor referencing the symbolic link will be returned.</dd>  <dd>Note that the effect of the <b>RESOLVE_NO_SYMLINKS</b> flag, which affects the treatment of symbolic links in all of the components of <i>path</i>, differs from the effect of the <b>O_NOFOLLOW</b> file creation flag (in <i>how.flags</i>), which affects the handling of symbolic links only in the final component of <i>path</i>.</dd>  <dd>Applications that employ the <b>RESOLVE_NO_SYMLINKS</b> flag are encouraged to make its use configurable (unless it is used for a specific security purpose), as symbolic links are very widely used by end-users. Setting this flag indiscriminately&#8212;i.e., for purposes not specifically related to security&#8212;for all uses of <b>openat2</b>() may result in spurious errors on previously functional systems. This may occur if, for example, a system pathname that is used by an application is modified (e.g., in a new distribution release) so that a pathname component (now) contains a symbolic link.</dd>
</dl>
<dl> <dt><b>RESOLVE_NO_XDEV</b></dt> <dd>Disallow traversal of mount points during path resolution (including all bind mounts). Consequently, <i>path</i> must either be on the same mount as the directory referred to by <i>dirfd</i>, or on the same mount as the current working directory if <i>dirfd</i> is specified as <b>AT_FDCWD</b>.</dd>
</dl>
<dl>  <dd>Applications that employ the <b>RESOLVE_NO_XDEV</b> flag are encouraged to make its use configurable (unless it is used for a specific security purpose), as bind mounts are widely used by end-users. Setting this flag indiscriminately&#8212;i.e., for purposes not specifically related to security&#8212;for all uses of <b>openat2</b>() may result in spurious errors on previously functional systems. This may occur if, for example, a system pathname that is used by an application is modified (e.g., in a new distribution release) so that a pathname component (now) contains a bind mount.</dd>
</dl>
<dl> <dt><b>RESOLVE_CACHED</b> (since Linux 5.12)</dt> <dd>Make the open operation fail unless all path components are already present in the kernel's lookup cache. If any kind of revalidation or I/O is needed to satisfy the lookup, <b>openat2</b>() fails with the error <b>EAGAIN</b>. This is useful in providing a fast-path open that can be performed without resorting to thread offload, or other mechanisms that an application might use to offload slower operations.</dd>
</dl>
</p>
<dl>  <dd>If any bits other than those listed above are set in <i>how.resolve</i>, an error is returned.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a new file descriptor is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The set of errors returned by <b>openat2</b>() includes all of the errors returned by <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), as well as the following additional errors:</p>
<dl> <dt><b>E2BIG</b></dt> <dd>An extension that this kernel does not support was specified in <i>how</i>. (See the &quot;Extensibility&quot; section of <b>NOTES</b> for more detail on how extensions are handled.)</dd> <dt><b>EAGAIN</b></dt> <dd><i>how.resolve</i> contains either <b>RESOLVE_IN_ROOT</b> or <b>RESOLVE_BENEATH</b>, and the kernel could not ensure that a &quot;..&quot; component didn't escape (due to a race condition or potential attack). The caller may choose to retry the <b>openat2</b>() call.</dd> <dt><b>EAGAIN</b></dt> <dd><b>RESOLVE_CACHED</b> was set, and the open operation cannot be performed using only cached information. The caller should retry without <b>RESOLVE_CACHED</b> set in <i>how.resolve</i>.</dd> <dt><b>EINVAL</b></dt> <dd>An unknown flag or invalid value was specified in <i>how</i>.</dd> <dt><b>EINVAL</b></dt> <dd><i>mode</i> is nonzero, but <i>how.flags</i> does not contain <b>O_CREAT</b> or <b>O_TMPFILE</b>.</dd> <dt><b>EINVAL</b></dt> <dd><i>size</i> was smaller than any known version of <i>struct open_how</i>.</dd> <dt><b>ELOOP</b></dt> <dd><i>how.resolve</i> contains <b>RESOLVE_NO_SYMLINKS</b>, and one of the path components was a symbolic link (or magic link).</dd> <dt><b>ELOOP</b></dt> <dd><i>how.resolve</i> contains <b>RESOLVE_NO_MAGICLINKS</b>, and one of the path components was a magic link.</dd> <dt><b>EXDEV</b></dt> <dd><i>how.resolve</i> contains either <b>RESOLVE_IN_ROOT</b> or <b>RESOLVE_BENEATH</b>, and an escape from the root during path resolution was detected.</dd> <dt><b>EXDEV</b></dt> <dd><i>how.resolve</i> contains <b>RESOLVE_NO_XDEV</b>, and a path component crosses a mount point.</dd> <dt><b>EFTYPE</b></dt> <dd><i>how.flags</i> contains <b>OPENAT2_REGULAR</b> flag and the path is not a regular file.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 5.6.</p>
<p>The semantics of <b>RESOLVE_BENEATH</b> were modeled after FreeBSD's <b>O_BENEATH</b>, but avoided a well-known correctness bug in FreeBSD's implementation that rendered it effectively insecure. Later, FreeBSD 13 introduced <b>O_RESOLVE_BENEATH</b> to replace the insecure <b>O_BENEATH</b>. FreeBSD's <b>O_RESOLVE_BENEATH</b> semantics are based on Linux's <b>RESOLVE_BENEATH</b> and the two are now functionally equivalent.</p> <h2>NOTES</h2> <h3>Extensibility</h3>
<p>In order to allow for future extensibility, <b>openat2</b>() requires the user-space application to specify the size of the <i>open_how</i> structure that it is passing. By providing this information, it is possible for <b>openat2</b>() to provide both forwards- and backwards-compatibility, with <i>size</i> acting as an implicit version number. (Because new extension fields will always be appended, the structure size will always increase.) This extensibility design is very similar to other system calls such as <b><a href="/docs/linux/man/2-sched_setattr/">sched_setattr</a></b>(2), <b><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></b>(2), and <b><a href="/docs/linux/man/2-clone3/">clone3</a></b>(2).</p>
<p>If we let <i>usize</i> be the size of the structure as specified by the user-space application, and <i>ksize</i> be the size of the structure which the kernel supports, then there are three cases to consider:</p>
<dl> <dt>&#8226;</dt> <dd>If <i>ksize</i> equals <i>usize</i>, then there is no version mismatch and <i>how</i> can be used verbatim.</dd> <dt>&#8226;</dt> <dd>If <i>ksize</i> is larger than <i>usize</i>, then there are some extension fields that the kernel supports which the user-space application is unaware of. Because a zero value in any added extension field signifies a no-op, the kernel treats all of the extension fields not provided by the user-space application as having zero values. This provides backwards-compatibility.</dd> <dt>&#8226;</dt> <dd>If <i>ksize</i> is smaller than <i>usize</i>, then there are some extension fields which the user-space application is aware of but which the kernel does not support. Because any extension field must have its zero values signify a no-op, the kernel can safely ignore the unsupported extension fields if they are all-zero. If any unsupported extension fields are nonzero, then -1 is returned and <i>errno</i> is set to <b>E2BIG</b>. This provides forwards-compatibility.</dd>
</dl>
<p>Because the definition of <i>struct open_how</i> may change in the future (with new fields being added when system headers are updated), user-space applications should zero-fill <i>struct open_how</i> to ensure that recompiling the program with new headers will not result in spurious errors at run time. The simplest way is to use a designated initializer:</p>

<pre>struct open_how how = { .flags = O_RDWR,
<br/>
                        .resolve = RESOLVE_IN_ROOT };
</pre>
<p>or explicitly using <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3) or similar:</p>

<pre>struct open_how how;
memset(&amp;how, 0, sizeof(how));
how.flags = O_RDWR;
how.resolve = RESOLVE_IN_ROOT;
</pre>
<p>A user-space application that wishes to determine which extensions the running kernel supports can do so by conducting a binary search on <i>size</i> with a structure which has every byte nonzero (to find the largest value which doesn't produce an error of <b>E2BIG</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-openat/">openat</a></b>(2), <b>open_how</b>(2type), <b><a href="/docs/linux/man/7-path_resolution/">path_resolution</a></b>(7), <b><a href="/docs/linux/man/7-symlink/">symlink</a></b>(7)</p>
