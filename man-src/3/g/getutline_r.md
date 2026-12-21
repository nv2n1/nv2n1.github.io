---

title: "getutline_r(3)"
name: "getutline_r"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getutline_r/"
description: "getutent, getutid, getutline, pututline, setutent, endutent, utmpname – access utmp file entries"
---

<p>getutent, getutid, getutline, pututline, setutent, endutent, utmpname – access utmp file entries</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utmp.h&gt;
struct utmp *getutent(void);
struct utmp *getutid(const struct utmp *ut);
struct utmp *getutline(const struct utmp *ut);
struct utmp *pututline(const struct utmp *ut);
void setutent(void);
void endutent(void);
int utmpname(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>New applications should use the POSIX.1-specified &quot;utmpx&quot; versions of these functions; see STANDARDS.</p>
<p><b>utmpname</b>() sets the pathname of the utmp-format file for the other utmp functions to access. If <b>utmpname</b>() is not used to set the pathname before the other functions are used, they assume <b>_PATH_UTMP</b>, as defined in <i>&lt;paths.h&gt;</i>.</p>
<p><b>setutent</b>() rewinds the file pointer to the beginning of the utmp file. It is generally a good idea to call it before any of the other functions.</p>
<p><b>endutent</b>() closes the utmp file. It should be called when the user code is done accessing the file with the other functions.</p>
<p><b>getutent</b>() reads a line from the current file position in the utmp file. It returns a pointer to a structure containing the fields of the line. The definition of this structure is shown in <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5).</p>
<p><b>getutid</b>() searches forward from the current file position in the utmp file based upon <i>ut</i>. If <i>ut-&gt;ut_type</i> is one of <b>RUN_LVL</b>, <b>BOOT_TIME</b>, <b>NEW_TIME</b>, or <b>OLD_TIME</b>, <b>getutid</b>() will find the first entry whose <i>ut_type</i> field matches <i>ut-&gt;ut_type</i>. If <i>ut-&gt;ut_type</i> is one of <b>INIT_PROCESS</b>, <b>LOGIN_PROCESS</b>, <b>USER_PROCESS</b>, or <b>DEAD_PROCESS</b>, <b>getutid</b>() will find the first entry whose <i>ut_id</i> field matches <i>ut-&gt;ut_id</i>.</p>
<p><b>getutline</b>() searches forward from the current file position in the utmp file. It scans entries whose <i>ut_type</i> is <b>USER_PROCESS</b> or <b>LOGIN_PROCESS</b> and returns the first one whose <i>ut_line</i> field matches <i>ut-&gt;ut_line</i>.</p>
<p><b>pututline</b>() writes the <i>utmp</i> structure <i>ut</i> into the utmp file. It uses <b>getutid</b>() to search for the proper place in the file to insert the new entry. If it cannot find an appropriate slot for <i>ut</i>, <b>pututline</b>() will append the new entry to the end of the file.</p> <h2>RETURN VALUE</h2>
<p><b>getutent</b>(), <b>getutid</b>(), and <b>getutline</b>() return a pointer to a <i>struct utmp</i> on success, and NULL on failure (which includes the &quot;record not found&quot; case). This <i>struct utmp</i> is allocated in static storage, and may be overwritten by subsequent calls.</p>
<p>On success <b>pututline</b>() returns <i>ut</i>; on failure, it returns NULL.</p>
<p><b>utmpname</b>() returns 0 if the new name was successfully stored, or -1 on failure.</p>
<p>On failure, these functions <i>errno</i> set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>Record not found.</dd>
</dl>
<p><b>setutent</b>(), <b>pututline</b>(), and the <b>getut*</b>() functions can also fail for the reasons described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/run/utmp</i></dt> 
<dd>database of currently logged-in users</dd> 
<dt><i>/var/log/wtmp</i></dt> 
<dd>database of past user logins</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getutent ()</td> <td>Thread safety</td> <td>MT-Unsafe init race:utent race:utentbuf sig:ALRM timer</td> </tr> <tr> <td>getutid (), getutline ()</td> <td>Thread safety</td> <td>MT-Unsafe init race:utent sig:ALRM timer</td> </tr> <tr> <td>pututline ()</td> <td>Thread safety</td> <td>MT-Unsafe race:utent sig:ALRM timer</td> </tr> <tr> <td>setutent (), endutent (), utmpname ()</td> <td>Thread safety</td> <td>MT-Unsafe race:utent</td> </tr>
</table>
<p>In the above table, <i>utent</i> in <i>race:utent</i> signifies that if any of the functions <b>setutent</b>(), <b>getutent</b>(), <b>getutid</b>(), <b>getutline</b>(), <b>pututline</b>(), <b>utmpname</b>(), or <b>endutent</b>() are used in parallel in different threads of a program, then data races could occur.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>XPG2, SVr4.</p>
<p>In XPG2 and SVID 2 the function <b>pututline</b>() is documented to return void, and that is what it does on many systems (AIX, HP-UX). HP-UX introduces a new function <b>_pututline</b>() with the prototype given above for <b>pututline</b>().</p>
<p>All these functions are obsolete now on non-Linux systems. POSIX.1-2001 and POSIX.1-2008, following SUSv1, does not have any of these functions, but instead uses</p>
 <pre><b>#include &lt;utmpx.h&gt;</b></pre>
<pre><b>struct utmpx *getutxent(void);</b>
<b>struct utmpx *getutxid(const struct utmpx *);</b>
<b>struct utmpx *getutxline(const struct utmpx *);</b>
<b>struct utmpx *pututxline(const struct utmpx *);</b>
<b>void setutxent(void);</b>
<b>void endutxent(void);</b>
</pre> <p>These functions are provided by glibc, and perform the same task as their equivalents without the &quot;x&quot;, but use <i>struct utmpx</i>, defined on Linux to be the same as <i>struct utmp</i>. For completeness, glibc also provides <b>utmpxname</b>(), although this function is not specified by POSIX.1.</p>
<p>On some other systems, the <i>utmpx</i> structure is a superset of the <i>utmp</i> structure, with additional fields, and larger versions of the existing fields, and parallel files are maintained, often <i>/var/*/utmpx</i> and <i>/var/*/wtmpx</i>.</p>
<p>Linux glibc on the other hand does not use a parallel <i>utmpx</i> file since its <i>utmp</i> structure is already large enough. The &quot;x&quot; functions listed above are just aliases for their counterparts without the &quot;x&quot; (e.g., <b>getutxent</b>() is an alias for <b>getutent</b>()).</p> <h2>NOTES</h2> <h3>glibc notes</h3>
<p>The above functions are not thread-safe. glibc adds reentrant versions</p>

<pre><b>#include &lt;utmp.h&gt;</b></pre>
<pre><b>int getutent_r(struct utmp *</b><i>ubuf</i><b>, struct utmp **</b><i>ubufp</i><b>);</b>
<b>int getutid_r(struct utmp *</b><i>ut</i><b>,</b>
<b>              struct utmp *</b><i>ubuf</i><b>, struct utmp **</b><i>ubufp</i><b>);</b>
<b>int getutline_r(struct utmp *</b><i>ut</i><b>,</b>
<b>                struct utmp *</b><i>ubuf</i><b>, struct utmp **</b><i>ubufp</i><b>);</b></pre>
<p>Feature Test Macro Requirements for glibc (see <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7)):</p>
<p><b>getutent_r</b>(), <b>getutid_r</b>(), <b>getutline_r</b>():</p>
<pre>    _GNU_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */    _SVID_SOURCE || _BSD_SOURCE</pre>
<p>These functions are GNU extensions, analogs of the functions of the same name without the _r suffix. The <i>ubuf</i> argument gives these functions a place to store their result. On success, they return 0, and a pointer to the result is written in <i>*ubufp</i>. On error, these functions return -1. There are no utmpx equivalents of the above functions. (POSIX.1 does not specify such functions.)</p> <h2>EXAMPLES</h2>
<p>The following example adds and removes a utmp record, assuming it is run from within a pseudo terminal. For usage in a real application, you should check the return values of <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3) and <b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3).</p>

<pre>#include &lt;err.h&gt;
#include &lt;pwd.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
#include &lt;utmp.h&gt;
int
main(void)
{
    struct utmp entry;
    if (system(&quot;echo before adding entry:;who&quot;) == -1)
        err(EXIT_FAILURE, &quot;system&quot;);
    entry.ut_type = USER_PROCESS;
    entry.ut_pid = getpid();
    strcpy(entry.ut_line, ttyname(STDIN_FILENO) + strlen(&quot;/dev/&quot;));
    /* only correct for ptys named /dev/tty[pqr][0-9a-z] */
    strcpy(entry.ut_id, ttyname(STDIN_FILENO) + strlen(&quot;/dev/tty&quot;));
    entry.ut_time = time(NULL);
    strcpy(entry.ut_user, getpwuid(getuid())-&gt;pw_name);
    memset(entry.ut_host, 0, UT_HOSTSIZE);
    entry.ut_addr = 0;
    setutent();
    if (pututline(&amp;entry) == NULL)
        err(EXIT_FAILURE, &quot;pututline&quot;);
    if (system(&quot;echo after adding entry:;who&quot;) == -1)
        err(EXIT_FAILURE, &quot;system&quot;);
    entry.ut_type = DEAD_PROCESS;
    memset(entry.ut_line, 0, UT_LINESIZE);
    entry.ut_time = 0;
    memset(entry.ut_user, 0, UT_NAMESIZE);
    setutent();
    if (pututline(&amp;entry) == NULL)
        err(EXIT_FAILURE, &quot;pututline&quot;);
    if (system(&quot;echo after removing entry:;who&quot;) == -1)
        err(EXIT_FAILURE, &quot;system&quot;);
    endutent();
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getutmp/">getutmp</a></b>(3), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</p>
