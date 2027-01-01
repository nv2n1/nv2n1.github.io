---
title: "SoPickAction(3)"
name: "sopickaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopickaction/"
description: "SoPickAction – abstract base class for picking objects in a scene"
---

<p>SoPickAction – abstract base class for picking objects in a scene</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoPickAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoPickAction.h&gt;</code></pre><p>Methods from class SoPickAction:</p><p>void setViewportRegion(const SbViewportRegion &amp;newRegion) const SbViewportRegion &amp; getViewportRegion() const</p><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for all picking actions. Currently, the only supported subclass is the <b>SoRayPickAction</b>.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setViewportRegion</b><b>(const SbViewportRegion &amp;newRegion)</b> <br/> <br/> <b>const SbViewportRegion &amp;	</b><b></b><b>getViewportRegion</b><b>() const</b> <br/> <br/> Sets/returns current viewport region to use for action. Even though the picking operation may not involve a window per se, some nodes need this information to determine their size and placement.</p>
 <h2>SEE ALSO</h2>
<p><b>SoRayPickAction</b></p>
