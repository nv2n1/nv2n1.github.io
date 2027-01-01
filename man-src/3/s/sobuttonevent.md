---
title: "SoButtonEvent(3)"
name: "sobuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobuttonevent/"
description: "SoButtonEvent – base class for all button events"
---

<p>SoButtonEvent – base class for all button events</p> <h2>INHERITS FROM</h2>
<p>SoEvent &gt; SoButtonEvent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/events/SoButtonEvent.h&gt;</code></pre><p>enum State { SoButtonEvent::UP Button up event SoButtonEvent::DOWN Button down event SoButtonEvent::UNKNOWN Button in unknown state }</p><p>Methods from class SoButtonEvent:</p><p>SoButtonEvent() static SoType getClassTypeId() void setState(SoButtonEvent::State s) SoButtonEvent::State getState() const</p><p>Methods from class SoEvent:</p><p>virtual SoType getTypeId() const SbBool isOfType(SoType type) const void setTime(SbTime t) SbTime getTime() const void setPosition(const SbVec2s &amp;p) const SbVec2s &amp; getPosition() const const SbVec2s &amp; getPosition(const SbViewportRegion &amp;vpRgn) const const SbVec2f &amp; getNormalizedPosition(const SbViewportRegion &amp;vpRgn) const void setShiftDown(SbBool isDown) void setCtrlDown(SbBool isDown) void setAltDown(SbBool isDown) SbBool wasShiftDown() const SbBool wasCtrlDown() const SbBool wasAltDown() const</p><h2>DESCRIPTION</h2>
<p><b>SoButtonEvent</b> represents generic button press and release events in the Inventor event model. It is the base class for device-specific button events, namely <b>SoKeyboardEvent</b>, <b>SoMouseButtonEvent</b>, and <b>SoSpaceballButtonEvent</b>. This class stores the down/up state of the button when the event occurred.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoButtonEvent</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoButtonEvent</b> class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setState</b><b>(SoButtonEvent::State s)</b> <br/> <br/> <b>SoButtonEvent::State	</b><b></b><b>getState</b><b>() const</b> <br/> <br/> Set and get the state of the button.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEvent, SoKeyboardEvent, SoLocation2Event, SoMotion3Event, SoMouseButtonEvent, SoSpaceballButtonEvent, SoHandleEventAction, SoEventCallback, SoSelection, SoInteraction, SoXtDevice</b></p>
