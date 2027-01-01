---
title: "SoEventCallback(3)"
name: "soeventcallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soeventcallback/"
description: "SoEventCallback – node which invokes callbacks for events"
---

<p>SoEventCallback – node which invokes callbacks for events</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoEventCallback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoEventCallback.h&gt;
typedef void SoEventCallbackCB(void *userData, SoEventCallback *node)</code></pre><p>Methods from class SoEventCallback:</p><pre><code>static SoType getClassTypeId()
SoEventCallback()
void setPath(SoPath *path)
const SoPath * getPath()
void addEventCallback(SoType eventType, SoEventCallbackCB *f, void *userData = NULL)
void removeEventCallback(SoType eventType, SoEventCallbackCB *f, void *userData = NULL)
SoHandleEventAction * getAction() const
const SoEvent * getEvent() const
const SoPickedPoint * getPickedPoint() const
void setHandled()
SbBool isHandled() const
void grabEvents()
void releaseEvents()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p><b>SoEventCallback</b> will invoke application supplied callback functions during <b>SoHandleEventAction</b> traversal. Methods allow the application to specify which Inventor events should trigger callbacks, and which path must be picked, if any, for the callback invocation to occur. The application callback is able to get information about the event and the pick detail, and may grab events, release events, and set whether the event was handled.</p>
<p>If you register more than one callback function in an <b>SoEventCallback</b> node, all the callback functions will be invoked when an event occurs, even if one of the callbacks handles the event. However, if the event is handled by any of the callback functions, no other node in the scene graph will see the event.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoEventCallback</b> class.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoEventCallback</b><b>()</b> <br/> <br/> Constructor creates an event callback node with no event interest and a NULL path.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPath</b><b>(SoPath *path)</b> <br/> <br/> <b>const SoPath *	</b><b></b><b>getPath</b><b>()</b> <br/> <br/> Set and get the path which must be picked in order for the callbacks to be invoked. If the path is NULL, the callbacks will be invoked for every interesting event, as specified by <b>addEventCallback()</b>, regardless of what is picked. The <b>setPath()</b> method makes its own copy of the passed path.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addEventCallback</b><b>(SoType eventType, SoEventCallbackCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeEventCallback</b><b>(SoType eventType, SoEventCallbackCB *f, void *userData = NULL)</b> <br/> <br/> Specifies the callback functions to be invoked for different event types. When invoked, the callback function will be passed the <b>userData</b>, along with a pointer to this <b>SoEventCallback</b> node. For example, passing <b>SoMouseButtonEvent::getClassTypeId()</b> means callbacks will be invoked only when a mouse button is pressed or released. Passing <b>SoEvent::getClassTypeId()</b> for the <b>eventType</b> will cause the callback to be invoked for every event which passes through this event callback node.</p>
<p> <br/> <br/> <b>SoHandleEventAction *	</b><b></b><b>getAction</b><b>() const</b> <br/> <br/> Returns the <b>SoHandleEventAction</b> currently traversing this node, or NULL if traversal is not taking place. This should be called only from callback functions.</p>
<p> <br/> <br/> <b>const SoEvent *	</b><b></b><b>getEvent</b><b>() const</b> <br/> <br/> Returns the event currently being handled, or NULL if traversal is not taking place. This should be called only from callback functions.</p>
<p> <br/> <br/> <b>const SoPickedPoint *	</b><b></b><b>getPickedPoint</b><b>() const</b> <br/> <br/> Returns pick information during <b>SoHandleEventAction</b> traversal, or NULL if traversal is not taking place. This should be called only from callback functions.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setHandled</b><b>()</b> <br/> <br/> Tells the node the event was handled. The callback function is responsible for setting whether the event was handled or not. If there is more than one callback function registered with an <b>SoEventCallback</b> node, all of them will be invoked, regardless of whether one has handled the event or not. This should be called only from callback functions.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isHandled</b><b>() const</b> <br/> <br/> Returns whether the event has been handled. This should be called only from callback functions.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>grabEvents</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>releaseEvents</b><b>()</b> <br/> <br/> Tells the event callback node to grab events or release the grab. While grabbing, the node will consume all events; however, each callback function will only be invoked for events of interest.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>EventCallback {</b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>SoInteraction, SoSelection, SoHandleEventAction, SoDragger</b></p>
