---

title: "name_to_handle_at(2)"
name: "name_to_handle_at"
section: "2"
letter: "n"
url: "/docs/linux/man/2-name_to_handle_at/"
description: "name_to_handle_at, open_by_handle_at – obtain handle for a pathname and open file via a handle"
---

<p>name_to_handle_at, open_by_handle_at – obtain handle for a pathname and open file via a handle</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;fcntl.h&gt;
int name_to_handle_at(int dirfd, const char *path,
                      struct file_handle *handle,
                      int *mount_id, int flags);
int open_by_handle_at(int mount_fd, struct file_handle *handle,
                      int flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>name_to_handle_at</b>() and <b>open_by_handle_at</b>() system calls split the functionality of <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) into two parts: <b>name_to_handle_at</b>() returns an opaque handle that corresponds to a specified file; <b>open_by_handle_at</b>() opens the file corresponding to a handle returned by a previous call to <b>name_to_handle_at</b>() and returns an open file descriptor.</p> <h3>name_to_handle_at()</h3>
<p>The <b>name_to_handle_at</b>() system call returns a file handle and a mount ID corresponding to the file specified by the <i>dirfd</i> and <i>path</i> arguments. The file handle is returned via the argument <i>handle</i>, which is a pointer to a structure of the following form:</p>

<pre>struct file_handle {
    unsigned int  handle_bytes;   /* Size of f_handle [in, out] */
    int           handle_type;    /* Handle type [out] */
    unsigned char f_handle[0];    /* File identifier (sized by
                                     caller) [out] */
};
</pre><p>It is the caller's responsibility to allocate the structure with a size large enough to hold the handle returned in <i>f_handle</i>. Before the call, the <i>handle_bytes</i> field should be initialized to contain the allocated size for <i>f_handle</i>. (The constant <b>MAX_HANDLE_SZ</b>, defined in <i>&lt;fcntl.h&gt;</i>, specifies the maximum expected size for a file handle. It is not a guaranteed upper limit as future filesystems may require more space.) Upon successful return, the <i>handle_bytes</i> field is updated to contain the number of bytes actually written to <i>f_handle</i>.</p>
<p>The caller can discover the required size for the <i>file_handle</i> structure by making a call in which <i>handle-&gt;handle_bytes</i> is zero; in this case, the call fails with the error <b>EOVERFLOW</b> and <i>handle-&gt;handle_bytes</i> is set to indicate the required size; the caller can then use this information to allocate a structure of the correct size (see EXAMPLES below). Some care is needed here as <b>EOVERFLOW</b> can also indicate that no file handle is available for this particular name in a filesystem which does normally support file-handle lookup. This case can be detected when the <b>EOVERFLOW</b> error is returned without <i>handle_bytes</i> being increased.</p>
<p>Other than the use of the <i>handle_bytes</i> field, the caller should treat the <i>file_handle</i> structure as an opaque data type: the <i>handle_type</i> and <i>f_handle</i> fields can be used in a subsequent call to <b>open_by_handle_at</b>(). The caller can also use the opaque <i>file_handle</i> to compare the identity of filesystem objects that were queried at different times and possibly at different paths. The <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7) subsystem can report events with an information record containing a <i>file_handle</i> to identify the filesystem object.</p>
<p>The <i>flags</i> argument is a bit mask constructed by ORing together zero or more of <b>AT_HANDLE_FID</b>, <b>AT_HANDLE_MNT_ID_UNIQUE</b>, <b>AT_HANDLE_CONNECTABLE</b>, <b>AT_EMPTY_PATH</b>, and <b>AT_SYMLINK_FOLLOW</b>, described below.</p>
<p>When <i>flags</i> contain the <b>AT_HANDLE_FID</b> (since Linux 6.5) flag, the caller indicates that the returned <i>file_handle</i> is needed to identify the filesystem object, and not for opening the file later, so it should be expected that a subsequent call to <b>open_by_handle_at</b>() with the returned <i>file_handle</i> may fail.</p>
<p>When <i>flags</i> contain the <b>AT_HANDLE_MNT_ID_UNIQUE</b> (since Linux 6.12) flag, the caller indicates that the width of the <i>mount_id</i> buffer is at least 64 bits, and then the mount id returned in that buffer is the unique mount id as the one returned by <b><a href="/docs/linux/man/2-statx/">statx</a></b>(2) with the <b>STATX_MNT_ID_UNIQUE</b> flag.</p>
<p>When <i>flags</i> contain the <b>AT_HANDLE_CONNECTABLE</b> (since Linux 6.13) flag, the caller indicates that the returned <i>file_handle</i> is needed to open a file with known path later, so it should be expected that a subsequent call to <b>open_by_handle_at</b>() with the returned <i>file_handle</i> may fail if the file was moved, but otherwise, the path of the opened file is expected to be visible from the <i>/proc/</i>pid<i>/fd/</i>* magic link. This flag can not be used in combination with the flags <b>AT_HANDLE_FID</b> and/or <b>AT_EMPTY_PATH</b>.</p>
<p>Together, the <i>path</i> and <i>dirfd</i> arguments identify the file for which a handle is to be obtained. There are four distinct cases:</p>
<dl> 
<dt>•</dt> 
<dd>If <i>path</i> is a nonempty string containing an absolute pathname, then a handle is returned for the file referred to by that pathname. In this case, <i>dirfd</i> is ignored.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is a nonempty string containing a relative pathname and <i>dirfd</i> has the special value <b>AT_FDCWD</b>, then <i>path</i> is interpreted relative to the current working directory of the caller, and a handle is returned for the file to which it refers.</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is a nonempty string containing a relative pathname and <i>dirfd</i> is a file descriptor referring to a directory, then <i>path</i> is interpreted relative to the directory referred to by <i>dirfd</i>, and a handle is returned for the file to which it refers. (See <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2) for an explanation of why &quot;directory file descriptors&quot; are useful.)</dd> 
<dt>•</dt> 
<dd>If <i>path</i> is an empty string and <i>flags</i> specifies the value <b>AT_EMPTY_PATH</b>, then <i>dirfd</i> can be an open file descriptor referring to any type of file, or <b>AT_FDCWD</b>, meaning the current working directory, and a handle is returned for the file to which it refers.</dd>
</dl>
<p>The <i>mount_id</i> argument returns an identifier for the filesystem mount that corresponds to <i>path</i>. This corresponds to the first field in one of the records in <i>/proc/self/mountinfo</i>. Opening the pathname in the fifth field of that record yields a file descriptor for the mount point; that file descriptor can be used in a subsequent call to <b>open_by_handle_at</b>(). <i>mount_id</i> is returned both for a successful call and for a call that results in the error <b>EOVERFLOW</b>.</p>
<p>By default, <b>name_to_handle_at</b>() does not dereference <i>path</i> if it is a symbolic link, and thus returns a handle for the link itself. If <b>AT_SYMLINK_FOLLOW</b> is specified in <i>flags</i>, <i>path</i> is dereferenced if it is a symbolic link (so that the call returns a handle for the file referred to by the link).</p>
<p><b>name_to_handle_at</b>() does not trigger a mount when the final component of the pathname is an automount point. When a filesystem supports both file handles and automount points, a <b>name_to_handle_at</b>() call on an automount point will return with error <b>EOVERFLOW</b> without having increased <i>handle_bytes</i>. This can happen since Linux 4.13 with NFS when accessing a directory which is on a separate filesystem on the server. In this case, the automount can be triggered by adding a &quot;/&quot; to the end of the pathname.</p> <h3>open_by_handle_at()</h3>
<p>The <b>open_by_handle_at</b>() system call opens the file referred to by <i>handle</i>, a file handle returned by a previous call to <b>name_to_handle_at</b>().</p>
<p>The <i>mount_fd</i> argument is a file descriptor for any object (file, directory, etc.) in the mounted filesystem with respect to which <i>handle</i> should be interpreted. The special value <b>AT_FDCWD</b> can be specified, meaning the current working directory of the caller.</p>
<p>The <i>flags</i> argument is as for <b><a href="/docs/linux/man/2-open/">open</a></b>(2). If <i>handle</i> refers to a symbolic link, the caller must specify the <b>O_PATH</b> flag, and the symbolic link is not dereferenced; the <b>O_NOFOLLOW</b> flag, if specified, is ignored.</p>
<p>The caller must have the <b>CAP_DAC_READ_SEARCH</b> capability to invoke <b>open_by_handle_at</b>().</p> <h2>RETURN VALUE</h2>
<p>On success, <b>name_to_handle_at</b>() returns 0, and <b>open_by_handle_at</b>() returns a file descriptor (a nonnegative integer).</p>
<p>In the event of an error, both system calls return -1 and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p><b>name_to_handle_at</b>() and <b>open_by_handle_at</b>() can fail for the same errors as <b><a href="/docs/linux/man/2-openat/">openat</a></b>(2). In addition, they can fail with the errors noted below.</p>
<p><b>name_to_handle_at</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>path</i>, <i>mount_id</i>, or <i>handle</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> includes an invalid bit value or an invalid bit combination.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>handle-&gt;handle_bytes</i> is greater than <b>MAX_HANDLE_SZ</b>.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>path</i> is an empty string, but <b>AT_EMPTY_PATH</b> was not specified in <i>flags</i>.</dd> 
<dt><b>ENOTDIR</b></dt> 
<dd>The file descriptor supplied in <i>dirfd</i> does not refer to a directory, and it is not the case that both <i>flags</i> includes <b>AT_EMPTY_PATH</b> and <i>path</i> is an empty string.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The filesystem does not support decoding of a pathname to a file handle.</dd> 
<dt><b>EOVERFLOW</b></dt> 
<dd>The <i>handle-&gt;handle_bytes</i> value passed into the call was too small. When this error occurs, <i>handle-&gt;handle_bytes</i> is updated to indicate the required size for the handle.</dd>
</dl>
<p><b>open_by_handle_at</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>mount_fd</i> is not an open file descriptor.</dd> 
<dt><b>EBADF</b></dt> 
<dd><i>path</i> is relative but <i>dirfd</i> is neither <b>AT_FDCWD</b> nor a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>handle</i> points outside your accessible address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>handle-&gt;handle_bytes</i> is greater than <b>MAX_HANDLE_SZ</b> or is equal to zero.</dd> 
<dt><b>ELOOP</b></dt> 
<dd><i>handle</i> refers to a symbolic link, but <b>O_PATH</b> was not specified in <i>flags</i>.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The caller does not have the <b>CAP_DAC_READ_SEARCH</b> capability.</dd> 
<dt><b>ESTALE</b></dt> 
<dd>The specified <i>handle</i> is not valid for opening a file. This error will occur if, for example, the file has been deleted. This error can also occur if the <i>handle</i> was acquired using the <b>AT_HANDLE_FID</b> flag and the filesystem does not support <b>open_by_handle_at</b>(). This error can also occur if the <i>handle</i> was acquired using the <b>AT_HANDLE_CONNECTABLE</b> flag and the file was moved to a different parent.</dd>
</dl> <h2>VERSIONS</h2>
<p>FreeBSD has a broadly similar pair of system calls in the form of <b>getfh</b>() and <b>fhopen</b>().</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.39, glibc 2.14.</p> <h2>NOTES</h2>
<p>A file handle can be generated in one process using <b>name_to_handle_at</b>() and later used in a different process that calls <b>open_by_handle_at</b>().</p>
<p>Some filesystem don't support the translation of pathnames to file handles, for example, <i>/proc</i>, <i>/sys</i>, and various network filesystems. Some filesystems support the translation of pathnames to file handles, but do not support using those file handles in <b>open_by_handle_at</b>().</p>
<p>A file handle may become invalid (&quot;stale&quot;) if a file is deleted, or for other filesystem-specific reasons. Invalid handles are notified by an <b>ESTALE</b> error from <b>open_by_handle_at</b>().</p>
<p>These system calls are designed for use by user-space file servers. For example, a user-space NFS server might generate a file handle and pass it to an NFS client. Later, when the client wants to open the file, it could pass the handle back to the server. This sort of functionality allows a user-space file server to operate in a stateless fashion with respect to the files it serves.</p>
<p>If <i>path</i> refers to a symbolic link and <i>flags</i> does not specify <b>AT_SYMLINK_FOLLOW</b>, then <b>name_to_handle_at</b>() returns a handle for the link (rather than the file to which it refers). The process receiving the handle can later perform operations on the symbolic link by converting the handle to a file descriptor using <b>open_by_handle_at</b>() with the <b>O_PATH</b> flag, and then passing the file descriptor as the <i>dirfd</i> argument in system calls such as <b><a href="/docs/linux/man/2-readlinkat/">readlinkat</a></b>(2) and <b><a href="/docs/linux/man/2-fchownat/">fchownat</a></b>(2).</p> <h3>Obtaining a persistent filesystem ID</h3>
<p>The mount IDs in <i>/proc/self/mountinfo</i> can be reused as filesystems are unmounted and mounted. Therefore, the mount ID returned by <b>name_to_handle_at</b>() (in <i>*mount_id</i>) should not be treated as a persistent identifier for the corresponding mounted filesystem. However, an application can use the information in the <i>mountinfo</i> record that corresponds to the mount ID to derive a persistent identifier.</p>
<p>For example, one can use the device name in the fifth field of the <i>mountinfo</i> record to search for the corresponding device UUID via the symbolic links in <i>/dev/disks/by-uuid</i>. (A more comfortable way of obtaining the UUID is to use the <b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3) library.) That process can then be reversed, using the UUID to look up the device name, and then obtaining the corresponding mount point, in order to produce the <i>mount_fd</i> argument used by <b>open_by_handle_at</b>().</p> <h2>EXAMPLES</h2>
<p>The two programs below demonstrate the use of <b>name_to_handle_at</b>() and <b>open_by_handle_at</b>(). The first program (<i>t_name_to_handle_at.c</i>) uses <b>name_to_handle_at</b>() to obtain the file handle and mount ID for the file specified in its command-line argument; the handle and mount ID are written to standard output.</p>
<p>The second program (<i>t_open_by_handle_at.c</i>) reads a mount ID and file handle from standard input. The program then employs <b>open_by_handle_at</b>() to open the file using that handle. If an optional command-line argument is supplied, then the <i>mount_fd</i> argument for <b>open_by_handle_at</b>() is obtained by opening the directory named in that argument. Otherwise, <i>mount_fd</i> is obtained by scanning <i>/proc/self/mountinfo</i> to find a record whose mount ID matches the mount ID read from standard input, and the mount directory specified in that record is opened. (These programs do not deal with the fact that mount IDs are not persistent.)</p>
<p>The following shell session demonstrates the use of these two programs:</p>

<pre>$<b> echo 'Can you please think about it?' &gt; cecilia.txt</b>;
$<b> ./t_name_to_handle_at cecilia.txt &gt; fh</b>;
$<b> ./t_open_by_handle_at &lt; fh</b>;
open_by_handle_at: Operation not permitted
$<b> sudo ./t_open_by_handle_at &lt; fh</b>;      # Need CAP_SYS_ADMIN
Read 31 bytes
$<b> rm cecilia.txt</b>;
</pre><p>Now we delete and (quickly) re-create the file so that it has the same content and (by chance) the same inode. Nevertheless, <b>open_by_handle_at</b>() recognizes that the original file referred to by the file handle no longer exists.</p>

<pre>$<b> stat --printf=&quot;%i\n&quot; cecilia.txt</b>;     # Display inode number
4072121
$<b> rm cecilia.txt</b>;
$<b> echo 'Can you please think about it?' &gt; cecilia.txt</b>;
$<b> stat --printf=&quot;%i\n&quot; cecilia.txt</b>;     # Check inode number
4072121
$<b> sudo ./t_open_by_handle_at &lt; fh</b>;
open_by_handle_at: Stale NFS file handle
</pre><h3>Program source: t_name_to_handle_at.c</h3>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;errno.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    int                 mount_id, fhsize, flags, dirfd;
    char                *path;
    struct file_handle  *fhp;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s path\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    path = argv[1];
    /* Allocate file_handle structure.  */
    fhsize = sizeof(*fhp);
    fhp = malloc(fhsize);
    if (fhp == NULL)
        err(EXIT_FAILURE, &quot;malloc&quot;);
    /* Make an initial call to name_to_handle_at() to discover
       the size required for file handle.  */
    dirfd = AT_FDCWD;           /* For name_to_handle_at() calls */
    flags = 0;                  /* For name_to_handle_at() calls */
    fhp-&gt;handle_bytes = 0;
    if (name_to_handle_at(dirfd, path, fhp, &amp;mount_id, flags) != -1
        || errno != EOVERFLOW)
    {
        fprintf(stderr, &quot;Unexpected result from name_to_handle_at()\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Reallocate file_handle structure with correct size.  */
    fhsize = sizeof(*fhp) + fhp-&gt;handle_bytes;
    fhp = realloc(fhp, fhsize);         /* Copies fhp-&gt;handle_bytes */
    if (fhp == NULL)
        err(EXIT_FAILURE, &quot;realloc&quot;);
    /* Get file handle from pathname supplied on command line.  */
    if (name_to_handle_at(dirfd, path, fhp, &amp;mount_id, flags) == -1)
        err(EXIT_FAILURE, &quot;name_to_handle_at&quot;);
    /* Write mount ID, file handle size, and file handle to stdout,
       for later reuse by t_open_by_handle_at.c.  */
    printf(&quot;%d\n&quot;, mount_id);
    printf(&quot;%u %d   &quot;, fhp-&gt;handle_bytes, fhp-&gt;handle_type);
    for (size_t j = 0; j &lt; fhp-&gt;handle_bytes; j++)
        printf(&quot; %02x&quot;, fhp-&gt;f_handle[j]);
    printf(&quot;\n&quot;);
    exit(EXIT_SUCCESS);
}
</pre> <h3>Program source: t_open_by_handle_at.c</h3>

<pre>#define _GNU_SOURCE
#include &lt;err.h&gt;
#include &lt;fcntl.h&gt;
#include &lt;limits.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#define streq(...)  (strcmp(__VA_ARGS__) == 0)
/* Scan /proc/self/mountinfo to find the line whose mount ID matches
   'mount_id'.  (An easier way to do this is to install and use the
   'libmount' library provided by the 'util-linux' project.)
   Open the corresponding mount path and return the resulting file
   descriptor.  */
static int
open_mount_path_by_id(int mount_id)
{
    int      mi_mount_id, found;
    char     mount_path[PATH_MAX];
    char     *linep;
    FILE     *fp;
    size_t   lsize;
    ssize_t  nread;
    fp = fopen(&quot;/proc/self/mountinfo&quot;, &quot;r&quot;);
    if (fp == NULL)
        err(EXIT_FAILURE, &quot;fopen&quot;);
    found = 0;
    linep = NULL;
    while (!found) {
        nread = getline(&amp;linep, &amp;lsize, fp);
        if (nread == -1)
            break;
        nread = sscanf(linep, &quot;%d %*d %*s %*s %s&quot;,
                       &amp;mi_mount_id, mount_path);
        if (nread != 2) {
            fprintf(stderr, &quot;Bad sscanf()\n&quot;);
            exit(EXIT_FAILURE);
        }
        if (mi_mount_id == mount_id)
            found = 1;
    }
    free(linep);
    fclose(fp);
    if (!found) {
        fprintf(stderr, &quot;Could not find mount point\n&quot;);
        exit(EXIT_FAILURE);
    }
    return open(mount_path, O_RDONLY);
}
int
main(int argc, char *argv[])
{
    int                 mount_id, fd, mount_fd, handle_bytes;
    char                buf[1000];
#define LINE_SIZE 100
    char                line1[LINE_SIZE], line2[LINE_SIZE];
    char                *nextp;
    ssize_t             nread;
    struct file_handle  *fhp;
    if ((argc &gt; 1 &amp;&amp; streq(argv[1], &quot;--help&quot;)) || argc &gt; 2) {
        fprintf(stderr, &quot;Usage: %s [mount-path]\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Standard input contains mount ID and file handle information:
         Line 1: &lt;mount_id&gt;
         Line 2: &lt;handle_bytes&gt; &lt;handle_type&gt;   &lt;bytes of handle in hex&gt;
    */
    if (fgets(line1, sizeof(line1), stdin) == NULL ||
        fgets(line2, sizeof(line2), stdin) == NULL)
    {
        fprintf(stderr, &quot;Missing mount_id / file handle\n&quot;);
        exit(EXIT_FAILURE);
    }
    mount_id = atoi(line1);
    handle_bytes = strtoul(line2, &amp;nextp, 0);
    /* Given handle_bytes, we can now allocate file_handle structure.  */
    fhp = malloc(sizeof(*fhp) + handle_bytes);
    if (fhp == NULL)
        err(EXIT_FAILURE, &quot;malloc&quot;);
    fhp-&gt;handle_bytes = handle_bytes;
    fhp-&gt;handle_type = strtoul(nextp, &amp;nextp, 0);
    for (size_t j = 0; j &lt; fhp-&gt;handle_bytes; j++)
        fhp-&gt;f_handle[j] = strtoul(nextp, &amp;nextp, 16);
    /* Obtain file descriptor for mount point, either by opening
       the pathname specified on the command line, or by scanning
       /proc/self/mounts to find a mount that matches the 'mount_id'
       that we received from stdin.  */
    if (argc &gt; 1)
        mount_fd = open(argv[1], O_RDONLY);
    else
        mount_fd = open_mount_path_by_id(mount_id);
    if (mount_fd == -1)
        err(EXIT_FAILURE, &quot;opening mount fd&quot;);
    /* Open file using handle and mount point.  */
    fd = open_by_handle_at(mount_fd, fhp, O_RDONLY);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;open_by_handle_at&quot;);
    /* Try reading a few bytes from the file.  */
    nread = read(fd, buf, sizeof(buf));
    if (nread == -1)
        err(EXIT_FAILURE, &quot;read&quot;);
    printf(&quot;Read %zd bytes\n&quot;, nread);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a></b>(2), <b><a href="/docs/linux/man/3-libblkid/">libblkid</a></b>(3), <b><a href="/docs/linux/man/8-blkid/">blkid</a></b>(8), <b><a href="/docs/linux/man/8-findfs/">findfs</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
<p>The <i>libblkid</i> and <i>libmount</i> documentation in the latest <i>util-linux</i> release at <a href="https://www.kernel.org/pub/linux/utils/util-linux/">https://www.kernel.org/pub/linux/utils/util-linux/</a></p>
