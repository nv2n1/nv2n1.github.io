---
title: "SoXtMaterialEditor(3)"
name: "soxtmaterialeditor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtmaterialeditor/"
description: "SoXtMaterialEditor – Component which lets you edit a material interactively"
---

<p>SoXtMaterialEditor – Component which lets you edit a material interactively</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtMaterialEditor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtMaterialEditor.h&gt;
typedef void SoXtMaterialEditorCB(void *userData, const SoMaterial *mtl)</code></pre><p>enum UpdateFrequency { SoXtMaterialEditor::CONTINUOUS send updates with every mouse motion SoXtMaterialEditor::AFTER_ACCEPT only send updates after user hits accept button }</p><p>Methods from class SoXtMaterialEditor:</p><p>SoXtMaterialEditor(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE) ~SoXtMaterialEditor() void attach(SoMaterial *material, int index = 0) void detach() SbBool isAttached() void addMaterialChangedCallback(SoXtMaterialEditorCB *f, void *userData = NULL) void removeMaterialChangedCallback(SoXtMaterialEditorCB *f, void *userData = NULL) void setUpdateFrequency(SoXtMaterialEditor::UpdateFrequency freq) SoXtMaterialEditor::UpdateFrequency getUpdateFrequency() void setMaterial(const SoMaterial &amp;mtl) const SoMaterial &amp; getMaterial() const</p><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class is used to edit the material properties of an <b>SoMaterial</b> node. The editor can also directly be used using callbacks instead of attaching it to a node. The component consists of a render area displaying a test sphere, some sliders, a set of radio buttons, and a menu. The sphere displays the current material being edited. There is one slider for each material coefficient. Those fields are ambient, diffuse, specular, emissive (all of which are colors); and transparency and shininess (which are scalar values). A color editor can be opened to edit the color slider base color. A material list displays palettes of predefined materials from which to choose.</p>
<p>The editor can currently be attached to only one material at a time. Attaching two different materials will automatically detach the first one before attaching the second.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtMaterialEditor</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtMaterialEditor</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>attach</b><b>(SoMaterial *material, int index = 0)</b> <br/> <br/> <b>void	</b><b></b><b>detach</b><b>()</b> <br/> <br/> Attach/detach the editor to a material node and edit the material of the given index.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isAttached</b><b>()</b> <br/> <br/> Returns TRUE if the editor is attached.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addMaterialChangedCallback</b><b>(SoXtMaterialEditorCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeMaterialChangedCallback</b><b>(SoXtMaterialEditorCB *f, void *userData = NULL)</b> <br/> <br/> Additional way of using the material editor, by registering a callback which will be called whenever the material changes (check the <b>UpdateFrequency</b> to find when the callbacks will be called).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setUpdateFrequency</b><b>(SoXtMaterialEditor::UpdateFrequency freq)</b> <br/> <br/> <b>SoXtMaterialEditor::UpdateFrequency</b> 	<b>getUpdateFrequency</b><b>()</b> <br/> <br/> Sets/gets the update frequency. See the <b>UpdateFrequency</b> enum declaration.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setMaterial</b><b>(const SoMaterial &amp;mtl)</b> <br/> <br/> <b>const SoMaterial &amp;	</b><b></b><b>getMaterial</b><b>() const</b> <br/> <br/> Set a new material value, and get the current material value.</p>
 <h2>RESOURCES</h2>
<pre>*SoXtMaterialEditor.tile1Color: #4c4c4c (color name or hex value)
*SoXtMaterialEditor.tile2Color: #999999 (color name or hex value)
*SoXtMaterialEditor.light1Color: white (color name or hex value)
*SoXtMaterialEditor.light2Color: white (color name or hex value)
*SoXtMaterialEditor.updateFrequency: continuous (continuous | manual)</pre> <h2>SEE ALSO</h2>
<p><b>SoXtComponent, SoXtMaterialList, SoXtDirLightEditor, SoMaterial</b></p>
