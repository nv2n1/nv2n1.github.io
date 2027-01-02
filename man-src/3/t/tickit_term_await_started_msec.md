---
title: "tickit_term_await_started_msec(3)"
name: "tickit_term_await_started_msec"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_await_started_msec/"
description: "tickit_term_await_started_* – wait until the terminal is initialised"
---

<p>tickit_term_await_started_* – wait until the terminal is initialised</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_await_started_msec(TickitTerm *tt, longmsec);
void tickit_term_await_started_tv(TickitTerm *tt, const struct timeval *timeout);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p>The <b>tickit_term_await_started_*</b>() family of functions wait until the terminal driver announces it has completed setting up the terminal, and it is ready to be used. The timeout specifies the maximum time to wait; the function will return after this time even if the terminal is not ready yet. One of these functions should be called after the relevant input and output methods have been set on the terminal instance.</p>
<p>The functions differ in how the timeout is specified. <b>tickit_term_await_started_msec</b>() takes a time as an integer in milliseconds, or -1 to wait indefinitely. <b>tickit_term_await_started_tv</b>() takes a time as a <i>struct timeval</i>, or <b>NULL</b> to wait indefinitely.</p>
<p>Under most terminal drivers it is not strictly required that it be completely prepared before it is used, as preparation consists mainly of detecting optionally-supported features the terminal may have. If the application starts outputting before this is finished, it simply may not make use of some features, or not detect or report that some features are present.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_await_started_msec</b>() and <b>tickit_term_await_started_tv</b>() return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
