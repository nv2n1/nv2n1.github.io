---
title: "io_uring_register_clock(3)"
name: "io_uring_register_clock"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io_uring_register_clock/"
description: "io_uring_register_clock – set clock source for event waiting"
---

<p>io_uring_register_clock – set clock source for event waiting</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;liburing.h&gt;
int io_uring_register_clock(struct io_uring *ring,
                            struct io_uring_clock_register *arg);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>io_uring_register_clock</b>(3) function registers which clock source should be used by io_uring, when an application waits for event completions. The <i>ring</i> argument should point to the ring in question, and the <i>arg</i> argument should be a pointer to a <b>struct io_uring_clock_register .</b></p>
<p>The <i>arg</i> argument must be filled in with the appropriate information. It looks as follows:</p>

<pre>struct io_uring_clock_register {
    __u32 clockid;
    __u32 __resv[3];
};
</pre><p>The <i>clockid</i> field must contain the clock source, with valid sources being:</p>
<dl> 
<dt><b>CLOCK_MONOTONIC</b></dt> 
<dd>a nonsettable system-wide clock that represents monotonic time.</dd> 
<dt><b>CLOCK_BOOTTIME</b></dt> 
<dd>A nonsettable system-wide clock that is identical to <b>CLOCK_MONOTONIC ,</b> except that is also icnludes any time that the system is suspended.</dd>
</dl>
<p>See <b><a href="/docs/linux/man/3-clock_gettime/">clock_gettime</a></b>(3) for more details.</p>
<p>The <i>__resv</i> fields must be filled with zeroes.</p>
<p>Available since 6.12.</p>
 <h2>RETURN VALUE</h2>
<p>On success <b>io_uring_register_clock</b>(3) returns 0. On failure it returns <b>-errno</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-clock_gettime/">clock_gettime</a></b>(3), <b><a href="/docs/linux/man/2-io_uring_register/">io_uring_register</a></b>(2), <b>io_uring_wait_cqe</b>(3), <b>io_uring_wait_cqe_timeout</b>(3),</p>
