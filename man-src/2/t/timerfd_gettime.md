---

title: "timerfd_gettime(2)"
name: "timerfd_gettime"
section: "2"
letter: "t"
url: "/docs/linux/man/2-timerfd_gettime/"
description: "timerfd_create, timerfd_settime, timerfd_gettime – timers that notify via file descriptors"
---

<p>timerfd_create, timerfd_settime, timerfd_gettime – timers that notify via file descriptors</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/timerfd.h&gt;
int timerfd_create(int clockid, int flags);
int timerfd_settime(int fd, int flags,
                    const struct itimerspec *new_value,
                    struct itimerspec *_Nullable old_value);
int timerfd_gettime(int fd, struct itimerspec *curr_value);</code></pre><h2>DESCRIPTION</h2>
<p>These system calls create and operate on a timer that delivers timer expiration notifications via a file descriptor. They provide an alternative to the use of <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) or <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), with the advantage that the file descriptor may be monitored by <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</p>
<p>The use of these three system calls is analogous to the use of <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), and <b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2). (There is no analog of <b><a href="/docs/linux/man/2-timer_getoverrun/">timer_getoverrun</a></b>(2), since that functionality is provided by <b><a href="/docs/linux/man/2-read/">read</a></b>(2), as described below.)</p> <h3>timerfd_create()</h3>
<p><b>timerfd_create</b>() creates a new timer object, and returns a file descriptor that refers to that timer. The <i>clockid</i> argument specifies the clock that is used to mark the progress of the timer, and must be one of the following:</p>
<dl> 
<dt><b>CLOCK_REALTIME</b></dt> 
<dd>A settable system-wide real-time clock.</dd> 
<dt><b>CLOCK_MONOTONIC</b></dt> 
<dd>A nonsettable monotonically increasing clock that measures time from some unspecified point in the past that does not change after system startup.</dd> 
<dt><b>CLOCK_BOOTTIME</b> (Since Linux 3.15)</dt> 
<dd>Like <b>CLOCK_MONOTONIC</b>, this is a monotonically increasing clock. However, whereas the <b>CLOCK_MONOTONIC</b> clock does not measure the time while a system is suspended, the <b>CLOCK_BOOTTIME</b> clock does include the time during which the system is suspended. This is useful for applications that need to be suspend-aware. <b>CLOCK_REALTIME</b> is not suitable for such applications, since that clock is affected by discontinuous changes to the system clock.</dd> 
<dt><b>CLOCK_REALTIME_ALARM</b> (since Linux 3.11)</dt> 
<dd>This clock is like <b>CLOCK_REALTIME</b>, but will wake the system if it is suspended. The caller must have the <b>CAP_WAKE_ALARM</b> capability in order to set a timer against this clock.</dd> 
<dt><b>CLOCK_BOOTTIME_ALARM</b> (since Linux 3.11)</dt> 
<dd>This clock is like <b>CLOCK_BOOTTIME</b>, but will wake the system if it is suspended. The caller must have the <b>CAP_WAKE_ALARM</b> capability in order to set a timer against this clock.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/2-clock_getres/">clock_getres</a></b>(2) for some further details on the above clocks.</p>
<p>The current value of each of these clocks can be retrieved using <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2).</p>
<p>Starting with Linux 2.6.27, the following values may be bitwise ORed in <i>flags</i> to change the behavior of <b>timerfd_create</b>():</p>
<dl> 
<dt><b>TFD_NONBLOCK</b></dt> 
<dd>Set the <b>O_NONBLOCK</b> file status flag on the open file description (see <b><a href="/docs/linux/man/2-open/">open</a></b>(2)) referred to by the new file descriptor. Using this flag saves extra calls to <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) to achieve the same result.</dd> 
<dt><b>TFD_CLOEXEC</b></dt> 
<dd>Set the close-on-exec (<b>FD_CLOEXEC</b>) flag on the new file descriptor. See the description of the <b>O_CLOEXEC</b> flag in <b><a href="/docs/linux/man/2-open/">open</a></b>(2) for reasons why this may be useful.</dd>
</dl>
<p>In Linux versions up to and including 2.6.26, <i>flags</i> must be specified as zero.</p> <h3>timerfd_settime()</h3>
<p><b>timerfd_settime</b>() arms (starts) or disarms (stops) the timer referred to by the file descriptor <i>fd</i>.</p>
<p>The <i>new_value</i> argument specifies the initial expiration and interval for the timer. The <i>itimerspec</i> structure used for this argument is described in <b>itimerspec</b>(3type).</p>
<p><i>new_value.it_value</i> specifies the initial expiration of the timer, in seconds and nanoseconds. Setting either field of <i>new_value.it_value</i> to a nonzero value arms the timer. Setting both fields of <i>new_value.it_value</i> to zero disarms the timer.</p>
<p>Setting one or both fields of <i>new_value.it_interval</i> to nonzero values specifies the period, in seconds and nanoseconds, for repeated timer expirations after the initial expiration. If both fields of <i>new_value.it_interval</i> are zero, the timer expires just once, at the time specified by <i>new_value.it_value</i>.</p>
<p>By default, the initial expiration time specified in <i>new_value</i> is interpreted relative to the current time on the timer's clock at the time of the call (i.e., <i>new_value.it_value</i> specifies a time relative to the current value of the clock specified by <i>clockid</i>). An absolute timeout can be selected via the <i>flags</i> argument.</p>
<p>The <i>flags</i> argument is a bit mask that can include the following values:</p>
<dl> 
<dt><b>TFD_TIMER_ABSTIME</b></dt> 
<dd>Interpret <i>new_value.it_value</i> as an absolute value on the timer's clock. The timer will expire when the value of the timer's clock reaches the value specified in <i>new_value.it_value</i>.</dd> 
<dt><b>TFD_TIMER_CANCEL_ON_SET</b></dt> 
<dd>If this flag is specified along with <b>TFD_TIMER_ABSTIME</b> and the clock for this timer is <b>CLOCK_REALTIME</b> or <b>CLOCK_REALTIME_ALARM</b>, then mark this timer as cancelable if the real-time clock undergoes a discontinuous change (<b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2), <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2), or similar). When such changes occur, a current or future <b><a href="/docs/linux/man/2-read/">read</a></b>(2) from the file descriptor will fail with the error <b>ECANCELED</b>.</dd>
</dl>
<p>If the <i>old_value</i> argument is not NULL, then the <i>itimerspec</i> structure that it points to is used to return the setting of the timer that was current at the time of the call; see the description of <b>timerfd_gettime</b>() following.</p> <h3>timerfd_gettime()</h3>
<p><b>timerfd_gettime</b>() returns, in <i>curr_value</i>, an <i>itimerspec</i> structure that contains the current setting of the timer referred to by the file descriptor <i>fd</i>.</p>
<p>The <i>it_value</i> field returns the amount of time until the timer will next expire. If both fields of this structure are zero, then the timer is currently disarmed. This field always contains a relative value, regardless of whether the <b>TFD_TIMER_ABSTIME</b> flag was specified when setting the timer.</p>
<p>The <i>it_interval</i> field returns the interval of the timer. If both fields of this structure are zero, then the timer is set to expire just once, at the time specified by <i>curr_value.it_value</i>.</p> <h3>Operating on a timer file descriptor</h3>
<p>The file descriptor returned by <b>timerfd_create</b>() supports the following additional operations:</p>
<dl> 
<dt><b><a href="/docs/linux/man/2-read/">read</a></b>(2)</dt> 
<dd>If the timer has already expired one or more times since its settings were last modified using <b>timerfd_settime</b>(), or since the last successful <b><a href="/docs/linux/man/2-read/">read</a></b>(2), then the buffer given to <b><a href="/docs/linux/man/2-read/">read</a></b>(2) returns an unsigned 8-byte integer (<i>uint64_t</i>) containing the number of expirations that have occurred. (The returned value is in host byte order—that is, the native byte order for integers on the host machine.)</dd>
<dd>If no timer expirations have occurred at the time of the <b><a href="/docs/linux/man/2-read/">read</a></b>(2), then the call either blocks until the next timer expiration, or fails with the error <b>EAGAIN</b> if the file descriptor has been made nonblocking (via the use of the <b><a href="/docs/linux/man/2-fcntl/">fcntl</a></b>(2) <b>F_SETFL</b> operation to set the <b>O_NONBLOCK</b> flag).</dd> 
 
<dd>A <b><a href="/docs/linux/man/2-read/">read</a></b>(2) fails with the error <b>EINVAL</b> if the size of the supplied buffer is less than 8 bytes.</dd> 
 
<dd>If the associated clock is either <b>CLOCK_REALTIME</b> or <b>CLOCK_REALTIME_ALARM</b>, the timer is absolute (<b>TFD_TIMER_ABSTIME</b>), and the flag <b>TFD_TIMER_CANCEL_ON_SET</b> was specified when calling <b>timerfd_settime</b>(), then <b><a href="/docs/linux/man/2-read/">read</a></b>(2) fails with the error <b>ECANCELED</b> if the real-time clock undergoes a discontinuous change. (This allows the reading application to discover such discontinuous changes to the clock.)</dd> 
 
<dd>If the associated clock is either <b>CLOCK_REALTIME</b> or <b>CLOCK_REALTIME_ALARM</b>, the timer is absolute (<b>TFD_TIMER_ABSTIME</b>), and the flag <b>TFD_TIMER_CANCEL_ON_SET</b> was <i>not</i> specified when calling <b>timerfd_settime</b>(), then a discontinuous negative change to the clock (e.g., <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2)) may cause <b><a href="/docs/linux/man/2-read/">read</a></b>(2) to unblock, but return a value of 0 (i.e., no bytes read), if the clock change occurs after the time expired, but before the <b><a href="/docs/linux/man/2-read/">read</a></b>(2) on the file descriptor.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/2-poll/">poll</a></b>(2)</dt> 
 
<dt><b><a href="/docs/linux/man/2-select/">select</a></b>(2)</dt> 
 
<dt>(and similar)</dt> 
<dd>The file descriptor is readable (the <b><a href="/docs/linux/man/2-select/">select</a></b>(2) <i>readfds</i> argument; the <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) <b>POLLIN</b> flag) if one or more timer expirations have occurred.</dd>
<dd>The file descriptor also supports the other file-descriptor multiplexing APIs: <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2), and <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7).</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</dt> 
<dd>The following timerfd-specific command is supported:</dd>
</dl> <dl> 
<dt><b>TFD_IOC_SET_TICKS</b> (since Linux 3.17)</dt> 
<dd>Adjust the number of timer expirations that have occurred. The argument is a pointer to a nonzero 8-byte integer (<i>uint64_t</i>*) containing the new number of expirations. Once the number is set, any waiter on the timer is woken up. The only purpose of this command is to restore the expirations for the purpose of checkpoint/restore. This operation is available only if the kernel was configured with the <b>CONFIG_CHECKPOINT_RESTORE</b> option.</dd>
</dl> <dl> 
<dt><b><a href="/docs/linux/man/2-close/">close</a></b>(2)</dt> 
<dd>When the file descriptor is no longer required it should be closed. When all file descriptors associated with the same timer object have been closed, the timer is disarmed and its resources are freed by the kernel.</dd>
</dl> <h3>fork(2) semantics</h3>
<p>After a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), the child inherits a copy of the file descriptor created by <b>timerfd_create</b>(). The file descriptor refers to the same underlying timer object as the corresponding file descriptor in the parent, and <b><a href="/docs/linux/man/2-read/">read</a></b>(2)s in the child will return information about expirations of the timer.</p> <h3>execve(2) semantics</h3>
<p>A file descriptor created by <b>timerfd_create</b>() is preserved across <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), and continues to generate timer expirations if the timer was armed.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>timerfd_create</b>() returns a new file descriptor. On error, -1 is returned and <i>errno</i> is set to indicate the error.</p>
<p><b>timerfd_settime</b>() and <b>timerfd_gettime</b>() return 0 on success; on error they return -1, and set <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p><b>timerfd_create</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>clockid</i> is not valid.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is invalid; or, in Linux 2.6.26 or earlier, <i>flags</i> is nonzero.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>ENODEV</b></dt> 
<dd>Could not mount (internal) anonymous inode device.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient kernel memory to create the timer.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>clockid</i> was <b>CLOCK_REALTIME_ALARM</b> or <b>CLOCK_BOOTTIME_ALARM</b> but the caller did not have the <b>CAP_WAKE_ALARM</b> capability.</dd>
</dl>
<p><b>timerfd_settime</b>() and <b>timerfd_gettime</b>() can fail with the following errors:</p>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>fd</i> is not a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd><i>new_value</i>, <i>old_value</i>, or <i>curr_value</i> is not a valid pointer.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>fd</i> is not a valid timerfd file descriptor.</dd>
</dl>
<p><b>timerfd_settime</b>() can also fail with the following errors:</p>
<dl> 
<dt><b>ECANCELED</b></dt> 
<dd>See NOTES.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>new_value</i> is not properly initialized (one of the <i>tv_nsec</i> falls outside the range zero to 999,999,999).</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>flags</i> is invalid.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.6.25, glibc 2.8.</p> <h2>NOTES</h2>
<p>Suppose the following scenario for <b>CLOCK_REALTIME</b> or <b>CLOCK_REALTIME_ALARM</b> timer that was created with <b>timerfd_create</b>():</p>
<dl> 
<dt>(1)</dt> 
<dd>The timer has been started (<b>timerfd_settime</b>()) with the <b>TFD_TIMER_ABSTIME</b> and <b>TFD_TIMER_CANCEL_ON_SET</b> flags;</dd> 
<dt>(2)</dt> 
<dd>A discontinuous change (e.g., <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2)) is subsequently made to the <b>CLOCK_REALTIME</b> clock; and</dd> 
<dt>(3)</dt> 
<dd>the caller once more calls <b>timerfd_settime</b>() to rearm the timer (without first doing a <b><a href="/docs/linux/man/2-read/">read</a></b>(2) on the file descriptor).</dd>
</dl>
<p>In this case the following occurs:</p>
<dl> 
<dt>•</dt> 
<dd>The <b>timerfd_settime</b>() returns -1 with <i>errno</i> set to <b>ECANCELED</b>. (This enables the caller to know that the previous timer was affected by a discontinuous change to the clock.)</dd> 
<dt>•</dt> 
<dd>The timer <i>is successfully rearmed</i> with the settings provided in the second <b>timerfd_settime</b>() call. (This was probably an implementation accident, but won't be fixed now, in case there are applications that depend on this behavior.)</dd>
</dl> <h2>BUGS</h2>
<p>Currently, <b>timerfd_create</b>() supports fewer types of clock IDs than <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2).</p> <h2>EXAMPLES</h2>
<p>The following program creates a timer and then monitors its progress. The program accepts up to three command-line arguments. The first argument specifies the number of seconds for the initial expiration of the timer. The second argument specifies the interval for the timer, in seconds. The third argument specifies the number of times the program should allow the timer to expire before terminating. The second and third command-line arguments are optional.</p>
<p>The following shell session demonstrates the use of the program:</p>

<pre>$<b> a.out 3 1 100</b>
0.000:	timer started
3.000:	read: 1; total=1
4.000:	read: 1; total=2
<b>^Z </b>                 # type control-Z to suspend the program
[1]+  Stopped                 ./timerfd3_demo 3 1 100
$ <b>fg</b>                # Resume execution after a few seconds
a.out 3 1 100
9.660:	read: 5; total=7
10.000:	read: 1; total=8
11.000:	read: 1; total=9
<b>^C </b>                 # type control-C to suspend the program
</pre><h3>Program source</h3>

<pre>#include &lt;err.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;sys/timerfd.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;time.h&gt;
#include &lt;unistd.h&gt;
static void
print_elapsed_time(void)
{
    int                     secs, nsecs;
    static int              first_call = 1;
    struct timespec         curr;
    static struct timespec  start;
    if (first_call) {
        first_call = 0;
        if (clock_gettime(CLOCK_MONOTONIC, &amp;start) == -1)
            err(EXIT_FAILURE, &quot;clock_gettime&quot;);
    }
    if (clock_gettime(CLOCK_MONOTONIC, &amp;curr) == -1)
        err(EXIT_FAILURE, &quot;clock_gettime&quot;);
    secs = curr.tv_sec - start.tv_sec;
    nsecs = curr.tv_nsec - start.tv_nsec;
    if (nsecs &lt; 0) {
        secs--;
        nsecs += 1000000000;
    }
    printf(&quot;%d.%03d:\t&quot;, secs, (nsecs + 500000) / 1000000);
}
int
main(int argc, char *argv[])
{
    int                fd;
    ssize_t            s;
    uint64_t           expir, tot_expir, max_expir;
    struct timespec    now;
    struct itimerspec  new_value;
    if (argc != 2 &amp;&amp; argc != 4) {
        fprintf(stderr, &quot;%s init-secs [interval-secs max-num-expir]\n&quot;,
                argv[0]);
        exit(EXIT_FAILURE);
    }
    if (clock_gettime(CLOCK_REALTIME, &amp;now) == -1)
        err(EXIT_FAILURE, &quot;clock_gettime&quot;);
    /* Create a CLOCK_REALTIME absolute timer with initial
       expiration and interval as specified in command line.  */
    new_value.it_value.tv_sec = now.tv_sec + atoi(argv[1]);
    new_value.it_value.tv_nsec = now.tv_nsec;
    if (argc == 2) {
        new_value.it_interval.tv_sec = 0;
        max_expir = 1;
    } else {
        new_value.it_interval.tv_sec = atoi(argv[2]);
        max_expir = atoi(argv[3]);
    }
    new_value.it_interval.tv_nsec = 0;
    fd = timerfd_create(CLOCK_REALTIME, 0);
    if (fd == -1)
        err(EXIT_FAILURE, &quot;timerfd_create&quot;);
    if (timerfd_settime(fd, TFD_TIMER_ABSTIME, &amp;new_value, NULL) == -1)
        err(EXIT_FAILURE, &quot;timerfd_settime&quot;);
    print_elapsed_time();
    printf(&quot;timer started\n&quot;);
    for (tot_expir = 0; tot_expir &lt; max_expir;) {
        s = read(fd, &amp;expir, sizeof(uint64_t));
        if (s != sizeof(uint64_t))
            err(EXIT_FAILURE, &quot;read&quot;);
        tot_expir += expir;
        print_elapsed_time();
        printf(&quot;read: %w64u; total=%w64u\n&quot;, expir, tot_expir);
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-eventfd/">eventfd</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2), <b><a href="/docs/linux/man/2-signalfd/">signalfd</a></b>(2), <b><a href="/docs/linux/man/2-timer_create/">timer_create</a></b>(2), <b><a href="/docs/linux/man/2-timer_gettime/">timer_gettime</a></b>(2), <b><a href="/docs/linux/man/2-timer_settime/">timer_settime</a></b>(2), <b><a href="/docs/linux/man/3-timespec/">timespec</a></b>(3), <b><a href="/docs/linux/man/7-epoll/">epoll</a></b>(7), <b><a href="/docs/linux/man/7-time/">time</a></b>(7)</p>
