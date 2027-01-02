---
title: "notifywindow(3)"
name: "notifywindow"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notifywindow/"
description: "notifywindow – Provides unobtrusive window for alerts/notifications from Tk applications"
---

<p>notifywindow – Provides unobtrusive window for alerts/notifications from Tk applications</p> <h2>SYNOPSIS</h2>
<p>package require tk</p><p>package require notifywindow ?1.0.1?</p><p>::notifywindow::notifywindow msg img</p><p>::notifywindow::demo</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a low-key, unobtrusive window for alerts and notifications from Tk applications that briefly appears in the upper-right hand corner of the screen. Modeled after the &quot;Growl&quot; framework on Mac OS X, the window fades in and out on platforms that support such effects, and appears and disappears on other platforms.</p>
<dl> 
<dt><b>::notifywindow::notifywindow</b> <i>msg</i> <i>img</i></dt> 
<dd>Posts the toplevel notification window with the <i>msg</i> string, which should not exceed 40 characters, and an optional image, which should be 16x16 pixels.</dd> 
<dt><b>::notifywindow::demo</b></dt> 
<dd>Simple demo that illustrates how the package works.</dd>
</dl> <h2>ACKNOWLEDGMENTS</h2>
<p>While <b>notifywindow</b> was inspired by the Growl notification package for Mac OS X, it shares no code with that project whatsoever.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>notifywindow</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>alert, notification, tk</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Kevin Walzer/WordTech Communications LLC &lt;kw@codebykevin.com&gt;
</pre>
