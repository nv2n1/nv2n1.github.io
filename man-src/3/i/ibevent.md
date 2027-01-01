---
title: "ibevent(3)"
name: "ibevent"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ibevent/"
description: "ibevent – get events from event queue (board)"
---

<p>ibevent – get events from event queue (board)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gpib/ib.h&gt;
int ibevent(int ud, short *event);</code></pre><h2>DESCRIPTION</h2>
<p>ibevent() is used to obtain the oldest event stored in the event queue of the board specified by the board descriptor <i>ud</i>. The EVENT bit of ibsta indicates that the event queue contains 1 or more events. An event may be a clear command, a trigger command, or reception of an interface clear. The type of event is stored in the location specified by <i>event</i> and may be set to any of the following values:</p>
<p><b>Table 8. events</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>constant</b></td> <td><b>value</b></td> <td><b>description</b></td> </tr> <tr> <td>EventNone</td> <td>0</td> <td>The board's event queue is empty</td> </tr> <tr> <td>EventDevTrg</td> <td>1</td> <td>The board has received a trigger command from the controller-in-charge.</td> </tr> <tr> <td>EventDevClr</td> <td>2</td> <td>The board has received a clear command from the controller-in-charge.</td> </tr> <tr> <td>EventIFC</td> <td>3</td> <td>The board has received an interface clear from the system controller. Note, some models of GPIB interface board lack the ability to report interface 	clear events.</td> </tr>
</table>

<p>The event queue is disabled by default. It may be enabled by a call to <br/> ibconfig(). Each interface board has a single event queue which is shared across all processes and threads. So, only one process can retrieve any given event from the queue. Also, the queue is of finite size so events may be lost (ibevent() will return an error) if it is neglected too long.</p> <h2>RETURN VALUE</h2>
<p>The value of ibsta is returned.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2006, 2008 Frank Mori Hess</p>
