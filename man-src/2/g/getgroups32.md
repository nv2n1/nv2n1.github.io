---

title: "getgroups32(2)"
name: "getgroups32"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getgroups32/"
description: "getgroups, setgroups – get/set list of supplementary group IDs"
---

<p>getgroups, setgroups – get/set list of supplementary group IDs</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int getgroups(int size, gid_t list[_Nullable size]);
#include &lt;grp.h&gt;
int setgroups(size_t size, const gid_t list[size]);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>setgroups():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>getgroups</b>() returns the supplementary group IDs of the calling process in <i>list</i>. The argument <i>size</i> should be set to the maximum number of items that can be stored in the buffer pointed to by <i>list</i>. If the calling process is a member of more than <i>size</i> supplementary groups, then an error results.</p>
<p>It is unspecified whether the effective group ID of the calling process is included in the returned list. (Thus, an application should also call <b><a href="/docs/linux/man/2-getegid/">getegid</a></b>(2) and add or remove the resulting value.)</p>
<p>If <i>size</i> is zero, <i>list</i> is not modified, but the total number of supplementary group IDs for the process is returned. This allows the caller to determine the size of a dynamically allocated <i>list</i> to be used in a further call to <b>getgroups</b>().</p>
<p><b>setgroups</b>() sets the supplementary group IDs for the calling process. Appropriate privileges are required (see the description of the <b>EPERM</b> error, below). The <i>size</i> argument specifies the number of supplementary group IDs in the buffer pointed to by <i>list</i>. A process can drop all of its supplementary groups with the call:</p>

<pre>setgroups(0, (gid_t [0]){});
</pre><h2>RETURN VALUE</h2>
<p>On success, <b>getgroups</b>() returns the number of supplementary group IDs. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>On success, <b>setgroups</b>() returns 0. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>list</i> has an invalid address.</dd>
</dl>
<p><b>getgroups</b>() can additionally fail with the following error:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> is less than the number of supplementary group IDs, but is not zero.</dd>
</dl>
<p><b>setgroups</b>() can additionally fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd><i>size</i> is greater than <b>NGROUPS_MAX</b> (32 before Linux 2.6.4; 65536 since Linux 2.6.4).</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege (the caller does not have the <b>CAP_SETGID</b> capability in the user namespace in which it resides).</dd> 
<dt><b>EPERM</b> (since Linux 3.19)</dt> 
<dd>The use of <b>setgroups</b>() is denied in this user namespace. See the description of <i>/proc/</i>pid<i>/setgroups</i> in <b><a href="/docs/linux/man/7-user_namespaces/">user_namespaces</a></b>(7).</dd>
</dl> <h2>VERSIONS</h2> <h3>C library/kernel differences</h3>
<p>At the kernel level, user IDs and group IDs are a per-thread attribute. However, POSIX requires that all threads in a process share the same credentials. The NPTL threading implementation handles the POSIX requirements by providing wrapper functions for the various system calls that change process UIDs and GIDs. These wrapper functions (including the one for <b>setgroups</b>()) employ a signal-based technique to ensure that when one thread changes credentials, all of the other threads in the process also change their credentials. For details, see <b><a href="/docs/linux/man/7-nptl/">nptl</a></b>(7).</p> <h2>STANDARDS</h2>
<dl> 
<dt><b>getgroups</b>()</dt> 
<dd>POSIX.1-2024.</dd> 
<dt><b>setgroups</b>()</dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>getgroups</b>()</dt> 
<dd>4.3BSD, SVr4, POSIX.1-1988.</dd> 
<dt><b>setgroups</b>()</dt> 
<dd>SVr4, 4.3BSD. Since <b>setgroups</b>() requires privilege, it is not covered by POSIX.1.</dd>
</dl>
<p>The original Linux <b>getgroups</b>() system call supported only 16-bit group IDs. Subsequently, Linux 2.4 added <b>getgroups32</b>(), supporting 32-bit IDs. The glibc <b>getgroups</b>() wrapper function transparently deals with the variation across kernel versions.</p> <h2>NOTES</h2>
<p>A process can have up to <b>NGROUPS_MAX</b> supplementary group IDs in addition to the effective group ID. The constant <b>NGROUPS_MAX</b> is defined in <i>&lt;limits.h&gt;</i>. The set of supplementary group IDs is inherited from the parent process, and preserved across an <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</p>
<p>The maximum number of supplementary group IDs can be found at run time using <b><a href="/docs/linux/man/3-sysconf/">sysconf</a></b>(3):</p>

<pre>long ngroups_max;
ngroups_max = sysconf(_SC_NGROUPS_MAX);
</pre><p>The maximum return value of <b>getgroups</b>() cannot be larger than one more than this value. Since Linux 2.6.4, the maximum number of supplementary group IDs is also exposed via the Linux-specific read-only file, <i>/proc/sys/kernel/ngroups_max</i>.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;err.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;unistd.h&gt;
#define MALLOC(n, T)  ((T *) reallocarray(NULL, n, sizeof(T)))
static gid_t *agetgroups(size_t *ngids);
int
main(void)
{
    gid_t   *gids;
    size_t  n;
    gids = agetgroups(&amp;n);
    if (gids == NULL)
        err(EXIT_FAILURE, &quot;agetgroups&quot;);
    if (n != 0) {
        printf(&quot;%jd&quot;, (intmax_t) gids[0]);
        for (size_t i = 1; i &lt; n; i++)
            printf(&quot; %jd&quot;, (intmax_t) gids[i]);
    }
    puts(&quot;&quot;);
    free(gids);
    exit(EXIT_SUCCESS);
}
static gid_t *
agetgroups(size_t *ngids)
{
    int    n;
    gid_t  *gids;
    n = getgroups(0, NULL);
    if (n == -1)
        return NULL;
    gids = MALLOC(n, gid_t);
    if (gids == NULL)
        return NULL;
    n = getgroups(n, gids);
    if (n == -1) {
        free(gids);
        return NULL;
    }
    *ngids = n;
    return gids;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-getgid/">getgid</a></b>(2), <b><a href="/docs/linux/man/2-setgid/">setgid</a></b>(2), <b><a href="/docs/linux/man/3-getgrouplist/">getgrouplist</a></b>(3), <b><a href="/docs/linux/man/3-group_member/">group_member</a></b>(3), <b><a href="/docs/linux/man/3-initgroups/">initgroups</a></b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7), <b><a href="/docs/linux/man/7-credentials/">credentials</a></b>(7)</p>
