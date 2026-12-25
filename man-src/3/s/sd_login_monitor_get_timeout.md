---
title: "sd_login_monitor_get_timeout(3)"
name: "sd_login_monitor_get_timeout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_login_monitor_get_timeout/"
description: "sd_login_monitor_new, sd_login_monitor_unref, sd_login_monitor_unrefp, sd_login_monitor_flush, sd_login_monitor_get_fd, sd_login_monitor_get_events, sd_login_monitor_get_timeout, sd_login_monitor – Monitor login sessions, seats, users and virtual machines/containers"
---

<p>sd_login_monitor_new, sd_login_monitor_unref, sd_login_monitor_unrefp, sd_login_monitor_flush, sd_login_monitor_get_fd, sd_login_monitor_get_events, sd_login_monitor_get_timeout, sd_login_monitor – Monitor login sessions, seats, users and virtual machines/containers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-login.h&gt;
int
    sd_login_monitor_new(const char *category,
    sd_login_monitor **ret);
sd_login_monitor
    *sd_login_monitor_unref(sd_login_monitor *m);
void
    sd_login_monitor_unrefp(sd_login_monitor **m);
int
    sd_login_monitor_flush(sd_login_monitor *m);
int
    sd_login_monitor_get_fd(sd_login_monitor *m);
int
    sd_login_monitor_get_events(sd_login_monitor *m);
int
    sd_login_monitor_get_timeout(sd_login_monitor *m,
    uint64_t *timeout_usec);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_login_monitor_new()</b> may be used to monitor login sessions, users, seats, and virtual machines/containers. Via a monitor object a file descriptor can be integrated into an application defined event loop which is woken up each time a user logs in, logs out or a seat is added or removed, or a session, user, seat or virtual machine/container changes state otherwise. The first parameter takes a string which can be &quot;seat&quot; (to get only notifications about seats being added, removed or changed), &quot;session&quot; (to get only notifications about sessions being created or removed or changed), &quot;uid&quot; (to get only notifications when a user changes state in respect to logins) or &quot;machine&quot; (to get only notifications when a virtual machine or container is started or stopped). If notifications shall be generated in all these conditions, <b>NULL</b> may be passed. Note that in the future additional categories may be defined. The second parameter returns a monitor object and needs to be freed with the <b>sd_login_monitor_unref()</b> call after use.</p>
<p><b>sd_login_monitor_unref()</b> may be used to destroy a monitor object. Note that this will invalidate any file descriptor returned by <b>sd_login_monitor_get_fd()</b>.</p>
<p><b>sd_login_monitor_unrefp()</b> is similar to <b>sd_login_monitor_unref()</b> but takes a pointer to a pointer to an <b>sd_login_monitor</b> object. This call is useful in conjunction with GCC's and LLVM's <b>Clean-up Variable Attribute</b>[1]. Note that this function is defined as inline function. Use a declaration like the following, in order to allocate a login monitor object that is freed automatically as the code block is left:</p>
 <pre>{
  __attribute__((cleanup(sd_login_monitor_unrefp))) sd_login_monitor *m = NULL;
  int r;
  ...
  r = sd_login_monitor_new(NULL, &amp;m);
  if (r &lt; 0) {
    errno = -r;
    fprintf(stderr, &quot;Failed to allocate login monitor object: %m\n&quot;);
  }
  ...
}</pre> <p><b>sd_login_monitor_flush()</b> may be used to reset the wakeup state of the monitor object. Whenever an event causes the monitor to wake up the event loop via the file descriptor this function needs to be called to reset the wake-up state. If this call is not invoked, the file descriptor will immediately wake up the event loop again.</p>
<p><b>sd_login_monitor_unref()</b> and <b>sd_login_monitor_unrefp()</b> execute no operation if the passed in monitor object is <b>NULL</b>.</p>
<p><b>sd_login_monitor_get_fd()</b> may be used to retrieve the file descriptor of the monitor object that may be integrated in an application defined event loop, based around <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2) or a similar interface. The application should include the returned file descriptor as wake-up source for the events mask returned by <b>sd_login_monitor_get_events()</b>. It should pass a timeout value as returned by <b>sd_login_monitor_get_timeout()</b>. Whenever a wake-up is triggered the file descriptor needs to be reset via <b>sd_login_monitor_flush()</b>. An application needs to reread the login state with a function like <b><a href="/docs/linux/man/3-sd_get_seats/">sd_get_seats</a></b>(3) or similar to determine what changed.</p>
<p><b>sd_login_monitor_get_events()</b> will return the <b>poll()</b> mask to wait for. This function will return a combination of <b>POLLIN</b>, <b>POLLOUT</b> and similar to fill into the &quot;.events&quot; field of <i>struct pollfd</i>.</p>
<p><b>sd_login_monitor_get_timeout()</b> will return a timeout value for usage in <b>poll()</b>. This returns a value in microseconds since the epoch of <b>CLOCK_MONOTONIC</b> for timing out <b>poll()</b> in <i>timeout_usec</i>. See <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2) for details about <b>CLOCK_MONOTONIC</b>. If there is no timeout to wait for this will fill in <b>(uint64_t) -1</b> instead. Note that <b>poll()</b> takes a relative timeout in milliseconds rather than an absolute timeout in microseconds. To convert the absolute 'μs' timeout into relative 'ms', use code like the following:</p>
 <pre>uint64_t t;
int msec;
sd_login_monitor_get_timeout(m, &amp;t);
if (t == (uint64_t) -1)
  msec = -1;
else {
  struct timespec ts;
  uint64_t n;
  clock_gettime(CLOCK_MONOTONIC, &amp;ts);
  n = (uint64_t) ts.tv_sec * 1000000 + ts.tv_nsec / 1000;
  msec = t &gt; n ? (int) ((t - n + 999) / 1000) : 0;
}</pre> <p>The code above does not do any error checking for brevity's sake. The calculated <i>msec</i> integer can be passed directly as <b>poll()</b>'s timeout parameter.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sd_login_monitor_new()</b>, <b>sd_login_monitor_flush()</b> and <b>sd_login_monitor_get_timeout()</b> return 0 or a positive integer. On success, <b>sd_login_monitor_get_fd()</b> returns a Unix file descriptor. On success, <b>sd_login_monitor_get_events()</b> returns a combination of <b>POLLIN</b>, <b>POLLOUT</b> and suchlike. On failure, these calls return a negative errno-style error code.</p>
<p><b>sd_login_monitor_unref()</b> always returns <b>NULL</b>.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>An input parameter was invalid (out of range, or <b>NULL</b>, where that is not accepted). The specified category to watch is not known.</p>
<p><b>-ENOMEM</b></p>
<p>Memory allocation failed.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_login_monitor_get_events()</b> and <b>sd_login_monitor_get_timeout()</b> were added in version 201.</p>
<p><b>sd_login_monitor_unrefp()</b> was added in version 229.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-sd-login/">sd-login</a></b>(3), <b><a href="/docs/linux/man/3-sd_get_seats/">sd_get_seats</a></b>(3), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Clean-up Variable Attribute</dd>
</dl>
<p>https://gcc.gnu.org/onlinedocs/gcc/Common-Variable-Attributes.html</p>
