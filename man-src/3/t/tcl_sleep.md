---
title: "tcl_sleep(3)"
name: "tcl_sleep"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_sleep/"
description: "Tcl_Sleep – delay execution for a given number of milliseconds"
---

<p>Tcl_Sleep – delay execution for a given number of milliseconds</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
Tcl_Sleep(ms)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>ms</i> (in)</dt> 
<dd>Number of milliseconds to sleep.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This procedure delays the calling process by the number of milliseconds given by the <i>ms</i> parameter and returns after that time has elapsed. It is typically used for things like flashing a button, where the delay is short and the application need not do anything while it waits. For longer delays where the application needs to respond to other events during the delay, the procedure <b>Tcl_CreateTimerHandler</b> should be used instead of <b>Tcl_Sleep</b>.</p> <h2>KEYWORDS</h2>
<p>sleep, time, wait</p>
