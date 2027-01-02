---
title: "SoXt(3)"
name: "soxt"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soxt/"
description: "SoXt – routines for Inventor/Xt compatibility."
---

<p>SoXt – routines for Inventor/Xt compatibility.</p> <h2>INHERITS FROM</h2>
<p>SoXt</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/Xt/SoXt.h&gt;</code></pre><p>Methods from class SoXt:</p><pre><code>static Widget init(const char *appName, const char *className = "Inventor")
static void init(Widget topLevelWidget)
static void mainLoop()
static void nextEvent(XtAppContext appContext, XEvent *event)
static Boolean dispatchEvent(XEvent *event)
static XtAppContext getAppContext()
static Display * getDisplay()
static Widget getTopLevelWidget()
static void show(Widget widget)
static void hide(Widget widget)
static XmString encodeString(char *s)
static char * decodeString(XmString xs)
static void setWidgetSize(Widget w, const SbVec2s &amp;size)
static SbVec2s getWidgetSize(Widget w)
static Widget getShellWidget(Widget w)
static void createSimpleErrorDialog(Widget widget, char *dialogTitle, char *errorStr1, char *errorStr2 = NULL)
static void getPopupArgs(Display *d, int scr, ArgList args, int *n)
static void registerColormapLoad(Widget widget, Widget shell)
static void addColormapToShell(Widget widget, Widget shell)
static void removeColormapFromShell(Widget widget, Widget shell)</code></pre><h2>DESCRIPTION</h2>
<p>The SoXt class initializes Inventor for use with the Xt toolkit and Motif. <b>SoXt::init()</b> must be called in order for Inventor to work properly with Xt. <b>SoXt::mainLoop()</b> must be called in order for extension device events to be passed to Inventor render areas. The other methods are convenience functions.</p>
<p>Refer to the <b>SoXtComponent</b> man pages for examples on how this class should be used when using Inventor Xt components.</p> <h2>METHODS</h2><p><b>static Widget	</b><b></b><b>init</b><b>(const char *appName, const char *className = &quot;Inventor&quot;)</b> <br/> <br/> This is called to initialize Inventor and Xt, and bind Inventor with Xt event handling so that Inventor sensors will work correctly. This returns the top level shell widget. This method will call <b>SoDB::init()</b>, <b>SoNodeKit::init()</b>, <b>SoInteraction::init()</b> and <b>XtAppInitialize()</b>.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>init</b><b>(Widget topLevelWidget)</b> <br/> <br/> This alternate form of init allows the application to initialize Xt. The passed widget should be the top level shell widget returned from the Xt initializiation. This method will call <b>SoDB::init()</b>, <b>SoNodeKit::init()</b>, <b>SoInteraction::init()</b> and <b>XtAppInitialize()</b>.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>mainLoop</b><b>()</b> <br/> <br/> This retrieves and dispatches events (loops forever). Unlike Xt which ignores extension devices (i.e. any device besides mouse and keyboard), this main loop will dispatch events from input extension devices like the spaceball. It calls <b>SoXt::nextEvent()</b> and <b>SoXt::dispatchEvent()</b> to do this. If only the mouse and keyboard devices are used, this is equivalent to calling <b>XtAppMainLoop()</b>.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>nextEvent</b><b>(XtAppContext appContext, XEvent *event)</b> <br/> <br/> Get the nextEvent by calling <b>XtAppNextEvent()</b>. The <b>appContext</b> can be had by calling <b>SoXt::getAppContext()</b>.</p>
<p> <br/> <br/> <b>static Boolean	</b><b></b><b>dispatchEvent</b><b>(XEvent *event)</b> <br/> <br/> Dispatch the passed event to a handler. Mouse and keyboard events are dispatched by calling <b>XtDispatchEvent()</b>. Events from input extension devices are dispatched by code implemented in this routine. This returns True if a handler was found, else it returns False.</p>
<p> <br/> <br/> <b>static XtAppContext	</b><b></b><b>getAppContext</b><b>()</b> <br/> <br/> <b>static Display *	</b><b></b><b>getDisplay</b><b>()</b> <br/> <br/> <b>static Widget	</b><b></b><b>getTopLevelWidget</b><b>()</b> <br/> <br/> These return information based on the top level widget returned by or passed to init.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>show</b><b>(Widget widget)</b> <br/> <br/> <b>static void	</b><b></b><b>hide</b><b>(Widget widget)</b> <br/> <br/> Convenience routines to show and hide the passed widget.</p>
<p>For a shell widget, this is equivalent to calling <b>RealizeWidget()</b> + <b>XMapWindow()</b> or <b>XMapRaised()</b> if window already exists (raise and de-iconify). <b>hide()</b> will then call <b>XUnmapWindow()</b>.</p>
<p>For a subwidget, those simply calls <b>XtManageChild()</b> and <b>XtUnmanageChild()</b>.</p>
<p> <br/> <br/> <b>static XmString	</b><b></b><b>encodeString</b><b>(char *s)</b> <br/> <br/> <b>static char *	</b><b></b><b>decodeString</b><b>(XmString xs)</b> <br/> <br/> These are convenience routines for encoding a character string as an <b>XmString</b>, and decoding an <b>XmString</b> back to a character string. (<b>XmString</b> is a Motif string). The application is responsible for freeing up the memory pointed to by these return values. Use <b>XmStringFree()</b> to free an <b>XmString</b>, and <b>free()</b> to free a character pointer.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setWidgetSize</b><b>(Widget w, const SbVec2s &amp;size)</b> <br/> <br/> <b>static SbVec2s	</b><b></b><b>getWidgetSize</b><b>(Widget w)</b> <br/> <br/> Convenience routines to set/get the size of the given widget. Those are equivalent to calling <b>XtSetValues()</b> and <b>XtGetValues()</b> on <b>XtNheight</b> and <b>XtNwidth</b> widget resources.</p>
<p> <br/> <br/> <b>static Widget	</b><b></b><b>getShellWidget</b><b>(Widget w)</b> <br/> <br/> Convenience routine which will return the ShellWidget containing the given widget. The widget tree is traversed up until a shell widget is found using <b>XtIsShell()</b>.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>createSimpleErrorDialog</b><b>(Widget widget, char *dialogTitle, char *errorStr1, char *errorStr2 = NULL)</b> <br/> <br/> Convenience routine which brings a simple motif error dialog box displaying the given error string(s) and window title. The OK button, which destroys the dialog, is the only button displayed. The widget argument is used to create and center the dialog ( using <b>XmCreateErrorDialog()</b>).</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>getPopupArgs</b><b>(Display *d, int scr, ArgList args, int *n)</b> <br/> <br/> Convenience routine which gets visual args for the popup planes. These args can then be passed in to <b>XmCreatePulldownMenu()</b> or <b>XmCreatePopupMenu()</b> to create menus in the popup planes. <b>registerColormapLoad()</b> must be called for each pulldown menu to properly load/unload the overlay color map on the shell when needed.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>registerColormapLoad</b><b>(Widget widget, Widget shell)</b> <br/> <br/> Convenience routine which will register map/unmap callbacks to load and unload the pulldown menu color map right before the menu is about to be posted. This should be called when creating pulldown or popup menus in the overlays. This will make sure that the right color map is loaded into the shell widget (to make the pulldown/popup look right) and remove it when no longer needed (to make sure the OpenGL overlay widget color map is correctly loaded for 8 bit machines).</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>addColormapToShell</b><b>(Widget widget, Widget shell)</b> <br/> <br/> <b>static void	</b><b></b><b>removeColormapFromShell</b><b>(Widget widget, Widget shell)</b> <br/> <br/> Convenience routine to insert/remove the given widget colormap onto the supplied shell widget. This will not replace the existing installed colormaps (or list of windows), but instead insert the new colormap first into the existing list using <b>XGetWMColormapWindows()</b> and <b>XSetWMColormapWindows()</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>SoXtComponent</b></p>
