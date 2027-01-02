---
title: "SoXtSliderSetBase(3)"
name: "soxtslidersetbase"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtslidersetbase/"
description: "SoXtSliderSetBase – abstract base class for Motif-only slider components"
---

<p>SoXtSliderSetBase – abstract base class for Motif-only slider components</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtSliderSetBase</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtSliderSetBase.h&gt;</code></pre><p>Methods from class SoXtSliderSetBase:</p><p>virtual void setNode(SoNode *newNode) SoNode * getNode() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class is used as a base class for all editors which use Motif sliders to edit fields in an Inventor scene graph node. This class is not meant to be instanced by programmers who want to use an editor in a program. It should only be used as a base class when designing new editors.</p>
<p><b>SoXtSliderSetBase</b> is derived from <b>SoXtComponent</b>, but adds three concepts. First, there is a node to edit. Second, there are subcomponents. When an <b>SoXtSliderSetBase</b> is shown or hidden, so are its subcomponents. (As an example, an <b>SoXtTransformSliderSet</b> is composed of many subcomponents). Third, an <b>SoXtSliderSetBase</b> has a layout size, which is used to lay out the subcomponents.</p> <h2>METHODS</h2><p><b>virtual void	</b><b></b><b>setNode</b><b>(SoNode *newNode)</b> <br/> <br/> Sets a new node as the node to be modified by this editor component.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getNode</b><b>() const</b> <br/> <br/> Returns a pointer to the node currently being modified by this editor component.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtComponent, SoXtSliderSet</b></p>
