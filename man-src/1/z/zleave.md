---
title: "zleave(1)"
name: "zleave"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zleave/"
description: "zleave – notify you via Zephyr when you have to leave"
---

<p>zleave – notify you via Zephyr when you have to leave</p> <h2>SYNOPSIS</h2>
<pre><code>zleave [ [+]hhmm [ -m Reminder Message ] ]
zleave can[cel]</code></pre><h2>DESCRIPTION</h2>
<p><i>Zleave</i> waits until the specified time, then reminds you that you have to leave, using the <i>Zephyr(1)</i> Notification Service. You are reminded 5 minutes and 1 minute before the actual time, at the time, and every minute thereafter. When you log off, <i>zleave</i> exits just before it would have sent the next message.</p>
<p>The time of day is in the form hhmm where hh is a time in hours (on a 12 or 24 hour clock). All times are converted to a 12 hour clock, and assumed to be in the next 12 hours.</p>
<p>If the time is preceded by `+', the alarm will go off in hours and minutes from the current time.</p>
<p>If no argument is given, <i>zleave</i> prompts with &quot;When do you have to leave?&quot;. A reply of newline causes <i>zleave</i> to exit, otherwise the reply is assumed to be a time. This form is suitable for inclusion in a <i>.login</i> or <i>.profile.</i></p>
<p>The <i>cancel</i> option cancels the currently running <i>zleave</i>. If another <i>zleave</i> is running, it is automatically killed when a new time to leave is set. The process id is stored in the file /tmp/zleave.<i>uid</i>, where <i>uid</i> is the user's UNIX uid.</p>
<p>If the <i>-m</i> argument is specified, the next argument is appended to the standard message (a sentence describing how much time remains until the appointed hour) sent at appropriate times. If you want to append a multiple-word message, you normally must quote it with double quotes (&quot;) (This is necessary for users of <i><a href="/docs/linux/man/1-csh/">csh</a></i>(1) and <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1).)</p>
<p><i>Zleave</i> automatically subscribes you to Zephyr class &quot;MESSAGE&quot;, instance &quot;LEAVE&quot;. You do not have to add anything to your default subscriptions file (see <i>zctl</i>(1)). The reminder message is displayed by the WindowGram client (usually <i>zwgc</i>(1)).</p>
<p>If Zephyr is unavailable, <i>zleave</i> acts essentially like <i>leave</i>(1).</p>
<p>Zleave ignores SIGINT, SIGQUIT, and SIGTERM. To get rid of it you should either log off or use the <i>cancel</i> option.</p> <h2>FILES</h2>
<p>/tmp/zleave.<i>uid</i> /tmp/wg.*</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-calendar/">calendar</a>(1), zephyr(1), leave(1), zwgc(1), zctl(1), <a href="/docs/linux/man/1-csh/">csh</a>(1), <a href="/docs/linux/man/1-sh/">sh</a>(1) <br/> Project Athena Technical Plan Section E.4.1, `Zephyr Notification Service'</p> <h2>RESTRICTIONS</h2>
<p>Copyright (c) 1980, Regents of the University of California. All rights reserved. Redistribution and use in source and binary forms are permitted provided that this notice is preserved and that due credit is given to the University of California at Berkeley. The name of the University may not be used to endorse or promote products derived from this software without specific written prior permission. This software is provided ``as is'' without express or implied warranty.</p>
<p>Copyright (c) 1987,1988 by the Massachusetts Institute of Technology.</p>
