---
title: "upssched(8)"
name: "upssched"
section: "8"
letter: "u"
url: "/docs/linux/man/8-upssched/"
description: "upssched – Timer helper for scheduling events from upsmon"
---

<p>upssched – Timer helper for scheduling events from upsmon</p> <h2>SYNOPSIS</h2>
<p>upssched</p><p>Note</p><p>upssched should be run from <a href="/docs/linux/man/8-upsmon/">upsmon</a>(8) via the NOTIFYCMD. You should never run it directly during normal operations.</p><h2>DESCRIPTION</h2>
<p><b>upssched</b> was created to allow users to execute programs at times relative to events being monitored by <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8). The original purpose was to allow for a shutdown to occur after some fixed period on battery, but there are other uses that are possible.</p> <h2>INTEGRATION</h2>
<p>upssched needs to be called as the NOTIFYCMD in your <b>upsmon.conf</b>(5). It determines what is happening based on the UPSNAME and NOTIFYTYPE environment variables. You should never have to deal with them directly.</p>
<p>Set the EXEC flag on the events that you want to see in upssched. For example, to make sure that upssched hears about ONLINE, ONBATT and LOWBATT events, the flags would look like this:</p>
 <pre>NOTIFYFLAG ONLINE EXEC
NOTIFYFLAG ONBATT EXEC
NOTIFYFLAG LOWBATT EXEC</pre> <p>If you also want to continue writing to the syslog, just add it in:</p>
 <pre>NOTIFYFLAG ONLINE SYSLOG+EXEC
NOTIFYFLAG ONBATT SYSLOG+EXEC
NOTIFYFLAG LOWBATT SYSLOG+EXEC</pre> <p>For a full list of notify flags, see the <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8) documentation.</p> <h2>CONFIGURATION</h2>
<p>See <b>upssched.conf</b>(5) for information on configuring this program.</p> <h2>EARLY SHUTDOWNS</h2>
<p>To shut down the system early, define a timer that starts due to an ONBATT condition. When it triggers, make your CMDSCRIPT call your shutdown routine. It should finish by calling upsmon -c fsd so that upsmon gets to shut down the slaves in a controlled manner.</p>
<p>Be sure you cancel the timer if power returns (ONLINE).</p> <h2>DEBOUNCING EVENTS</h2>
<p>If your UPS goes on and off battery frequently, you can use this program to reduce the number of pager messages that are sent out. Rather than sending pages directly from <b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8), use a short timer here. If the timer triggers with the UPS still on battery, then send the page. If the power returns before then, the timer can be cancelled and no page is necessary.</p> <h2>BACKGROUND</h2>
<p>This program was written primarily to fulfill the requests of users for the early shutdown scenario. The &quot;outboard&quot; design of the program (relative to upsmon) was intended to reduce the load on the average system. Most people don’t have the requirement of shutting down after <i>N</i> seconds on battery, since the usual OB+LB testing is sufficient.</p>
<p>This program was created separately so those people don’t have to spend CPU time and RAM on something that will never be used in their environments.</p>
<p>The design of the timer handler is also geared towards minimizing impact. It will come and go from the process list as necessary. When a new timer is started, a process will be forked to actually watch the clock and eventually start the CMDSCRIPT. When a timer triggers, it is removed from the queue. Cancelling a timer will also remove it from the queue. When no timers are present in the queue, the background process exits.</p>
<p>This means that you will only see upssched running when one of two things is happening:</p>

<p>•There’s a timer of some sort currently running</p>

<p>•upsmon just called it, and you managed to catch the brief instance</p>
<p>The final optimization handles the possibility of trying to cancel a timer when there are none running. If the timer daemon isn’t running, there are no timers to cancel, and furthermore there is no need to start a clock-watcher. So, it skips that step and exits sooner.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>NUT_DEBUG_LEVEL</b> sets default debug verbosity if no <b>-D</b> arguments were provided on command line, but does not request that the daemon runs in foreground mode.</p>

<p><br/>
<b>Note</b></p><p>Unlike some other NUT daemons, upssched with enabled debug does not stop reporting on stderr! It forks a background process with the first call as an event handler, which exits soon after all tracked timers have elapsed and were handled (if needed).</p>
 <p><b>UPSNAME</b> and <b>NOTIFYTYPE</b> are required, as detailed above. They are set by upsmon when it calls upssched as its choice of NOTIFYCMD.</p>
<p><b>NUT_CONFPATH</b> is the path name of the directory that contains upssched.conf and other configuration files. If this variable is not set, <b>upssched</b> uses a built-in default, which is often /usr/local/ups/etc.</p> <h2>FILES</h2>
<p><b>upssched.conf</b>(5)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-upsmon/">upsmon</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
