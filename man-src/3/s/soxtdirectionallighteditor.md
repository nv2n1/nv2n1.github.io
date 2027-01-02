---
title: "SoXtDirectionalLightEditor(3)"
name: "soxtdirectionallighteditor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtdirectionallighteditor/"
description: "SoXtDirectionalLightEditor – component for editing directional lights"
---

<p>SoXtDirectionalLightEditor – component for editing directional lights</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtDirectionalLightEditor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtDirectionalLightEditor.h&gt;
typedef void SoXtDirectionalLightEditorCB(void *userData, const SoDirectionalLight *light)</code></pre><p>Methods from class SoXtDirectionalLightEditor:</p><p>SoXtDirectionalLightEditor(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE) ~SoXtDirectionalLightEditor() void attach(SoPath *pathToLight) void detach() SbBool isAttached() void addLightChangedCallback(SoXtDirectionalLightEditorCB *f, void *userData = NULL) void removeLightChangedCallback(SoXtDirectionalLightEditorCB *f, void *userData = NULL) void setLight(const SoDirectionalLight &amp;newLight) const SoDirectionalLight &amp; getLight() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class is used to edit an <b>SoDirectionalLight</b> node (color, intensity, and direction are changed). In addition to directly editing directional light nodes, the editor can also be used with callbacks which will be called whenever the light is changed. The component consists of a render area and a value slider in the main window, with controls to display a color picker. In the render area there appears a sphere representing the world, and a directional light manipulator representing the direction of the light. Picking on the manipulator and moving the mouse provides direct manipulation of the light direction. The color picker is used to edit the color, and the value slider edits the intensity.</p>
<p>The editor can currently be attached to only one light at a time. Attaching to two different lights will automatically detach the first one before attaching the second.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtDirectionalLightEditor</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtDirectionalLightEditor</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>attach</b><b>(SoPath *pathToLight)</b> <br/> <br/> <b>void	</b><b></b><b>detach</b><b>()</b> <br/> <br/> Attach/detach the editor to/from a directional light. When attached, changes made in the editor directly affect the attached light.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isAttached</b><b>()</b> <br/> <br/> Returns TRUE if the editor is attached.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addLightChangedCallback</b><b>(SoXtDirectionalLightEditorCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeLightChangedCallback</b><b>(SoXtDirectionalLightEditorCB *f, void *userData = NULL)</b> <br/> <br/> Additional way of using the directional light editor, by registering a callback and setting the light.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setLight</b><b>(const SoDirectionalLight &amp;newLight)</b> <br/> <br/> <b>const SoDirectionalLight &amp;	</b><b></b><b>getLight</b><b>() const</b> <br/> <br/> Set new light values, and get the current light values.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtComponent, SoDirectionalLight</b></p>
