---
title: "SoSpaceballButtonEvent(3)"
name: "sospaceballbuttonevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sospaceballbuttonevent/"
description: "SoSpaceballButtonEvent – spaceball button press and release events"
---

<p>SoSpaceballButtonEvent – spaceball button press and release events</p> <h2>INHERITS FROM</h2>
<p>SoEvent &gt; SoButtonEvent &gt; SoSpaceballButtonEvent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/events/SoSpaceballButtonEvent.h&gt;
#define SO_SPACEBALL_PRESS_EVENT(EVENT,BUTTON)
(SoSpaceballButtonEvent::isButtonPressEvent(EVENT, SoSpaceballButtonEvent::BUTTON))
#define SO_SPACEBALL_RELEASE_EVENT(EVENT,BUTTON)
(SoSpaceballButtonEvent::isButtonReleaseEvent(EVENT, SoSpaceballButtonEvent::BUTTON))</code></pre><p>enum Button { SoSpaceballButtonEvent::ANY Any spaceball button SoSpaceballButtonEvent::BUTTON1 Spaceball button 1 SoSpaceballButtonEvent::BUTTON2 Spaceball button 2 SoSpaceballButtonEvent::BUTTON3 Spaceball button 3 SoSpaceballButtonEvent::BUTTON4 Spaceball button 4 SoSpaceballButtonEvent::BUTTON5 Spaceball button 5 SoSpaceballButtonEvent::BUTTON6 Spaceball button 6 SoSpaceballButtonEvent::BUTTON7 Spaceball button 7 SoSpaceballButtonEvent::BUTTON8 Spaceball button 8 SoSpaceballButtonEvent::PICK Spaceball pick button }</p><p>Methods from class SoSpaceballButtonEvent:</p><pre><code>SoSpaceballButtonEvent()
static SoType getClassTypeId()
void setButton(SoSpaceballButtonEvent::Button b)
SoSpaceballButtonEvent::Button getButton() const
static SbBool isButtonPressEvent(const SoEvent *e, SoSpaceballButtonEvent::Button whichButton)
static SbBool isButtonReleaseEvent(const SoEvent *e, SoSpaceballButtonEvent::Button whichButton)</code></pre><p>Methods from class SoButtonEvent:</p><p>void setState(SoButtonEvent::State s) SoButtonEvent::State getState() const</p><p>Methods from class SoEvent:</p><p>virtual SoType getTypeId() const SbBool isOfType(SoType type) const void setTime(SbTime t) SbTime getTime() const void setPosition(const SbVec2s &amp;p) const SbVec2s &amp; getPosition() const const SbVec2s &amp; getPosition(const SbViewportRegion &amp;vpRgn) const const SbVec2f &amp; getNormalizedPosition(const SbViewportRegion &amp;vpRgn) const void setShiftDown(SbBool isDown) void setCtrlDown(SbBool isDown) void setAltDown(SbBool isDown) SbBool wasShiftDown() const SbBool wasCtrlDown() const SbBool wasAltDown() const</p><h2>DESCRIPTION</h2>
<p><b>SoSpaceballButtonEvent</b> represents spaceball button press and release events in the Inventor event model.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoSpaceballButtonEvent</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoSpaceballButtonEvent</b> class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setButton</b><b>(SoSpaceballButtonEvent::Button b)</b> <br/> <br/> <b>SoSpaceballButtonEvent::Button</b> 	<b>getButton</b><b>() const</b> <br/> <br/> Set and get which spaceball button generated the event.</p>
<p> <br/> <br/> <b>static SbBool	</b><b></b><b>isButtonPressEvent</b><b>(const SoEvent *e, SoSpaceballButtonEvent::Button whichButton)</b> <br/> <br/> <b>static SbBool	</b><b></b><b>isButtonReleaseEvent</b><b>(const SoEvent *e, SoSpaceballButtonEvent::Button whichButton)</b> <br/> <br/> Returns whether the passed event is a spaceball button press or release event of the passed button. When <i>SoSpaceballButtonEvent::ANY</i> is passed, this returns <i>TRUE</i> if the event represents a button press or release of any spaceball button.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEvent, SoButtonEvent, SoKeyboardEvent, SoLocation2Event, SoMotion3Event, SoMouseButtonEvent, SoHandleEventAction, SoEventCallback, SoSelection, SoInteraction, SoXtDevice</b></p>
