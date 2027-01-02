---
title: "SoXtComponent(3)"
name: "soxtcomponent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxtcomponent/"
description: "SoXtComponent – abstract base class for all Inventor Xt components"
---

<p>SoXtComponent – abstract base class for all Inventor Xt components</p> <h2>INHERITS FROM</h2>
<p>SoXtComponent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXtComponent.h&gt;
typedef void SoXtComponentCB(void *userData, SoXtComponent *comp)</code></pre><p>Methods from class SoXtComponent:</p><p>virtual void show() virtual void hide() SbBool isVisible() Widget getWidget() const SbBool isTopLevelShell() const Widget getShellWidget() const Widget getParentWidget() const void setSize(const SbVec2s &amp;size) SbVec2s getSize() Display * getDisplay() void setTitle(const char *newTitle) const char * getTitle() const void setIconTitle(const char *newIconTitle) const char * getIconTitle() const void setWindowCloseCallback(SoXtComponentCB *func, void *data = NULL) static SoXtComponent * getComponent(Widget w) const char * getWidgetName() const const char * getClassName() const</p><h2>DESCRIPTION</h2>
<p>Abstract base class from which all Inventor Xt components are derived. This class provides a basic C++ protocol for building and displaying Motif components. Components are used to encapsulate some function or task into a reusable package in the form of a Motif widget that can be used in any Inventor Xt program. See the Example section on how to build and use <b>SoXtComponents</b>.</p> <h2>METHODS</h2><p><b>virtual void	</b><b></b><b>show</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>hide</b><b>()</b> <br/> <br/> This shows and hides the component. If this is a topLevelShell component, then <b>show()</b> will Realize and Map the window, otherwise it will simply Manage the widget. <b>hide()</b> calls the appropriate unmap or unmanage routines.</p>
<p>In addition, <b>show()</b> will also pop the component window to the top and de-iconify if necessary, to make sure the component is visible by the user.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isVisible</b><b>()</b> <br/> <br/> Returns TRUE if this component is mapped onto the screen. For a component to be visible, it's widget and the shell containing this widget must be mapped (which is FALSE when the component is iconified).</p>
<p>Subclasses should call this routine before redrawing anything and in any sensor trigger methods. Calling this will check the current visibility (which is really cheap) and invoke the visibility changed callbacks if the state changes (see <b>addVisibilityChangeCallback()</b>).</p>
<p> <br/> <br/> <b>Widget	</b><b></b><b>getWidget</b><b>() const</b> <br/> <br/> This returns the base widget for this component. If the component created its own shell, this returns the topmost widget beneath the shell. Call <b>getShellWidget()</b> to obtain the shell.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isTopLevelShell</b><b>() const</b> <br/> <br/> <b>Widget	</b><b></b><b>getShellWidget</b><b>() const</b> <br/> <br/> Returns TRUE if this component is a top level shell component (has its own window). Subclasses may use this to decide if they are allowed to resize themselves. Also method to return the shell widget (NULL if the shell hasn't been created by this component).</p>
<p> <br/> <br/> <b>Widget	</b><b></b><b>getParentWidget</b><b>() const</b> <br/> <br/> Return the parent widget, be it a shell or not</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setSize</b><b>(const SbVec2s &amp;size)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>getSize</b><b>()</b> <br/> <br/> Convenience routines on the widget — setSize calls XtSetValue</p>
<p> <br/> <br/> <b>Display *	</b><b></b><b>getDisplay</b><b>()</b> <br/> <br/> Returns the X display associated with this components widget.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTitle</b><b>(const char *newTitle)</b> <br/> <br/> <b>const char *	</b><b></b><b>getTitle</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>setIconTitle</b><b>(const char *newIconTitle)</b> <br/> <br/> <b>const char *	</b><b></b><b>getIconTitle</b><b>() const</b> <br/> <br/> The window and icon title can be set for topLevelShell components or components which are directly under a shell widget (i.e. components which have their own window).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setWindowCloseCallback</b><b>(SoXtComponentCB *func, void *data = NULL)</b> <br/> <br/> Sets which callback to call when the user closes this component (double click in the upper left corner) — by default <b>hide()</b> is called on this component, unless a callback is set to something other than NULL. A pointer to this class will be passed as the callback data.</p>
<p>Note: this callback is supplied because the user may wish to delete this component when it is closed.</p>
<p> <br/> <br/> <b>static SoXtComponent *	</b><b></b><b>getComponent</b><b>(Widget w)</b> <br/> <br/> This returns the <b>SoXtComponent</b> for this widget. If the widget is not an Inventor component, then NULL is returned.</p>
<p> <br/> <br/> <b>const char *	</b><b></b><b>getWidgetName</b><b>() const</b> <br/> <br/> <b>const char *	</b><b></b><b>getClassName</b><b>() const</b> <br/> <br/> Routines which return the widget name and the class name. The widget name is passed to the build method. The class name is predefined by each component. These names are used when retrieving X resource values for the component.</p>
 <h2>EXAMPLE</h2>
<p>This example shows how an Inventor component can be built inside a program using the Xt widget set. The example uses the <b>SoXtExaminerViewer</b> widget to view some simple geometry.</p>
<pre><b></b>
<b>#include &lt;Inventor/Xt/SoXt.h&gt;         </b>
<b>#include &lt;Inventor/nodes/SoCone.h&gt;</b>
<b>#include &lt;Inventor/Xt/viewers/SoXtExaminerViewer.h&gt;  </b>
<b>void main(int, char **argv)</b>
<b>{</b>
<b>    // Initialize Inventor and Xt, which must be done</b>
<b>    // before any Inventor calls are made.</b>
<b>    Widget myWindow = SoXt::init(argv[0]);</b>
<b>    </b>
<b>    // create the viewer in the toplevel window</b>
<b>    // and set some scene to display</b>
<b>    SoXtExaminerViewer *myViewer = new SoXtExaminerViewer(myWindow);</b>
<b>    myViewer-&gt;setSceneGraph( new SoCone() );</b>
<b>    </b>
<b>    // manage and map window on screen</b>
<b>    myViewer-&gt;show();</b>
<b>    SoXt::show(myWindow); // calls XtRealizeWidget()</b>
<b>    </b>
<b>    // Loop forever</b>
<b>    SoXt::mainLoop();</b>
<b>}</b>
<b></b></pre> <h2>SEE ALSO</h2>
<p><b>SoXt, SoXtRenderArea, SoXtViewer, SoXtMaterialEditor</b></p>
