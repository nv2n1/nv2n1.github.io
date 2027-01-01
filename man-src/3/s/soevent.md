---
title: "SoEvent(3)"
name: "soevent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soevent/"
description: "SoEvent – base class for all events"
---

<p>SoEvent – base class for all events</p> <h2>INHERITS FROM</h2>
<p>SoEvent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/events/SoEvent.h&gt;</code></pre><p>Methods from class SoEvent:</p><p>SoEvent() virtual ~SoEvent() virtual SoType getTypeId() const static SoType getClassTypeId() SbBool isOfType(SoType type) const void setTime(SbTime t) SbTime getTime() const void setPosition(const SbVec2s &amp;p) const SbVec2s &amp; getPosition() const const SbVec2s &amp; getPosition(const SbViewportRegion &amp;vpRgn) const const SbVec2f &amp; getNormalizedPosition(const SbViewportRegion &amp;vpRgn) const void setShiftDown(SbBool isDown) void setCtrlDown(SbBool isDown) void setAltDown(SbBool isDown) SbBool wasShiftDown() const SbBool wasCtrlDown() const SbBool wasAltDown() const</p><h2>DESCRIPTION</h2>
<p><b>SoEvent</b> is the base class for events in the Inventor event model. An event typically represents a user action, such as a mouse button being pressed or a keyboard key being released. <b>SoEvent</b> contains general information found in all Inventor events, including the time the event occurred, the position of the locater when the event occurred, and the state of the modifier keys when the event occurred.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoEvent</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoEvent</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>virtual SoType	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Return the type id for this event instance.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoEvent</b> class.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isOfType</b><b>(SoType type) const</b> <br/> <br/> This returns TRUE if the event is an instance of or derived from an event of the passed type.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTime</b><b>(SbTime t)</b> <br/> <br/> <b>SbTime	</b><b></b><b>getTime</b><b>() const</b> <br/> <br/> Set and get the time at which the event occurred.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPosition</b><b>(const SbVec2s &amp;p)</b> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getPosition</b><b>() const</b> <br/> <br/> Set the window pixel location of the cursor when the event occurred. The position is relative to the lower left corner of the window in which the event occurred.</p>
<p> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getPosition</b><b>(const SbViewportRegion &amp;vpRgn) const</b> <br/> <br/> Get the viewport pixel location of the cursor when the event occurred, relative to the specified viewport region.</p>
<p> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>getNormalizedPosition</b><b>(const SbViewportRegion &amp;vpRgn) const</b> <br/> <br/> Get the normalized location of the cursor when the event occurred, relative to the specified viewport region. The returned value will lie between 0.0 and 1.0.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setShiftDown</b><b>(SbBool isDown)</b> <br/> <br/> <b>void	</b><b></b><b>setCtrlDown</b><b>(SbBool isDown)</b> <br/> <br/> <b>void	</b><b></b><b>setAltDown</b><b>(SbBool isDown)</b> <br/> <br/> Set whether the modifier keys were down when the event occurred.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>wasShiftDown</b><b>() const</b> <br/> <br/> <b>SbBool	</b><b></b><b>wasCtrlDown</b><b>() const</b> <br/> <br/> <b>SbBool	</b><b></b><b>wasAltDown</b><b>() const</b> <br/> <br/> Get whether the modifier keys were down when the event occurred.</p>
 <h2>SEE ALSO</h2>
<p><b>SoButtonEvent, SoKeyboardEvent, SoLocation2Event, SoMotion3Event, SoMouseButtonEvent, SoSpaceballButtonEvent, SoHandleEventAction, SoEventCallback, SoSelection, SoInteraction, SoXtDevice, SoXtRenderArea</b></p>
