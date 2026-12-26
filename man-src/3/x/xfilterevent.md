---
title: "xfilterevent(3)"
name: "xfilterevent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xfilterevent/"
description: "XFilterEvent – filter X events for an input method"
---

<p>XFilterEvent – filter X events for an input method</p> <h2>SYNTAX</h2>
<p>Bool XFilterEvent(XEvent *<i>event</i>, Window <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>event</i></dt> 
<dd>Specifies the event to filter.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window for which the filter is to be applied.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If the window argument is <b>None</b>, <b>XFilterEvent</b> applies the filter to the window specified in the <b>XEvent</b> structure. The window argument is provided so that layers above Xlib that do event redirection can indicate to which window an event has been redirected.</p>
<p>If <b>XFilterEvent</b> returns <b>True</b>, then some input method has filtered the event, and the client should discard the event. If <b>XFilterEvent</b> returns <b>False</b>, then the client should continue processing the event.</p>
<p>If a grab has occurred in the client and <b>XFilterEvent</b> returns <b>True</b>, the client should ungrab the keyboard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xnextevent/">XNextEvent</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
