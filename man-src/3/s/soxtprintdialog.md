---
title: "SoXtPrintDialog(3)"
name: "soxtprintdialog"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtprintdialog/"
description: "SoXtPrintDialog – dialog box for controlling printing"
---

<p>SoXtPrintDialog – dialog box for controlling printing</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent &gt; SoXtPrintDialog</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtPrintDialog.h&gt;
typedef void SoXtPrintDialogCB(void *userData, SoXtPrintDialog *dialog)</code></pre><p>Methods from class SoXtPrintDialog:</p><pre><code>SoXtPrintDialog(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE)
~SoXtPrintDialog()
void setSceneGraph(SoNode *root )
SoNode * getSceneGraph()
void setSceneGraph(SoPath *path )
SoPath * getSceneGraphPath()
void setGLRenderAction(const SoGLRenderAction *act)
SoGLRenderAction * getGLRenderAction()
void setPrintSize(SbVec2f &amp;inches)
void setPrintSize(SbVec2s &amp; )
void setBeforePrintCallback(SoXtPrintDialogCB *f, void *userData = NULL)
void setAfterPrintCallback(SoXtPrintDialogCB *f, void *userData = NULL)</code></pre><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>This class provides an interactive widget for setting available options used in printing with the <b>SoPrintAction</b> and its subclasses. Options include whether to print with hidden lines or not, whether to print using the Landscape format, whether to print to a file or a printer.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoXtPrintDialog</b><b>(Widget parent = NULL, const char *name = NULL, SbBool buildInsideParent = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>~SoXtPrintDialog</b><b>()</b> <br/> <br/> Constructors and destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setSceneGraph</b><b>(SoNode *root )</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getSceneGraph</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>setSceneGraph</b><b>(SoPath *path )</b> <br/> <br/> <b>SoPath *	</b><b></b><b>getSceneGraphPath</b><b>()</b> <br/> <br/> Sets/gets the root node or path to nodes to be used for printing.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setGLRenderAction</b><b>(const SoGLRenderAction *act)</b> <br/> <br/> <b>SoGLRenderAction *	</b><b></b><b>getGLRenderAction</b><b>()</b> <br/> <br/> Sets/gets the render action to be used when printing.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPrintSize</b><b>(SbVec2f &amp;inches)</b> <br/> <br/> <b>void	</b><b></b><b>setPrintSize</b><b>(SbVec2s &amp; )</b> <br/> <br/> Sets/gets the size of the printed image. This is typically the same size as the window displaying the scene to be printed.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBeforePrintCallback</b><b>(SoXtPrintDialogCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>setAfterPrintCallback</b><b>(SoXtPrintDialogCB *f, void *userData = NULL)</b> <br/> <br/> Two callbacks are maintained, one which gets called just before a print is executed, and one which gets called after a print is executed. These two methods sets the appropriate callback function (set these to NULL to remove the callback).</p>
 <h2>SEE ALSO</h2>
<p><b>SoGLRenderAction, SoXtComponent</b></p>
