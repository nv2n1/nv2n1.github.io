---
title: "SoMouseButtonEvent(3)"
name: "somousebuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somousebuttonevent/"
description: "SoMouseButtonEvent – mouse button press and release events"
---

<p>SoMouseButtonEvent – mouse button press and release events</p> <h2>INHERITS FROM</h2>
<p>SoEvent &gt; SoButtonEvent &gt; SoMouseButtonEvent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/events/SoMouseButtonEvent.h&gt;
#define SO_MOUSE_PRESS_EVENT(EVENT,BUTTON)
(SoMouseButtonEvent::isButtonPressEvent(EVENT,SoMouseButtonEvent::BUTTON))
#define SO_MOUSE_RELEASE_EVENT(EVENT,BUTTON)
(SoMouseButtonEvent::isButtonReleaseEvent(EVENT,SoMouseButtonEvent::BUTTON))</code></pre><p>enum Button { SoMouseButtonEvent::ANY Any button SoMouseButtonEvent::BUTTON1 First mouse button SoMouseButtonEvent::BUTTON2 Second mouse button SoMouseButtonEvent::BUTTON3 Third mouse button }</p><p>Methods from class SoMouseButtonEvent:</p><pre><code>SoMouseButtonEvent()
static SoType getClassTypeId()
void setButton(SoMouseButtonEvent::Button b)
SoMouseButtonEvent::Button getButton() const
static SbBool isButtonPressEvent(const SoEvent *e, SoMouseButtonEvent::Button whichButton)
static SbBool isButtonReleaseEvent(const SoEvent *e, SoMouseButtonEvent::Button whichButton)</code></pre><p>Methods from class SoButtonEvent:</p><p>void setState(SoButtonEvent::State s) SoButtonEvent::State getState() const</p><p>Methods from class SoEvent:</p><p>virtual SoType getTypeId() const SbBool isOfType(SoType type) const void setTime(SbTime t) SbTime getTime() const void setPosition(const SbVec2s &amp;p) const SbVec2s &amp; getPosition() const const SbVec2s &amp; getPosition(const SbViewportRegion &amp;vpRgn) const const SbVec2f &amp; getNormalizedPosition(const SbViewportRegion &amp;vpRgn) const void setShiftDown(SbBool isDown) void setCtrlDown(SbBool isDown) void setAltDown(SbBool isDown) SbBool wasShiftDown() const SbBool wasCtrlDown() const SbBool wasAltDown() const</p><h2>DESCRIPTION</h2>
<p><b>SoMouseButtonEvent</b> represents mouse button press and release events in the Inventor event model.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoMouseButtonEvent</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoMouseButtonEvent</b> class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setButton</b><b>(SoMouseButtonEvent::Button b)</b> <br/> <br/> <b>SoMouseButtonEvent::Button	</b><b></b><b>getButton</b><b>() const</b> <br/> <br/> Set and get which mouse button generated the event.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>isButtonPressEvent</b><b>(const SoEvent *e, SoMouseButtonEvent::Button whichButton)</b> <br/> <br/> <b>static SbBool	</b><b></b><b>isButtonReleaseEvent</b><b>(const SoEvent *e, SoMouseButtonEvent::Button whichButton)</b> <br/> <br/> Returns whether the passed event is a mouse button press or release event of the passed button. When <b>SoMouseButtonEvent::ANY</b> is passed, this returns TRUE if the event represents a button press or release of any mouse button.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEvent, SoButtonEvent, SoKeyboardEvent, SoLocation2Event, SoMotion3Event, SoSpaceballButtonEvent, SoHandleEventAction, SoEventCallback, SoSelection, SoInteraction, SoXtDevice</b></p>
