---
title: "SoXtSliderSet(3)"
name: "soxtsliderset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtsliderset/"
description: "SoXtSliderSet – base class for Motif-only slider components"
---

<p>SoXtSliderSet – base class for Motif-only slider components</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtSliderSetBase &gt; SoXtSliderSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtSliderSet.h&gt;</code></pre><p>Methods from class SoXtSliderSetBase:</p><p>virtual void setNode(SoNode *newNode) SoNode * getNode() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class is used as a base class for all editors which use sets of Motif sliders to edit fields in an Inventor scene graph node. The editor consists of a number of sliders each of which may change a different value in a field. This class is not meant to be instanced by programmers who want to use an editor in a program. It should only be used as a base class when designing new editors.</p>
<p>This class has no public methods. The internal methods deal with managing the layout of the subcomponents.</p> <h2>SEE ALSO</h2>
<p><b>SoXtSliderSetBase, SoXtComponent, SoNode, SoXtLightSliderSet, SoXtMaterialSliderSet, SoXtTransformSliderSet</b></p>
