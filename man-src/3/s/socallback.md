---
title: "SoCallback(3)"
name: "socallback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socallback/"
description: "SoCallback – provides custom behavior during actions"
---

<p>SoCallback – provides custom behavior during actions</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoCallback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoCallback.h&gt;
typedef void SoCallbackCB(void *userData, SoAction *action)</code></pre><p>Methods from class SoCallback:</p><pre><code>SoCallback()
void setCallback(SoCallbackCB *func, void *userData = NULL)
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node provides a general mechanism for inserting callback functions into a scene graph. The callback function registered with the node is called each time the node is traversed while performing any scene graph action. The callback function is passed a pointer to the action being performed and a user data pointer registered with the callback function. You can use this node to make nonstandard OpenGL calls while rendering. If you do, be careful not to interfere with Inventor's use of OpenGL.</p>
<p>If you use a callback node for GL rendering, you should be careful to follow render caching rules. If your callback node can make different rendering calls each time it is traversed, it cannot be cached. In such a case, the node should invalidate any open caches, as in the following example:</p>
<p><b></b></p>
<pre>void
myCallbackFunc(void *d, SoAction *action) {
    if (action-&gt;isOfType(SoGLRenderAction::getClassTypeId())) {
	// Make my custom GL calls
	((MyClass *) d)-&gt;myRender();
	
	// Invalidate the state so that a cache is not made
	SoCacheElement::invalidate(action-&gt;getState());
    }
}</pre><h2>METHODS</h2><p><b>	</b><b></b><b>SoCallback</b><b>()</b> <br/> <br/> Creates a callback node with default settings.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setCallback</b><b>(SoCallbackCB *func, void *userData = NULL)</b> <br/> <br/> Sets pointer to callback function and user data. By default, the function pointer in the node is NULL and does nothing.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoBoundingBoxAction, SoPickAction</b> <br/> <br/> Calls the specified callback function for all actions.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Callback {</b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>SoAction, SoCallbackAction, SoEventCallback</b></p>
