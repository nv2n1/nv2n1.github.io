---
title: "SoXtTransformSliderSet(3)"
name: "soxttransformsliderset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxttransformsliderset/"
description: "SoXtTransformSliderSet – component with Motif sliders for editing SoTransform nodes"
---

<p>SoXtTransformSliderSet – component with Motif sliders for editing SoTransform nodes</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtSliderSetBase &gt; SoXtSliderSet &gt; SoXtTransformSliderSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtTransformSliderSet.h&gt;</code></pre><p>Methods from class SoXtTransformSliderSet:</p><pre><code>SoXtTransformSliderSet(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, SoNode *newEditNode = NULL )
~SoXtTransformSliderSet()</code></pre><p>Methods from class SoXtSliderSetBase:</p><p>virtual void setNode(SoNode *newNode) SoNode * getNode() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class defines an editor that uses Motif Sliders to edit fields in an <b>SoTransform</b> node. There are sliders for editing the translation, scale, rotation, and transform center.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtTransformSliderSet</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, SoNode *newEditNode = NULL )</b> <br/> <br/> <b>	</b><b></b><b>~SoXtTransformSliderSet</b><b>()</b> <br/> <br/> Constructor and destructor. At construction time the transform node to edit can be supplied.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtSliderSet, SoXtSliderSetBase, SoXtComponent, SoTransform, SoNode</b></p>
