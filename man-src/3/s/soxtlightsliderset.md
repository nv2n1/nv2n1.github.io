---
title: "SoXtLightSliderSet(3)"
name: "soxtlightsliderset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtlightsliderset/"
description: "SoXtLightSliderSet – component with Motif sliders for editing SoLight nodes"
---

<p>SoXtLightSliderSet – component with Motif sliders for editing SoLight nodes</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtSliderSetBase &gt; SoXtSliderSet &gt; SoXtLightSliderSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtLightSliderSet.h&gt;</code></pre><p>Methods from class SoXtLightSliderSet:</p><pre><code>SoXtLightSliderSet(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, SoNode *newEditNode = NULL )
~SoXtLightSliderSet()</code></pre><p>Methods from class SoXtSliderSetBase:</p><p>virtual void setNode(SoNode *newNode) SoNode * getNode() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class is used to manipulate the intensity and color of an <b>SoLight</b> node using an arrangement of Motif sliders and buttons.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtLightSliderSet</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, SoNode *newEditNode = NULL )</b> <br/> <br/> <b>	</b><b></b><b>~SoXtLightSliderSet</b><b>()</b> <br/> <br/> Constructor and destructor. At construction time the light node to edit can be supplied.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtSliderSet, SoXtSliderSetBase, SoXtComponent, SoLight, SoNode</b></p>
