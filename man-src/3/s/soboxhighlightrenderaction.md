---
title: "SoBoxHighlightRenderAction(3)"
name: "soboxhighlightrenderaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soboxhighlightrenderaction/"
description: "SoBoxHighlightRenderAction – a selection highlight style"
---

<p>SoBoxHighlightRenderAction – a selection highlight style</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoGLRenderAction &gt; SoBoxHighlightRenderAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoBoxHighlightRenderAction.h&gt;</code></pre><p>Methods from class SoBoxHighlightRenderAction:</p><pre><code>SoBoxHighlightRenderAction()
virtual void apply(SoNode *node)
void setVisible(SbBool b)
SbBool isVisible() const
void setColor(const SbColor &amp;c)
SbColor &amp; getColor()
void setLinePattern(unsigned short pattern)
unsigned short getLinePattern()
void setLineWidth(float width)
float getLineWidth()</code></pre><p>Methods from class SoGLRenderAction:</p><p>void setViewportRegion(const SbViewportRegion &amp;newRegion) const SbViewportRegion &amp; getViewportRegion() const void setUpdateArea(const SbVec2f &amp;origin, const SbVec2f &amp;size) void getUpdateArea(SbVec2f &amp;origin, SbVec2f &amp;size) const void setAbortCallback(SoGLRenderAbortCB *func, void *userData) void setTransparencyType(TransparencyType type) TransparencyType getTransparencyType() const void setSmoothing(SbBool smooth) SbBool isSmoothing() const void setNumPasses(int num) int getNumPasses() const void setPassUpdate(SbBool flag) SbBool isPassUpdate() const void setPassCallback(SoGLRenderPassCB *func, void *userData) void setCacheContext(uint32_t context) uint32_t getCacheContext() const</p><p>Methods from class SoAction:</p><pre><code>static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p><b>SoBoxHighlightRenderAction</b> is a render action which renders the specified scene graph, then renders wireframe boxes surrounding each selected object. Selected objects are specified by the first <b>SoSelection</b> node in the scene to which this action is applied. If an <b>SoGetBoundingBoxAction</b> applied to a selected object produces an empty bounding box, no highlight is rendered for that object. A highlight render action can be passed to the <b>setGLRenderAction()</b> method of <b>SoXtRenderArea</b> to have an effect on scene graphs.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoBoxHighlightRenderAction</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>apply</b><b>(SoNode *node)</b> <br/> <br/> This renders the passed scene graph, and also renders wireframe boxes around selected objects as specified by the first <b>SoSelection</b> node found in the scene graph.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setVisible</b><b>(SbBool b)</b> <br/> <br/> This provides a convenient mechansim for turning highlights off or on. When <i>FALSE</i> is passed, subsequent calls to <b>apply()</b> render the scene graph without rendering highlights. The application is responsible for forcing a redraw of the scene after changing this state. The default visibility is on.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isVisible</b><b>() const</b> <br/> <br/> Returns whether highlights will be rendered or not.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setColor</b><b>(const SbColor &amp;c)</b> <br/> <br/> <b>SbColor &amp;	</b><b></b><b>getColor</b><b>()</b> <br/> <br/> Set and get the color of the highlight. Default is red <i>(1,0,0)</i>. Application is responsible for forcing a redraw of the scene to see the effects of this change.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setLinePattern</b><b>(unsigned short pattern)</b> <br/> <br/> <b>unsigned short	</b><b></b><b>getLinePattern</b><b>()</b> <br/> <br/> Set and get the line pattern of the highlight. Default is solid, <i>0xffff</i>. The pattern of bits in the passed variable specifies the pattern of the line. See <b>SoDrawStyle</b> for a description. Application is responsible for forcing a redraw of the scene to see the effects of this change.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setLineWidth</b><b>(float width)</b> <br/> <br/> <b>float	</b><b></b><b>getLineWidth</b><b>()</b> <br/> <br/> Set and get the line width of the highlight. Default is <i>3</i>. Application is responsible for forcing a redraw of the scene to see the effects of this change.</p>
 <h2>EXAMPLE</h2>
<p>Here is an example of how a box highlight can be specified for a particular selection node and render area.</p>
<pre><b></b>
<b>    SoXtRenderArea *myRenderArea;</b>
<b>    SoSelection *mySelection;</b>
<b>    // Set the highlight render action</b>
<b>    myRenderArea-&gt;setGLRenderAction(</b>
<b>        new SoBoxHighlightRenderAction());</b>
<b>    // Automatic redraw on selection changes</b>
<b>    myRenderArea-&gt;redrawOnSelectionChange(mySelection);</b>
<b></b></pre> <h2>SEE ALSO</h2>
<p><b>SoLineHighlightRenderAction, SoGLRenderAction, SoSelection, SoXtRenderArea, SoDrawStyle, SoInteraction</b></p>
