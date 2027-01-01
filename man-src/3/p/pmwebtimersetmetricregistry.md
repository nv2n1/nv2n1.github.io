---
title: "pmWebTimerSetMetricRegistry(3)"
name: "pmwebtimersetmetricregistry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmwebtimersetmetricregistry/"
description: "pmWebTimerRegister, pmWebTimerRelease, pmWebTimerSetMetricRegistry – thread-safe timer list management"
---

<p><b>pmWebTimerRegister</b>, <b>pmWebTimerRelease</b>, <b>pmWebTimerSetMetricRegistry</b> - thread-safe timer list management</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmwebapi.h&gt;</b></p>
<p>typedef void (*pmWebTimerCallBack)(void *<i>data</i>); <br/> int pmWebTimerRegister(pmWebTimerCallBack <i>callback</i>, void *<i>data</i>);</p>
<p>int pmWebTimerRelease(int <i>seq</i>); <br/> int pmWebTimerSetMetricRegistry(struct mmv_registry *<i>registry</i>);</p>
<p>cc ... -lpcp_web</p> <h2>DESCRIPTION</h2>
<p>The <b>pmWebTimerRegister</b> and related API functions provide a convenient thread-safe API for applications to manage a list of timer driven callbacks. On the first call to <b>pmWebTimerRegister</b> or <b>pmWebTimerSetMetricRegistry</b>, an internal timer is set up and initialized to fire every 1.0 seconds. Each time the timer fires, all currently registered <i>callback</i> functions will be called serially with the opaque <i>data</i> pointer that was supplied when each function was registered. The <i>pmWebTimerCallBack</i> typedef provides a suitable callback function prototype.</p>
<p>All registered <i>callback</i> functions should be non-blocking and execute quickly and synchronously. Typical <i>callback</i> functions include refreshing instrumentation, calculating and updating performance metric values, periodic garbage collection and any other local function that requires regular execution.</p>
<p>The <b>pmWebTimerSetMetricRegistry</b> function provides a convenient way for an application to pass in a pointer to an <b>libpcp_mmv</b>(3) <i>registry</i> that has been suitably initialized by the calling application. This <i>registry</i> will be used to dynamically create six server resource metrics named <i>NAME</i><b>.mem.datasz</b>, <i>NAME</i><b>.mem.maxrss</b>, <i>NAME</i><b>.cpu.total</b>, <i>NAME</i><b>.cpu.sys</b>, <i>NAME</i><b>.cpu.user</b> and <i>NAME</i><b>.pid</b>, where <i>NAME</i> is the root PCP <b><a href="/docs/linux/man/5-pmns/">PMNS</a>(5)</b> name set up by the calling application. These metrics should be reasonably self explanatory; they provide resource usage metrics from the calling application / server and use <b><a href="/docs/linux/man/2-getrusage/">getrusage</a></b>(2), <b><a href="/docs/linux/man/2-times/">times</a></b>(2) and <b><a href="/docs/linux/man/2-getpid/">getpid</a>(2).</b></p> <h2>RETURN VALUE</h2>
<p>The <b>pmWebTimerRegister</b> function returns a positive integer handle that may be subsequently used in a call to <b>pmWebTimerRelease</b> to remove a timer from the internal timer list. When a timer is removed with a call to <b>pmWebTimerRelease</b>, the internal data structures are freed. The caller however, is responsible for freeing the associated <b>data</b> (since it may or may not be dynamically allocated).</p> <h2>DIAGNOSTICS</h2>
<p>On failure a negative PMAPI error code is returned in all cases.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b>mmv_stats_registry</b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3).</p>
