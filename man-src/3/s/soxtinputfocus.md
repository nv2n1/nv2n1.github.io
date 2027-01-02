---
title: "SoXtInputFocus(3)"
name: "soxtinputfocus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtinputfocus/"
description: "SoXtInputFocus – reports input focus change events"
---

<p>SoXtInputFocus – reports input focus change events</p> <h2>INHERITS FROM</h2>
<p>SoXtDevice &gt; SoXtInputFocus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/devices/SoXtInputFocus.h&gt;
#define SO_XT_ALL_FOCUS_EVENTS (EnterWindowMask | LeaveWindowMask)</code></pre><p>Methods from class SoXtInputFocus:</p><pre><code>SoXtInputFocus(EventMask mask = SO_XT_ALL_FOCUS_EVENTS)
~SoXtInputFocus()</code></pre><p>Methods from class SoXtDevice:</p><p>virtual void enable(Widget w, XtEventHandler f, XtPointer data, Window win = NULL) virtual void disable(Widget w, XtEventHandler f, XtPointer data) virtual const SoEvent * translateEvent(XAnyEvent *xevent) void setWindowSize(const SbVec2s &amp;size) const SbVec2s &amp; getWindowSize() const</p><h2>DESCRIPTION</h2>
<p>This class reports input focus change events (i.e. when the cursor crosses into or out of the window). There are no input focus events in Inventor, so this always returns NULL when asked to translate events. When this class is registered on a render area, the render area will receive X input focus change events. (This class is extensively employed by the viewer classes.)</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtInputFocus</b><b>(EventMask mask = SO_XT_ALL_FOCUS_EVENTS)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtInputFocus</b><b>()</b> <br/> <br/> Constructor and destructor. To the constructor, pass which input focus events you are interested in as a bitwise OR of the following values:</p>
<p>EnterWindowMask — Input focus entered the window</p>
<p>LeaveWindowMask — Input focus left the window</p>
<p>Or simply pass the defined value SO_XT_ALL_FOCUS_EVENTS for all input focus events.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtDevice</b></p>
