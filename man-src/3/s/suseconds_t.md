---
title: "suseconds_t(3)"
name: "suseconds_t"
section: "3"
letter: "s"
url: "/docs/linux/man/3-suseconds_t/"
description: "time_t, suseconds_t, useconds_t – integer time"
---

<p>time_t, suseconds_t, useconds_t – integer time</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
typedef /* ... */  time_t;
#include &lt;sys/types.h&gt;
typedef /* ... */  suseconds_t;
typedef /* ... */  useconds_t;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>time_t</i></dt> 
<dd>Used for time in seconds. According to POSIX, it is an integer type of at least 64 bits.</dd> 
<dt><i>suseconds_t</i></dt> 
<dd>Used for time in microseconds. It is a signed integer type capable of storing values at least in the range [<b>-1</b>, <b>1000000</b>].</dd> 
<dt><i>useconds_t</i></dt> 
<dd>Used for time in microseconds. It is an unsigned integer type capable of storing values at least in the range [<b>0</b>, <b>1000000</b>].</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><i>time_t</i></dt> 
<dd>C11, POSIX.1-2024.</dd> 
<dt><i>suseconds_t</i></dt> 
<dd>POSIX.1-2024.</dd> 
<dt><i>useconds_t</i></dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><i>time_t</i></dt> 
<dd>C89, POSIX.1-1988.</dd> 
<dt><i>suseconds_t</i></dt> 
<dd>SUSv2, POSIX.1-2001 XSI, POSIX.1-2024.</dd> 
<dt><i>useconds_t</i></dt> 
<dd>SUSv1, POSIX.1-2001 XSI. Removed in POSIX.1-2008.</dd>
</dl> <h3>Header files</h3>
<p><i>&lt;sched.h&gt;</i> defines <i>time_t</i> since POSIX.1-2008.</p> <h3>time_t</h3>
<p>POSIX.1-2024 requires that the width of <i>time_t</i> is at least 64 bits; however, some systems still use 32 bits by default.</p> <h2>NOTES</h2>
<p>On some architectures, the width of <i>time_t</i> can be controlled with the feature test macro <b>_TIME_BITS</b>. See <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7).</p>
<p>The following headers also provide <i>time_t</i>: <i>&lt;sched.h&gt;</i>, <i>&lt;sys/msg.h&gt;</i>, <i>&lt;sys/select.h&gt;</i>, <i>&lt;sys/sem.h&gt;</i>, <i>&lt;sys/shm.h&gt;</i>, <i>&lt;sys/stat.h&gt;</i>, <i>&lt;sys/time.h&gt;</i>, <i>&lt;sys/types.h&gt;</i>, and <i>&lt;utime.h&gt;</i>.</p>
<p>The following headers also provide <i>suseconds_t</i>: <i>&lt;sys/select.h&gt;</i> and <i>&lt;sys/time.h&gt;</i>.</p>
<p>The following headers also provided <i>useconds_t</i>: <i>&lt;unistd.h&gt;</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-stime/">stime</a></b>(2), <b><a href="/docs/linux/man/2-time/">time</a></b>(2), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-difftime/">difftime</a></b>(3), <b><a href="/docs/linux/man/3-usleep/">usleep</a></b>(3), <b><a href="/docs/linux/man/3-timeval/">timeval</a></b>(3type)</p>
