---
title: "SoXtMaterialList(3)"
name: "soxtmateriallist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtmateriallist/"
description: "SoXtMaterialList – component which lets you edit a material interactively"
---

<p>SoXtMaterialList – component which lets you edit a material interactively</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtMaterialList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtMaterialList.h&gt;
typedef void SoXtMaterialListCB(void *userData, const SoMaterial *mtl)</code></pre><p>Methods from class SoXtMaterialList:</p><pre><code>SoXtMaterialList(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, const char *dir = NULL)
~SoXtMaterialList()
addCallback(SoXtMaterialListCB *f, void *userData = NULL)
removeCallback(SoXtMaterialListCB *f, void *userData = NULL)</code></pre><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class is used to choose an <b>SoMaterial</b> from palettes of predefined materials (for example, gold, silver, or bronze from the metal palette; emerald, pearl, or ruby from the stones palette). The chosen material is passed to callback functions registered with this component.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtMaterialList</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE, const char *dir = NULL)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtMaterialList</b><b>()</b> <br/> <br/> The constructor is passed a directory name which serves as the home directory for the material palettes. You can have any number of palettes in this directory. A palette is a subdirectory that contains Inventor data files, where each file describes one material. Predefined Inventor materials are found in /usr/share/data/materials.</p>
<p> <br/> <br/> <b>	</b><b></b><b>addCallback</b><b>(SoXtMaterialListCB *f, void *userData = NULL)</b> <br/> <br/> <b>	</b><b></b><b>removeCallback</b><b>(SoXtMaterialListCB *f, void *userData = NULL)</b> <br/> <br/> Register functions that will be called whenever the user chooses a new material from the list. Each callback when invoked will be passed the <b>userData</b> pointer, along with a pointer to the newly selected material.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtComponent, SoCallbackList, SoMaterial, SoXtMaterialEditor</b></p>
