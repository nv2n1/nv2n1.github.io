---

title: "ftrylockfile(3)"
name: "ftrylockfile"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ftrylockfile/"
description: "flockfile, ftrylockfile, funlockfile – lock FILE for stdio"
---

<p>flockfile, ftrylockfile, funlockfile – lock FILE for stdio</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
void flockfile(FILE *filehandle);
int ftrylockfile(FILE *filehandle);
void funlockfile(FILE *filehandle);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>All functions shown above:</p><pre><code>    /* Since glibc 2.24: */ _POSIX_C_SOURCE &gt;= 199309L
        || /* glibc &lt;= 2.23: */ _POSIX_C_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The stdio functions are thread-safe. This is achieved by assigning to each <i>FILE</i> object a lockcount and (if the lockcount is nonzero) an owning thread. For each library call, these functions wait until the <i>FILE</i> object is no longer locked by a different thread, then lock it, do the requested I/O, and unlock the object again.</p>
<p>(Note: this locking has nothing to do with the file locking done by functions like <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2) and <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3).)</p>
<p>All this is invisible to the C-programmer, but there may be two reasons to wish for more detailed control. On the one hand, maybe a series of I/O actions by one thread belongs together, and should not be interrupted by the I/O of some other thread. On the other hand, maybe the locking overhead should be avoided for greater efficiency.</p>
<p>To this end, a thread can explicitly lock the <i>FILE</i> object, then do its series of I/O actions, then unlock. This prevents other threads from coming in between. If the reason for doing this was to achieve greater efficiency, one does the I/O with the nonlocking versions of the stdio functions: with <b><a href="/docs/linux/man/3-getc_unlocked/">getc_unlocked</a></b>(3) and <b><a href="/docs/linux/man/3-putc_unlocked/">putc_unlocked</a></b>(3) instead of <b><a href="/docs/linux/man/3-getc/">getc</a></b>(3) and <b><a href="/docs/linux/man/3-putc/">putc</a></b>(3).</p>
<p>The <b>flockfile</b>() function waits for <i>*filehandle</i> to be no longer locked by a different thread, then makes the current thread owner of <i>*filehandle</i>, and increments the lockcount.</p>
<p>The <b>funlockfile</b>() function decrements the lock count.</p>
<p>The <b>ftrylockfile</b>() function is a nonblocking version of <b>flockfile</b>(). It does nothing in case some other thread owns <i>*filehandle</i>, and it obtains ownership and increments the lockcount otherwise.</p> <h2>RETURN VALUE</h2>
<p>The <b>ftrylockfile</b>() function returns zero for success (the lock was obtained), and nonzero for failure.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>flockfile (), ftrylockfile (), funlockfile ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p>These functions are available when <b>_POSIX_THREAD_SAFE_FUNCTIONS</b> is defined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-unlocked_stdio/">unlocked_stdio</a></b>(3)</p>
