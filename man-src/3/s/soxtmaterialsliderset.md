---
title: "SoXtMaterialSliderSet(3)"
name: "soxtmaterialsliderset"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtmaterialsliderset/"
description: "SoXtMaterialSliderSet – component with Motif sliders for editing SoMaterial nodes"
---

<p>SoXtMaterialSliderSet – component with Motif sliders for editing SoMaterial nodes</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtSliderSetBase &gt; SoXtSliderSet &gt; SoXtMaterialSliderSet</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtMaterialSliderSet.h&gt;</code></pre><p>Methods from class SoXtMaterialSliderSet:</p><pre><code>SoXtMaterialSliderSet(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, SoNode *newEditNode = NULL )
~SoXtMaterialSliderSet()</code></pre><p>Methods from class SoXtSliderSetBase:</p><p>virtual void setNode(SoNode *newNode) SoNode * getNode() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class defines an editor that uses Motif Sliders to edit the fields in an <b>SoMaterial</b> node. There are sliders for editing the RGB values of <b>ambientColor</b>, <b>diffuseColor</b>, <b>specularColor</b> and <b>emissiveColor</b>, as well as for editing the <b>transparency</b> and <b>shininess</b> values.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtMaterialSliderSet</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, SoNode *newEditNode = NULL )</b> <br/> <br/> <b>	</b><b></b><b>~SoXtMaterialSliderSet</b><b>()</b> <br/> <br/> Constructor and destructor. At construction time the material node to edit can be supplied.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtMaterialEditor, SoXtSliderSet, SoXtSliderSetBase, SoXtComponent, SoMaterial, SoNode</b></p>
