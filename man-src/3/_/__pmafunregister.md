---
title: "__pmAFunregister(3)"
name: "__pmafunregister"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmafunregister/"
description: "__pmAFsetup, __pmAFregister, __pmAFunregister, __pmAFblock, __pmAFunblock, __pmAFisempty – event queue services for periodic asynchronous callbacks"
---

<p><b>__pmAFsetup</b>, <b>__pmAFregister</b>, <b>__pmAFunregister</b>, <b>__pmAFblock</b>, <b>__pmAFunblock</b>, <b>__pmAFisempty</b> - event queue services for periodic asynchronous callbacks</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmAFsetup(const struct timeval *<i>start</i>, <br/> const struct timeval *<i>delta</i>, void *<i>data</i>, void (*<i>func</i>)(int, void *)); <br/> <br/> int __pmAFregister(const struct timeval *<i>delta</i>, <br/> void *<i>data</i>, void (*<i>func</i>)(int, void *)); <br/> <br/> int __pmAFunregister(int <i>afid</i>); <br/> void __pmAFblock(void); <br/> void __pmAFunblock(void); <br/> int __pmAFisempty(void);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>The routines implement an event queue and callback framework that supports periodic evaluation of a series of events with varying frequencies for Performance Co-Pilot (PCP) applications.</p>
<p>The <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) application, the <b><a href="/docs/linux/man/1-pmdatrace/">pmdatrace</a></b>(1) PMDA and the <b>pmdahotproc</b>(1) PMDA are the principal users of these services.</p>
<p>An event is created by calling <b>__pmAFsetup</b> or <b>__pmAFregister</b> and on success the return value is an event number greater than zero. The event has associated event data identified by the opaque pointer <i>data</i>. The event will occur with frequency <i>delta</i> and each time the event occurs the function <i>func</i> will be called with the event number and the event data as arguments.</p>
<p>If <b>__pmAFsetup</b> is used then the first event is scheduled for the current time plus <i>start</i>, else if <b>__pmAFregister</b> is used then the first event is scheduled for the current time plus <i>delta</i>.</p>
<p><i>func</i> is called in a SIGALRM signal handler context and so the routines that may be safely called from <i>func</i> are restricted to the so-called <i>async-signal-safe</i> set. In particular there must be no Standard I/O calls nor calls to any of the <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) routines to modify the state of the heap. Refer to the <i>Pointer to a Function</i> Section of the POSIX.1-2013 document at <i>https://pubs.opengroup.org/</i> <br/> <i>onlinepubs/9699919799/functions/V2_chap02.html</i> for a more complete description.</p>
<p>The safest and simplest class of <i>func</i> routines are those that do minimal processing, set some global state and return. The real work associated with the event is done subsequently from the application's main loop when the global state change is detected.</p>
<p>Once the event occurs and the callback has been executed, the event will be rescheduled for <i>delta</i> into the future, except if all the fields of <i>delta</i> are zero, in which case the event will not be rescheduled (a ``one trip'' event).</p>
<p>Internally, events are processed serially so there is no possibility of nested callbacks or re-entrant callbacks from the event management routines.</p>
<p>Given an event number <i>afid</i>, <b>__pmAFunregister</b> will permanently remove the corresponding entry from the event queue.</p>
<p>To control the event queue processing, <b>__pmAFblock</b> and <b>__pmAFunblock</b> may be used to explicitly block and unblock the dispatch of events. This is most useful when the caller wishes to set up a number of events via <b>__pmAFsetup</b> or <b>__pmAFregister</b> and complete the registration phase before the first event callback occurs.</p>
<p>A call to <b>__pmAFisempty</b> returns 1 or 0 depending on whether the event queue is empty or not.</p> <h2>CAVEATS</h2>
<p>These routines rely on <b><a href="/docs/linux/man/2-setitimer/">setitimer</a></b>(2) and manipulate the handling of <b>SIGALRM</b> signals, and hence are probably ill-suited for applications that require direct and concurrent access to these services and resources.</p>
<p>If the callback functions are slow, or delayed, it is possible that the event scheduling could fall behind and never catchup. When this begins to happen, events are silently skipped and rescheduled at the earliest possible time in the future according to the fixed schedule defined by the time of the call to <b>__pmAFsetup</b> and the value of the <i>start</i> and <i>delta</i> arguments (or defined by the time of the call to <b>__pmAFregister</b> and the value of the <i>delta</i> argument).</p>
<p>In addition, the semantics of the interval timer(s) and the global state needed to support these services demand that applications calling these routines must do so from a single thread. This restriction is enforced at the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), where routines may return the error code <b>PM_ERR_THREAD</b> if the library detects calls from more than one thread.</p> <h2>DIAGNOSTICS</h2>
<p><b>__pmAFsetup</b>, <b>__pmAFregister</b> and <b>__pmAFunregister</b> return values less than zero in the case of an error. These values are PCP error codes, and may be used to produce error messages via <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</p>
<p>The routines support the standard PCP debug tracing, and the <b>af</b> option (or <b>-D af</b> on the command line) will produce diagnostics on standard error that trace the enqueuing and execution of events.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)</p>
