---
title: "NS_GET_USERNS(2)"
name: "ns_get_userns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-ns_get_userns/"
description: "NS_GET_USERNS, NS_GET_PARENT – discovering namespace relationships"
---

<p>NS_GET_USERNS, NS_GET_PARENT – discovering namespace relationships</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/nsfs.h&gt;  /* Definition of NS_GET_* constants */
#include &lt;sys/ioctl.h&gt;
int ioctl(int fd, unsigned long op);</code></pre><h2>DESCRIPTION</h2>
<p>The following <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations are provided to allow discovery of namespace relationships (see <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7) and <b><a href="/docs/linux/man/7-pid_namespaces/">pid_namespaces</a></b>(7)).</p>
<p>In each case, <i>fd</i> refers to a <i>/proc/</i>pid<i>/ns/*</i> file. Both operations return a new file descriptor on success.</p>
<dl> 
<dt><b>NS_GET_USERNS</b></dt> 
<dd>Returns a file descriptor that refers to the owning user namespace for the namespace referred to by <i>fd</i>.</dd> 
<dt><b>NS_GET_PARENT</b></dt> 
<dd>Returns a file descriptor that refers to the parent namespace of the namespace referred to by <i>fd</i>. This operation is valid only for hierarchical namespaces (i.e., PID and user namespaces). For user namespaces, <b>NS_GET_PARENT</b> is synonymous with <b>NS_GET_USERNS</b>.</dd>
</dl>
<p>The new file descriptor returned by these operations is opened with the <b>O_RDONLY</b> and <b>O_CLOEXEC</b> (close-on-exec; see <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2)) flags.</p>
<p>By applying <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2) to the returned file descriptor, one obtains a <i>stat</i> structure whose <i>st_dev</i> (resident device) and <i>st_ino</i> (inode number) fields together identify the owning/parent namespace. This inode number can be matched with the inode number of another <i>/proc/</i>pid<i>/ns/</i>{<i>pid</i>,<i>user</i>} file to determine whether that is the owning/parent namespace.</p> <h2>RETURN VALUE</h2>
<p>On success, a file descriptor is returned. Or error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EPERM</b></dt> 
<dd>The requested namespace is outside of the caller's namespace scope. This error can occur if, for example, the owning user namespace is an ancestor of the caller's current user namespace. It can also occur on attempts to obtain the parent of the initial user or PID namespace.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd>The operation is not supported by this kernel version.</dd>
</dl>
<p>Additionally, the <b>NS_GET_PARENT</b> operation can fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> refers to a nonhierarchical namespace.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>NS_GET_USERNS</b></dt> 
<dd>Linux 4.9.</dd> 
<dt><b>NS_GET_PARENT</b></dt> 
<dd>Linux 4.9.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The example shown below uses the <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) operations described above to perform simple discovery of namespace relationships. The following shell sessions show various examples of the use of this program.</p>
<p>Trying to get the parent of the initial user namespace fails, since it has no parent:</p>

<pre>$<b> ./ns_show /proc/self/ns/user p</b>;
The parent namespace is outside your namespace scope
</pre><p>Create a process running <b><a href="/docs/linux/man/1-sleep/">sleep</a></b>(1) that resides in new user and UTS namespaces, and show that the new UTS namespace is associated with the new user namespace:</p>

<pre>$<b> unshare -Uu sleep 1000 &amp;</b>
[1] 23235
$<b> ./ns_show /proc/23235/ns/uts u</b>;
Device/Inode of owning user namespace is: [0,3] / 4026532448
$<b> readlink /proc/23235/ns/user</b>;
user:[4026532448]
</pre><p>Then show that the parent of the new user namespace in the preceding example is the initial user namespace:</p>

<pre>$<b> readlink /proc/self/ns/user</b>;
user:[4026531837]
$<b> ./ns_show /proc/23235/ns/user p</b>;
Device/Inode of parent namespace is: [0,3] / 4026531837
</pre><p>Start a shell in a new user namespace, and show that from within this shell, the parent user namespace can't be discovered. Similarly, the UTS namespace (which is associated with the initial user namespace) can't be discovered.</p>

<pre>$<b> PS1=&quot;sh2$ &quot; unshare -U bash</b>;
sh2$<b> ./ns_show /proc/self/ns/user p</b>;
The parent namespace is outside your namespace scope
sh2$<b> ./ns_show /proc/self/ns/uts u</b>;
The owning user namespace is outside your namespace scope
</pre><h3>Program source</h3>

<pre>/* ns_show.c
   Licensed under the GNU General Public License v2 or later.
*/
#include &lt;errno.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;linux/nsfs.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/ioctl.h&gt;
#include &lt;sys/stat.h&gt;
#include &lt;sys/sysmacros.h&gt;
#include &lt;unistd.h&gt;
int
main(int argc, char *argv[])
{
    int          fd, userns_fd, parent_fd;
    struct stat  sb;
    if (argc &lt; 2) {
        fprintf(stderr, &quot;Usage: %s /proc/[pid]/ns/[file] [p|u]\n&quot;,
                argv[0]);
        fprintf(stderr, &quot;\nDisplay the result of one or both &quot;
                &quot;of NS_GET_USERNS (u) or NS_GET_PARENT (p)\n&quot;
                &quot;for the specified /proc/[pid]/ns/[file].  If neither &quot;
                &quot;'p' nor 'u' is specified,\n&quot;
                &quot;NS_GET_USERNS is the default.\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Obtain a file descriptor for the 'ns' file specified
       in argv[1].  */
    fd = open(argv[1], O_RDONLY);
    if (fd == -1) {
        perror(&quot;open&quot;);
        exit(EXIT_FAILURE);
    }
    /* Obtain a file descriptor for the owning user namespace and
       then obtain and display the inode number of that namespace.  */
    if (argc &lt; 3 || strchr(argv[2], 'u')) {
        userns_fd = ioctl(fd, NS_GET_USERNS);
        if (userns_fd == -1) {
            if (errno == EPERM)
                printf(&quot;The owning user namespace is outside &quot;
                       &quot;your namespace scope\n&quot;);
            else
               perror(&quot;ioctl-NS_GET_USERNS&quot;);
            exit(EXIT_FAILURE);
         }
        if (fstat(userns_fd, &amp;sb) == -1) {
            perror(&quot;fstat-userns&quot;);
            exit(EXIT_FAILURE);
        }
        printf(&quot;Device/Inode of owning user namespace is: &quot;
               &quot;[%x,%x] / %ju\n&quot;,
               major(sb.st_dev),
               minor(sb.st_dev),
               (uintmax_t) sb.st_ino);
        close(userns_fd);
    }
    /* Obtain a file descriptor for the parent namespace and
       then obtain and display the inode number of that namespace.  */
    if (argc &gt; 2 &amp;&amp; strchr(argv[2], 'p')) {
        parent_fd = ioctl(fd, NS_GET_PARENT);
        if (parent_fd == -1) {
            if (errno == EINVAL)
                printf(&quot;Can' get parent namespace of a &quot;
                       &quot;nonhierarchical namespace\n&quot;);
            else if (errno == EPERM)
                printf(&quot;The parent namespace is outside &quot;
                       &quot;your namespace scope\n&quot;);
            else
                perror(&quot;ioctl-NS_GET_PARENT&quot;);
            exit(EXIT_FAILURE);
        }
        if (fstat(parent_fd, &amp;sb) == -1) {
            perror(&quot;fstat-parentns&quot;);
            exit(EXIT_FAILURE);
        }
        printf(&quot;Device/Inode of parent namespace is: [%x,%x] / %ju\n&quot;,
               major(sb.st_dev),
               minor(sb.st_dev),
               (uintmax_t) sb.st_ino);
        close(parent_fd);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-ioctl_nsfs/">ioctl_nsfs</a></b>(2)</p>
