---
title: "tk_resetuserinactivetime(3)"
name: "tk_resetuserinactivetime"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_resetuserinactivetime/"
description: "Tk_GetUserInactiveTime, Tk_ResetUserInactiveTime – discover user inactivity time"
---

<p>Tk_GetUserInactiveTime, Tk_ResetUserInactiveTime – discover user inactivity time</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
long
Tk_GetUserInactiveTime(display)
Tk_ResetUserInactiveTime(display)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Display <i>*display</i> (in)</dt> 
<dd>The display on which the user inactivity timer is to be queried or reset.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_GetUserInactiveTime</b> returns the number of milliseconds that have passed since the last user interaction (usually via keyboard or mouse) with the respective display. On systems and displays that do not support querying the user inactivity time, <b>-1</b> is returned. <b>Tk_ResetUserInactiveTime</b> resets the user inactivity timer of the given display to zero. On windowing systems that do not support multiple displays <i>display</i> can be passed as <b>NULL</b>.</p> <h2>KEYWORDS</h2>
<p>idle, inactive</p>
