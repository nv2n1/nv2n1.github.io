---
title: "system_data_types(7)"
name: "system_data_types"
section: "7"
letter: "s"
url: "/docs/linux/man/7-system_data_types/"
description: "system_data_types – overview of system data types"
---

<p>system_data_types – overview of system data types</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><i>siginfo_t</i></dt> 

</dl>
<p><i>Include</i>: <i>&lt;signal.h&gt;</i>. Alternatively, <i>&lt;sys/wait.h&gt;</i>.</p>
<pre>typedef struct {
    int      si_signo;  /* Signal number */
    int      si_code;   /* Signal code */
    pid_t    si_pid;    /* Sending process ID */
    uid_t    si_uid;    /* Real user ID of sending process */
    void    *si_addr;   /* Memory location which caused fault */
    int      si_status; /* Exit value or signal */
    union sigval si_value;  /* Signal value */
} siginfo_t;
</pre>
<p>Information associated with a signal. For further details on this structure (including additional, Linux-specific fields), see <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2).</p>
<p><i>Conforming to</i>: POSIX.1-2001 and later.</p>
<p><i>See also</i>: <b><a href="/docs/linux/man/2-pidfd_send_signal/">pidfd_send_signal</a></b>(2), <b><a href="/docs/linux/man/2-rt_sigqueueinfo/">rt_sigqueueinfo</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), <b><a href="/docs/linux/man/3-psiginfo/">psiginfo</a></b>(3)</p> <dl> 
<dt><i>sigset_t</i></dt> 

</dl>
<p><i>Include</i>: <i>&lt;signal.h&gt;</i>. Alternatively, <i>&lt;spawn.h&gt;</i>, or <i>&lt;sys/select.h&gt;</i>.</p><p>This is a type that represents a set of signals. According to POSIX, this shall be an integer or structure type.</p>
<p><i>Conforming to</i>: POSIX.1-2001 and later.</p>
<p><i>See also</i>: <b><a href="/docs/linux/man/2-epoll_pwait/">epoll_pwait</a></b>(2), <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2), <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-sigpending/">sigpending</a></b>(2), <b><a href="/docs/linux/man/2-sigprocmask/">sigprocmask</a></b>(2), <b><a href="/docs/linux/man/2-sigsuspend/">sigsuspend</a></b>(2), <b><a href="/docs/linux/man/2-sigwaitinfo/">sigwaitinfo</a></b>(2), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p> <h2>NOTES</h2>
<p>The structures described in this manual page shall contain, at least, the members shown in their definition, in no particular order.</p>
<p>Most of the integer types described in this page don't have a corresponding length modifier for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) and the <b><a href="/docs/linux/man/3-scanf/">scanf</a></b>(3) families of functions. To print a value of an integer type that doesn't have a length modifier, it should be converted to <i>intmax_t</i> or <i>uintmax_t</i> by an explicit cast. To scan into a variable of an integer type that doesn't have a length modifier, an intermediate temporary variable of type <i>intmax_t</i> or <i>uintmax_t</i> should be used. When copying from the temporary variable to the destination variable, the value could overflow. If the type has upper and lower limits, the user should check that the value is within those limits, before actually copying the value. The example below shows how these conversions should be done.</p> <h3>Conventions used in this page</h3>
<p>In &quot;Conforming to&quot; we only concern ourselves with C99 and later and POSIX.1-2001 and later. Some types may be specified in earlier versions of one of these standards, but in the interests of simplicity we omit details from earlier standards.</p>
<p>In &quot;Include&quot;, we first note the &quot;primary&quot; header(s) that define the type according to either the C or POSIX.1 standards. Under &quot;Alternatively&quot;, we note additional headers that the standards specify shall define the type.</p> <h2>EXAMPLES</h2>
<p>The program shown below scans from a string and prints a value stored in a variable of an integer type that doesn't have a length modifier. The appropriate conversions from and to <i>intmax_t</i>, and the appropriate range checks, are used as explained in the notes section above.</p>

<pre>#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/types.h&gt;
int
main (void)
{
    static const char *const str = &quot;500000 us in half a second&quot;;
    suseconds_t us;
    intmax_t    tmp;
    /* Scan the number from the string into the temporary variable.  */
    sscanf(str, &quot;%jd&quot;, &amp;tmp);
    /* Check that the value is within the valid range of suseconds_t.  */
    if (tmp &lt; -1 || tmp &gt; 1000000) {
        fprintf(stderr, &quot;Scanned value outside valid range!\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Copy the value to the suseconds_t variable 'us'.  */
    us = tmp;
    /* Even though suseconds_t can hold the value -1, this isn't
       a sensible number of microseconds.  */
    if (us &lt; 0) {
        fprintf(stderr, &quot;Scanned value shouldn't be negative!\n&quot;);
        exit(EXIT_FAILURE);
    }
    /* Print the value.  */
    printf(&quot;There are %jd microseconds in half a second.\n&quot;,
            (intmax_t) us);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7), <b><a href="/docs/linux/man/7-standards/">standards</a></b>(7)</p>
