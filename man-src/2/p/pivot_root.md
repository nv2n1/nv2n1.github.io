---

title: "pivot_root(2)"
name: "pivot_root"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pivot_root/"
description: "pivot_root – change the root mount"
---

<p>pivot_root – change the root mount</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_pivot_root, const char *new_root, const char *put_old);</code></pre><p>Note: glibc provides no wrapper for pivot_root(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>pivot_root</b>() changes the root mount in the mount namespace of the calling process. More precisely, it moves the root mount to the directory <i>put_old</i> and makes <i>new_root</i> the new root mount. The calling process must have the <b>CAP_SYS_ADMIN</b> capability in the user namespace that owns the caller's mount namespace.</p>
<p><b>pivot_root</b>() changes the root directory and the current working directory of each process or thread in the same mount namespace to <i>new_root</i> if they point to the old root directory. (See also NOTES.) On the other hand, <b>pivot_root</b>() does not change the caller's current working directory (unless it is on the old root directory), and thus it should be followed by a <i>chdir(&quot;/&quot;)</i> call.</p>
<p>The following restrictions apply:</p>
<dl> 
<dt>•</dt> 
<dd><i>new_root</i> and <i>put_old</i> must be directories.</dd> 
<dt>•</dt> 
<dd><i>new_root</i> and <i>put_old</i> must not be on the same mount as the current root.</dd> 
<dt>•</dt> 
<dd><i>put_old</i> must be at or underneath <i>new_root</i>; that is, adding some nonnegative number of &quot;<i>/..</i>&quot; suffixes to the pathname pointed to by <i>put_old</i> must yield the same directory as <i>new_root</i>.</dd> 
<dt>•</dt> 
<dd><i>new_root</i> must be a path to a mount point, but can't be <i>&quot;/&quot;</i>. A path that is not already a mount point can be converted into one by bind mounting the path onto itself.</dd> 
<dt>•</dt> 
<dd>The propagation type of the parent mount of <i>new_root</i> and the parent mount of the current root directory must not be <b>MS_SHARED</b>; similarly, if <i>put_old</i> is an existing mount point, its propagation type must not be <b>MS_SHARED</b>. These restrictions ensure that <b>pivot_root</b>() never propagates any changes to another mount namespace.</dd> 
<dt>•</dt> 
<dd>The current root directory must be a mount point.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><b>pivot_root</b>() may fail with any of the same errors as <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2). Additionally, it may fail with the following errors:</p>
<dl> 
<dt><b>EBUSY</b></dt> 
<dd><i>new_root</i> or <i>put_old</i> is on the current root mount. (This error covers the pathological case where <i>new_root</i> is <i>&quot;/&quot;</i>.)</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>new_root</i> is not a mount point.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>put_old</i> is not at or underneath <i>new_root</i>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The current root directory is not a mount point (because of an earlier <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2)).</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The current root is on the rootfs (initial ramfs) mount; see NOTES.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>Either the mount point at <i>new_root</i>, or the parent mount of that mount point, has propagation type <b>MS_SHARED</b>.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>put_old</i> is a mount point and has the propagation type <b>MS_SHARED</b>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd><i>new_root</i> or <i>put_old</i> is not a directory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process does not have the <b>CAP_SYS_ADMIN</b> capability.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.3.41.</p> <h2>NOTES</h2>
<p>A command-line interface for this system call is provided by <b><a href="/docs/linux/man/8-pivot_root/">pivot_root</a></b>(8).</p>
<p><b>pivot_root</b>() allows the caller to switch to a new root filesystem while at the same time placing the old root mount at a location under <i>new_root</i> from where it can subsequently be unmounted. (The fact that it moves all processes that have a root directory or current working directory on the old root directory to the new root frees the old root directory of users, allowing the old root mount to be unmounted more easily.)</p>
<p>One use of <b>pivot_root</b>() is during system startup, when the system mounts a temporary root filesystem (e.g., an <b><a href="/docs/linux/man/4-initrd/">initrd</a></b>(4)), then mounts the real root filesystem, and eventually turns the latter into the root directory of all relevant processes and threads. A modern use is to set up a root filesystem during the creation of a container.</p>
<p>The fact that <b>pivot_root</b>() modifies process root and current working directories in the manner noted in DESCRIPTION is necessary in order to prevent kernel threads from keeping the old root mount busy with their root and current working directories, even if they never access the filesystem in any way.</p>
<p>The rootfs (initial ramfs) cannot be <b>pivot_root</b>()ed. The recommended method of changing the root filesystem in this case is to delete everything in rootfs, overmount rootfs with the new root, attach <i>stdin</i>/<i>stdout</i>/<i>stderr</i> to the new <i>/dev/console</i>, and exec the new <b><a href="/docs/linux/man/1-init/">init</a></b>(1). Helper programs for this process exist; see <b><a href="/docs/linux/man/8-switch_root/">switch_root</a></b>(8).</p> <h3>pivot_root(&quot;.&quot;, &quot;.&quot;)</h3>
<p><i>new_root</i> and <i>put_old</i> may be the same directory. In particular, the following sequence allows a pivot-root operation without needing to create and remove a temporary directory:</p>

<pre>chdir(new_root);
pivot_root(&quot;.&quot;, &quot;.&quot;);
umount2(&quot;.&quot;, MNT_DETACH);
</pre><p>This sequence succeeds because the <b>pivot_root</b>() call stacks the old root mount point on top of the new root mount point at <i>/</i>. At that point, the calling process's root directory and current working directory refer to the new root mount point (<i>new_root</i>). During the subsequent <b>umount</b>() call, resolution of <i>&quot;.&quot;</i> starts with <i>new_root</i> and then moves up the list of mounts stacked at <i>/</i>, with the result that old root mount point is unmounted.</p> <h3>Historical notes</h3>
<p>For many years, this manual page carried the following text:</p> <p><b>pivot_root</b>() may or may not change the current root and the current working directory of any processes or threads which use the old root directory. The caller of <b>pivot_root</b>() must ensure that processes with root or current working directory at the old root operate correctly in either case. An easy way to ensure this is to change their root and current working directory to <i>new_root</i> before invoking <b>pivot_root</b>().</p> <p>This text, written before the system call implementation was even finalized in the kernel, was probably intended to warn users at that time that the implementation might change before final release. However, the behavior stated in DESCRIPTION has remained consistent since this system call was first implemented and will not change now.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>pivot_root</b>() inside a mount namespace that is created using <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2). After pivoting to the root directory named in the program's first command-line argument, the child created by <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) then executes the program named in the remaining command-line arguments.</p>
<p>We demonstrate the program by creating a directory that will serve as the new root filesystem and placing a copy of the (statically linked) <b><a href="/docs/linux/man/1-busybox/">busybox</a></b>(1) executable in that directory.</p>

<pre>$<b> mkdir /tmp/rootfs</b>;
$<b> ls -id /tmp/rootfs</b>;    # Show inode number of new root directory
319459 /tmp/rootfs
$<b> cp $(which busybox) /tmp/rootfs</b>;
$<b> PS1='bbsh$ ' sudo ./pivot_root_demo /tmp/rootfs /busybox sh</b>;
bbsh$<b> PATH=/</b>;
bbsh$<b> busybox ln busybox ln</b>;
bbsh$<b> ln busybox echo</b>;
bbsh$<b> ln busybox ls</b>;
bbsh$<b> ls</b>;
busybox  echo     ln       ls
bbsh$<b> ls -id /</b>;          # Compare with inode number above
319459 /
bbsh$<b> echo 'hello world'</b>;
hello world
</pre><h3>Program source</h3>

<pre>/* pivot_root_demo.c */
#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;limits.h&gt;
#include &lt;sched.h&gt;
#include &lt;signal.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/mman.h&gt;
#include &lt;sys/mount.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/syscall.h&gt;
#include &lt;sys/wait.h&gt;
#include &lt;unistd.h&gt;
static int
pivot_root(const char *new_root, const char *put_old)
{
    return syscall(SYS_pivot_root, new_root, put_old);
}
#define STACK_SIZE (1024 * 1024)
static int              /* Startup function for cloned child */
child(void *arg)
{
    char        path[PATH_MAX];
    char        **args = arg;
    char        *new_root = args[0];
    const char  *put_old = &quot;/oldrootfs&quot;;
    /* Ensure that 'new_root' and its parent mount don't have
       shared propagation (which would cause pivot_root() to
       return an error), and prevent propagation of mount
       events to the initial mount namespace.  */
    if (mount(NULL, &quot;/&quot;, NULL, MS_REC | MS_PRIVATE, NULL) == -1)
        err(EXIT_FAILURE, &quot;mount-MS_PRIVATE&quot;);
    /* Ensure that 'new_root' is a mount point.  */
    if (mount(new_root, new_root, NULL, MS_BIND, NULL) == -1)
        err(EXIT_FAILURE, &quot;mount-MS_BIND&quot;);
    /* Create directory to which old root will be pivoted.  */
    snprintf(path, sizeof(path), &quot;%s/%s&quot;, new_root, put_old);
    if (mkdir(path, 0777) == -1)
        err(EXIT_FAILURE, &quot;mkdir&quot;);
    /* And pivot the root filesystem.  */
    if (pivot_root(new_root, path) == -1)
        err(EXIT_FAILURE, &quot;pivot_root&quot;);
    /* Switch the current working directory to &quot;/&quot;.  */
    if (chdir(&quot;/&quot;) == -1)
        err(EXIT_FAILURE, &quot;chdir&quot;);
    /* Unmount old root and remove mount point.  */
    if (umount2(put_old, MNT_DETACH) == -1)
        perror(&quot;umount2&quot;);
    if (rmdir(put_old) == -1)
        perror(&quot;rmdir&quot;);
    /* Execute the command specified in argv[1]...  */
    execv(args[1], &amp;args[1]);
    err(EXIT_FAILURE, &quot;execv&quot;);
}
int
main(int argc, char *argv[])
{
    char *stack;
    /* Create a child process in a new mount namespace.  */
    stack = mmap(NULL, STACK_SIZE, PROT_READ | PROT_WRITE,
                 MAP_PRIVATE | MAP_ANONYMOUS | MAP_STACK, -1, 0);
    if (stack == MAP_FAILED)
        err(EXIT_FAILURE, &quot;mmap&quot;);
    if (clone(child, stack + STACK_SIZE,
              CLONE_NEWNS | SIGCHLD, &amp;argv[1]) == -1)
        err(EXIT_FAILURE, &quot;clone&quot;);
    /* Parent falls through to here; wait for child.  */
    if (wait(NULL) == -1)
        err(EXIT_FAILURE, &quot;wait&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chdir/">chdir</a></b>(2), <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/2-mount/">mount</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/4-initrd/">initrd</a></b>(4), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7), <b><a href="/docs/linux/man/8-pivot_root/">pivot_root</a></b>(8), <b><a href="/docs/linux/man/8-switch_root/">switch_root</a></b>(8)</p>
