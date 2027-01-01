---
title: "SoMotion3Event(3)"
name: "somotion3event"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somotion3event/"
description: "SoMotion3Event – 3D motion events"
---

<p>SoMotion3Event – 3D motion events</p> <h2>INHERITS FROM</h2>
<p>SoEvent &gt; SoMotion3Event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/events/SoMotion3Event.h&gt;</code></pre><p>Methods from class SoMotion3Event:</p><p>SoMotion3Event() static SoType getClassTypeId() void setTranslation(const SbVec3f &amp;t) const SbVec3f &amp; getTranslation() const void setRotation(const SbRotation &amp;r) const SbRotation &amp; getRotation() const</p><p>Methods from class SoEvent:</p><p>virtual SoType getTypeId() const SbBool isOfType(SoType type) const void setTime(SbTime t) SbTime getTime() const void setPosition(const SbVec2s &amp;p) const SbVec2s &amp; getPosition() const const SbVec2s &amp; getPosition(const SbViewportRegion &amp;vpRgn) const const SbVec2f &amp; getNormalizedPosition(const SbViewportRegion &amp;vpRgn) const void setShiftDown(SbBool isDown) void setCtrlDown(SbBool isDown) void setAltDown(SbBool isDown) SbBool wasShiftDown() const SbBool wasCtrlDown() const SbBool wasAltDown() const</p><h2>DESCRIPTION</h2>
<p><b>SoMotion3Event</b> represents 3D relative motion events in the Inventor event model.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoMotion3Event</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoMotion3Event</b> class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTranslation</b><b>(const SbVec3f &amp;t)</b> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getTranslation</b><b>() const</b> <br/> <br/> Set and get the relative change in translation since the last translation event.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setRotation</b><b>(const SbRotation &amp;r)</b> <br/> <br/> <b>const SbRotation &amp;	</b><b></b><b>getRotation</b><b>() const</b> <br/> <br/> Set and get the relative change in rotation since the last rotation event.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEvent, SoButtonEvent, SoKeyboardEvent, SoLocation2Event, SoMouseButtonEvent, SoSpaceballButtonEvent, SoHandleEventAction, SoEventCallback, SoSelection, SoInteraction, SoXtDevice</b></p>
