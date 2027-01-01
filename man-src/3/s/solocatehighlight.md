---
title: "SoLocateHighlight(3)"
name: "solocatehighlight"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solocatehighlight/"
description: "SoLocateHighlight – special separator that performs locate highlighting"
---

<p>SoLocateHighlight – special separator that performs locate highlighting</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoSeparator &gt; SoLocateHighlight</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLocateHighlight.h&gt;</code></pre><p>enum Modes { SoLocateHighlight::AUTO highlight when mouse is over (default) SoLocateHighlight::ON always highlight SoLocateHighlight::OFF never highlight }</p><p>enum Styles { SoLocateHighlight::EMISSIVE changes emissive color only (default) SoLocateHighlight::EMISSIVE_DIFFUSE changes emissive and diffuse colors }</p><p>Fields from class SoLocateHighlight:</p><p>SoSFColor color SoSFEnum style SoSFEnum mode</p><p>Fields from class SoSeparator:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Methods from class SoLocateHighlight:</p><pre><code>SoLocateHighlight()
static SoType getClassTypeId()</code></pre><p>Methods from class SoSeparator:</p><pre><code>static void setNumRenderCaches(int howMany)
static int getNumRenderCaches()</code></pre><p>Methods from class SoGroup:</p><pre><code>void addChild(SoNode *child)
void insertChild(SoNode *child, int newChildIndex)
SoNode * getChild(int index) const
int findChild(const SoNode *child) const
int getNumChildren() const
void removeChild(int index)
void removeChild(SoNode *child)
void removeAllChildren()
void replaceChild(int index, SoNode *newChild)
void replaceChild(SoNode *oldChild, SoNode *newChild)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This is a subclass of <b>SoSeparator</b> that redraws itself in a different color when the cursor is over the contents of the separator.</p>
<p>The redraw happens for that separator only and not the entire window (redraw along the handle event pick path) and in the front buffer, to efficiently track the mouse motion. The highlighted redraw overrides the emissive and/or diffuse color of the subgraph based on the field values in this node.</p>
<p>NOTE: when using <b>SoLightModel::BASE_COLOR</b> (to turn lighting off) only the diffuse color will be used to render objects, so <b>EMISSIVE_DIFFUSE</b> must be used for this node to have any effect.</p> <h2>FIELDS</h2><p><b>SoSFColor	</b><b></b><b>color</b> <br/> <br/> highlighting color - default [.3, .3, .3]</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>style</b> <br/> <br/> highlighting draw style - default EMISSIVE</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>mode</b> <br/> <br/> Whether to highlight or not - default AUTO</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLocateHighlight</b><b>()</b> <br/> <br/> Creates a LocateHighlight node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoHandleEventAction</b> <br/> <br/> Checks to see if the cursor moves onto or off of the contents of the separator, and redraws appropriately (if <b>mode</b> is <b>AUTO</b>), otherwise traverses as a normal separator.</p>
<p> <br/> <b>SoGLRenderAction</b> <br/> <br/> Redraws either highlighted (if cursor is over the contents of the separator when <b>mode</b> == <b>AUTO</b> or always if <b>mode</b> == <b>ON</b>), otherwise traverses as a normal separator.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LocateHighlight {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
mode	AUTO
style	EMISSIVE
color	0.3 0.3 0.3
}</pre> <h2>SEE ALSO</h2>
<p><b>SoSeparator, SoSelection, SoMaterial</b></p>
