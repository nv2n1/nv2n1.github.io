---

title: "stime(2)"
name: "stime"
section: "2"
letter: "s"
url: "/docs/linux/man/2-stime/"
description: "stime – set time"
---

<p>stime – set time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
[[deprecated]] int stime(const time_t *t);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>stime():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>NOTE</b>: This function is deprecated; use <b><a href="/docs/linux/man/2-clock_settime/">clock_settime</a></b>(2) instead.</p>
<p><b>stime</b>() sets the system's idea of the time and date. The time, pointed to by <i>t</i>, is measured in seconds since the Epoch, 1970-01-01 00:00:00 +0000 (UTC). <b>stime</b>() may be executed only by the superuser.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Error in getting information from user space.</dd> 
<dt><b>EPERM</b></dt> 
<dd>The calling process has insufficient privilege. Under Linux, the <b>CAP_SYS_TIME</b> privilege is required.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVr4.</p>
<p>Starting with glibc 2.31, this function is no longer available to newly linked applications and is no longer declared in <i>&lt;time.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-date/">date</a></b>(1), <b><a href="/docs/linux/man/2-settimeofday/">settimeofday</a></b>(2), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
