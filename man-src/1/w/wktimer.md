---
title: "wktimer(1)"
name: "wktimer"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wktimer/"
description: "wktimer – work timer"
---

<p>wktimer – work timer</p> <h2>Syntax</h2>
<p><b>wktimer</b> [<b>-FHiqs</b>] [<b>-A</b> <i>name</i>] [<b>-D</b> <i>name</i>] [<b>-L</b> [<i>name</i>]] [<b>-S</b> <i>name</i>] [<b>-W</b> <i>name</i>] [<b>-t</b> <i>file</i>]</p> <h2>Description</h2>
<p>wktimer provides a small timestamping utility with second-granularity. Useful to record your time as a Consultant.</p> <h2>Options</h2>
<dl> 
<dt><b>-A</b> <i>name</i></dt> 
<dd>Create timer or restamp an existing timer's start time.</dd> 
<dt><b>-D</b> <i>name</i></dt> 
<dd>Delete given timer.</dd> 
<dt><b>-F</b></dt> 
<dd>Flush timer table (delete all timers).</dd> 
<dt><b>-H</b></dt> 
<dd>Do not show header when printing the table with -L.</dd> 
<dt><b>-L</b> [<i>name</i>]</dt> 
<dd>List specific timer (or all timers if no name given).</dd> 
<dt><b>-S</b> <i>name</i>[<b>,</b><i>name</i>...]</dt> 
<dd>Stop timer(s).</dd> 
<dt><b>-W</b> <i>name</i></dt> 
<dd>Switch to timer (deactive all timers and resume given timer).</dd> 
<dt><b>-X</b> <i>name</i>[<b>,</b><i>name</i>...]</dt> 
<dd>Stop timer or extend an existing timer's stop time.</dd> 
<dt><b>-i</b></dt> 
<dd>Show I-Start when printing the table with -L.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet.</dd> 
<dt><b>-s</b></dt> 
<dd>Show Cumulative and Elapsed time in seconds.</dd> 
<dt><b>-t</b> <i>file</i></dt> 
<dd>Use timer file (rather than ~/.timers).</dd>
</dl> <h2>Notes</h2>
<p>Restamping the start mark of a timer will add the elapsed time to the cumulative count.</p>
<p>Restamping the stop mark of a timer will extend the elapsed time (and thus, cumulative time) to &quot;now&quot;.</p> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
