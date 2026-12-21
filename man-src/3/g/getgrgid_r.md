---

title: "getgrgid_r(3)"
name: "getgrgid_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getgrgid_r/"
description: "getgrnam, getgrnam_r, getgrgid, getgrgid_r – get group file entry"
---

<p>getgrnam, getgrnam_r, getgrgid, getgrgid_r – get group file entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;grp.h&gt;
struct group *getgrnam(const char *name);
struct group *getgrgid(gid_t gid);
int getgrnam_r(size_t size;
               const char *restrict name, struct group *restrict grp,
               char buf[restrict size], size_t size,
               struct group **restrict result);
int getgrgid_r(size_t size;
               gid_t gid, struct group *restrict grp,
               char buf[restrict size], size_t size,
               struct group **restrict result);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getgrnam_r(), getgrgid_r():</p><pre><code>    _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getgrnam</b>() function returns a pointer to a structure containing the broken-out fields of the record in the group database (e.g., the local group file <i>/etc/group</i>, NIS, and LDAP) that matches the group name <i>name</i>.</p>
<p>The <b>getgrgid</b>() function returns a pointer to a structure containing the broken-out fields of the record in the group database that matches the group ID <i>gid</i>.</p>
<p>The <i>group</i> structure is defined in <i>&lt;grp.h&gt;</i> as follows:</p>

<pre>struct group {
    char   *gr_name;        /* group name */
    char   *gr_passwd;      /* group password */
    gid_t   gr_gid;         /* group ID */
    char  **gr_mem;         /* NULL-terminated array of pointers
                               to names of group members */
};
</pre><p>For more information about the fields of this structure, see <b><a href="/docs/linux/man/5-group/">group</a></b>(5).</p>
<p>The <b>getgrnam_r</b>() and <b>getgrgid_r</b>() functions obtain the same information as <b>getgrnam</b>() and <b>getgrgid</b>(), but store the retrieved <i>group</i> structure in the space pointed to by <i>grp</i>. The string fields pointed to by the members of the <i>group</i> structure are stored in the buffer <i>buf</i> of size <i>size</i>. A pointer to the result (in case of success) or NULL (in case no entry was found or an error occurred) is stored in <i>*result</i>.</p>
<p>The call</p>

<pre>sysconf(_SC_GETGR_R_SIZE_MAX)
</pre><p>returns either -1, without changing <i>errno</i>, or an initial suggested size for <i>buf</i>. (If this size is too small, the call fails with <b>ERANGE</b>, in which case the caller can retry with a larger buffer.)</p> <h2>RETURN VALUE</h2>
<p>The <b>getgrnam</b>() and <b>getgrgid</b>() functions return a pointer to a <i>group</i> structure, or NULL if the matching entry is not found or an error occurs. If an error occurs, <i>errno</i> is set to indicate the error. If one wants to check <i>errno</i> after the call, it should be set to zero before the call.</p>
<p>The return value may point to a static area, and may be overwritten by subsequent calls to <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b>getgrgid</b>(), or <b>getgrnam</b>(). (Do not pass the returned pointer to <b><a href="/docs/linux/man/3-free/">free</a></b>(3).)</p>
<p>On success, <b>getgrnam_r</b>() and <b>getgrgid_r</b>() return zero, and set <i>*result</i> to <i>grp</i>. If no matching group record was found, these functions return 0 and store NULL in <i>*result</i>. In case of error, an error number is returned, and NULL is stored in <i>*result</i>.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>0</b> or <b>ENOENT</b> or <b>ESRCH</b> or <b>EBADF</b> or <b>EPERM</b> or ...</dt> 
<dd>The given <i>name</i> or <i>gid</i> was not found.</dd> 
<dt><b>EINTR</b></dt> 
<dd>A signal was caught; see <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7).</dd> 
<dt><b>EIO</b></dt> 
<dd>I/O error.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to allocate <i>group</i> structure.</dd> 
<dt><b>ERANGE</b></dt> 
<dd>Insufficient buffer space supplied.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/group</i></dt> 
<dd>local group database file</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getgrnam ()</td> <td>Thread safety</td> <td>MT-Unsafe race:grnam locale</td> </tr> <tr> <td>getgrgid ()</td> <td>Thread safety</td> <td>MT-Unsafe race:grgid locale</td> </tr> <tr> <td>getgrnam_r (), getgrgid_r ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The formulation given above under &quot;RETURN VALUE&quot; is from POSIX.1. It does not call &quot;not found&quot; an error, hence does not specify what value <i>errno</i> might have in this situation. But that makes it impossible to recognize errors. One might argue that according to POSIX <i>errno</i> should be left unchanged if an entry is not found. Experiments on various UNIX-like systems show that lots of different values occur in this situation: 0, ENOENT, EBADF, ESRCH, EWOULDBLOCK, EPERM, and probably others.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-endgrent/">endgrent</a></b>(3), <b><a href="/docs/linux/man/3-fgetgrent/">fgetgrent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-getpwnam/">getpwnam</a></b>(3), <b><a href="/docs/linux/man/3-setgrent/">setgrent</a></b>(3), <b><a href="/docs/linux/man/5-group/">group</a></b>(5)</p>
