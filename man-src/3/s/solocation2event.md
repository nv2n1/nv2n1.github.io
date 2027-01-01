---
title: "SoLocation2Event(3)"
name: "solocation2event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solocation2event/"
description: "SoLocation2Event – 2D location events"
---

<p>SoLocation2Event – 2D location events</p> <h2>INHERITS FROM</h2>
<p>SoEvent &gt; SoLocation2Event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/events/SoLocation2Event.h&gt;</code></pre><p>Methods from class SoLocation2Event:</p><pre><code>SoLocation2Event()
static SoType getClassTypeId()</code></pre><p>Methods from class SoEvent:</p><p>virtual SoType getTypeId() const SbBool isOfType(SoType type) const void setTime(SbTime t) SbTime getTime() const void setPosition(const SbVec2s &amp;p) const SbVec2s &amp; getPosition() const const SbVec2s &amp; getPosition(const SbViewportRegion &amp;vpRgn) const const SbVec2f &amp; getNormalizedPosition(const SbViewportRegion &amp;vpRgn) const void setShiftDown(SbBool isDown) void setCtrlDown(SbBool isDown) void setAltDown(SbBool isDown) SbBool wasShiftDown() const SbBool wasCtrlDown() const SbBool wasAltDown() const</p><h2>DESCRIPTION</h2>
<p><b>SoLocation2Event</b> represents 2D location events in the Inventor event model.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoLocation2Event</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoLocation2Event</b> class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEvent, SoButtonEvent, SoKeyboardEvent, SoMotion3Event, SoMouseButtonEvent, SoSpaceballButtonEvent, SoHandleEventAction, SoEventCallback, SoSelection, SoInteraction, SoXtDevice</b></p>
