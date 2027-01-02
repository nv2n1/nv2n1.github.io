---
title: "tickit_stop(3)"
name: "tickit_stop"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_stop/"
description: "tickit_run, tickit_stop, tickit_tick – control the event loop of the toplevel instance"
---

<p>tickit_run, tickit_stop, tickit_tick – control the event loop of the toplevel instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_run(Tickit *t);
void tickit_stop(Tickit *t);
void tickit_tick(Tickit *t, TickitRunFlags flags);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_run</b>() starts the IO event loop of the main toplevel instance, allowing it to receive and react to terminal input, and to send output content back to it. Once invoked, this function will block processing IO and not return until the <b>tickit_stop</b>() function is called, or until a <b>SIGINT</b> is received (usually by the user pressing <i>Ctrl-C</i>).</p>
<p><b>tickit_stop</b>() causes a currently-running call to <b>tickit_run</b>() to return.</p>
<p><b>tickit_tick</b>() runs one iteration of the IO loop and returns. Its behaviour is controlled by the <i>flags</i> argument, which should be a bitmask of the following flags: <br/>
</p>
<dl> 
<dt><b>TICKIT_RUN_NOHANG</b></dt> 
<dd>Perform only a single round of IO without blocking. <b>tickit_tick</b>() will check for IO, or timers that are ready, handle those, and return. but will not block further waiting if nothing is yet ready.</dd> 
<dt><b>TICKIT_RUN_NOSETUP</b></dt> 
<dd>Do not perform any terminal setup before waiting on IO events. Usually this is only necessary early in startup, if the program is using the Tickit event loop for its own purposes before starting a terminal interface.</dd>
<dd>Without this flag, terminal setup will be run once the first time <b>tickit_run</b> or <b>tickit_tick</b> is called, and will remain valid until the toplevel instance is destroyed.</dd></dl> <h2>RETURN VALUE</h2>
<p>Neither <b>tickit_run</b>(), <b>tickit_stop</b>() nor <b>tickit_tick</b>() return a value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit</b>(7)</p>
