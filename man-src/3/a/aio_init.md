---

title: "aio_init(3)"
name: "aio_init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aio_init/"
description: "aio_init – asynchronous I/O initialization"
---

<p>aio_init – asynchronous I/O initialization</p> <h2>LIBRARY</h2>
<p>Real-time library (<i>librt</i>, <i>-lrt</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE         /* See feature_test_macros(7) */
#include &lt;aio.h&gt;
void aio_init(const struct aioinit *init);</code></pre><h2>DESCRIPTION</h2>
<p>The GNU-specific <b>aio_init</b>() function allows the caller to provide tuning hints to the glibc POSIX AIO implementation. Use of this function is optional, but to be effective, it must be called before employing any other functions in the POSIX AIO API.</p>
<p>The tuning information is provided in the buffer pointed to by the argument <i>init</i>. This buffer is a structure of the following form:</p>

<pre>struct aioinit {
    int aio_threads;    /* Maximum number of threads */
    int aio_num;        /* Number of expected simultaneous
                           requests */
    int aio_locks;      /* Not used */
    int aio_usedba;     /* Not used */
    int aio_debug;      /* Not used */
    int aio_numusers;   /* Not used */
    int aio_idle_time;  /* Number of seconds before idle thread
                           terminates (since glibc 2.2) */
    int aio_reserved;
};
</pre><p>The following fields are used in the <i>aioinit</i> structure:</p>
<dl> 
<dt><i>aio_threads</i></dt> 
<dd>This field specifies the maximum number of worker threads that may be used by the implementation. If the number of outstanding I/O operations exceeds this limit, then excess operations will be queued until a worker thread becomes free. If this field is specified with a value less than 1, the value 1 is used. The default value is 20.</dd> 
<dt><i>aio_num</i></dt> 
<dd>This field should specify the maximum number of simultaneous I/O requests that the caller expects to enqueue. If a value less than 32 is specified for this field, it is rounded up to 32. The default value is 64.</dd> 
<dt><i>aio_idle_time</i></dt> 
<dd>This field specifies the amount of time in seconds that a worker thread should wait for further requests before terminating, after having completed a previous request. The default value is 1.</dd>
</dl> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-aio/">aio</a></b>(7)</p>
