---
title: "SoHandleEventAction(3)"
name: "sohandleeventaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sohandleeventaction/"
description: "SoHandleEventAction – allows nodes in a graph to receive input events"
---

<p>SoHandleEventAction – allows nodes in a graph to receive input events</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoHandleEventAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoHandleEventAction.h&gt;</code></pre><p>Methods from class SoHandleEventAction:</p><pre><code>SoHandleEventAction(const SbViewportRegion &amp;viewportRegion)
void setViewportRegion(const SbViewportRegion &amp;newRegion)
const SbViewportRegion &amp; getViewportRegion() const
void setEvent(const SoEvent *ev)
const SoEvent * getEvent() const
void setHandled()
SbBool isHandled() const
void setGrabber(SoNode *node)
void releaseGrabber()
SoNode * getGrabber() const
void setPickRoot(SoNode *node)
SoNode * getPickRoot() const
void setPickRadius(float radiusInPixels)
const SoPickedPoint * getPickedPoint()
const SoPickedPointList &amp; getPickedPointList()</code></pre><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to allow nodes in a scene graph to handle input events. It is usually invoked from a component derived from <b>SoXtRenderArea</b> when the component receives a window system event.</p>
<p>Manipulator, dragger and selection nodes respond to and process events. Most other group nodes just pass the event to their children, while most other nodes simply ignore the action entirely. Once a node has indicated to the action that it has handled the event, traversal stops.</p>
<p>A node that handles an event can also grab future events. Once it has done so, all events will be sent directly to that node, with no traversal taking place, until the node releases the grab.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoHandleEventAction</b><b>(const SbViewportRegion &amp;viewportRegion)</b> <br/> <br/> Constructor takes viewport region to use; this is needed to perform a pick operation when requested.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewportRegion</b><b>(const SbViewportRegion &amp;newRegion)</b> <br/> <br/> <b>const SbViewportRegion &amp;	</b><b></b><b>getViewportRegion</b><b>() const</b> <br/> <br/> Sets/returns current viewport region to use for action.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setEvent</b><b>(const SoEvent *ev)</b> <br/> <br/> <b>const SoEvent *	</b><b></b><b>getEvent</b><b>() const</b> <br/> <br/> Sets/returns the event being handled.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setHandled</b><b>()</b> <br/> <br/> <b>SbBool	</b><b></b><b>isHandled</b><b>() const</b> <br/> <br/> Sets/returns whether any node has yet handled the event.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setGrabber</b><b>(SoNode *node)</b> <br/> <br/> Initiates grabbing of future events. All events will be sent to the given node until the grab is released.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>releaseGrabber</b><b>()</b> <br/> <br/> Releases the grab.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getGrabber</b><b>() const</b> <br/> <br/> Returns the node that is currently grabbing events, or NULL if there is none.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPickRoot</b><b>(SoNode *node)</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getPickRoot</b><b>() const</b> <br/> <br/> Sets/returns the root node used for initiating a pick action for those nodes that want to know what is under the cursor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPickRadius</b><b>(float radiusInPixels)</b> <br/> <br/> Set the radius (in pixels) around the viewport-space point through which the ray passes when doing ray picking. Ray picking is performed when <b>getPickedPoint()</b> is called. The pick radius set here is used when testing the ray against lines and points.</p>
<p> <br/> <br/> <b>const SoPickedPoint *	</b><b></b><b>getPickedPoint</b><b>()</b> <br/> <br/> Returns the frontmost object hit (as an <b>SoPickedPoint</b>) by performing a pick based on the mouse location specified in the event for which the action is being applied. The first time this is called for a particular event, a <b>SoRayPickAction</b> is applied to find this object; subsequent calls for the same event return the same information. The storage for the picked point remains valid as long as the action is not re-applied or deleted.</p>
<p> <br/> <br/> <b>const SoPickedPointList &amp;	</b><b></b><b>getPickedPointList</b><b>()</b> <br/> <br/> Returns a list of objects intersected by a picking operation, sorted from nearest to farthest.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEvent, SoPickedPoint, SoRayPickAction</b></p>
