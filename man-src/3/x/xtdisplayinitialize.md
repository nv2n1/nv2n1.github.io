---
title: "xtdisplayinitialize(3)"
name: "xtdisplayinitialize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtdisplayinitialize/"
description: "XtDisplayInitialize, XtOpenDisplay, XtDatabase, XtScreenDatabase, XtCloseDisplay – initialize, open, or close a display"
---

<p>XtDisplayInitialize, XtOpenDisplay, XtDatabase, XtScreenDatabase, XtCloseDisplay – initialize, open, or close a display</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtDisplayInitialize(XtAppContext <i>app_context</i>, Display *<i>display</i>, const char *<i>application_name</i>, const char *<i>application_class</i>, XrmOptionDescRec *<i>options</i>, Cardinal <i>num_options</i>, int *<i>argc</i>, char **<i>argv</i>);</p>
<p>Display *XtOpenDisplay(XtAppContext <i>app_context</i>, const char *<i>display_string</i>, const char *<i>application_name</i>, const char *<i>application_class</i>, XrmOptionDescRec *<i>options</i>, Cardinal <i>num_options</i>, int *<i>argc</i>, char **<i>argv</i>);</p>
<p>void XtCloseDisplay(Display *<i>display</i>);</p>
<p>XrmDatabase XtDatabase(Display *<i>display</i>);</p>
<p>XrmDatabase XtScreenDatabase(Screen* <i>screen</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>argc</i></dt> 
<dd>Specifies a pointer to the number of command line parameters.</dd> 
<dt><i>argv</i></dt> 
<dd>Specifies the command line parameters.</dd> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>application_class</i></dt> 
<dd>Specifies the class name of this application, which usually is the generic name for all instances of this application.</dd> 
<dt><i>application_name</i></dt> 
<dd>Specifies the name of the application instance.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the display. Note that a display can be in at most one application context.</dd> 
<dt><i>num_options</i></dt> 
<dd>Specifies the number of entries in the options list.</dd> 
<dt><i>options</i></dt> 
<dd>Specifies how to parse the command line for any application-specific resources. The options argument is passed as a parameter to <b>XrmParseCommand</b>. For further information, see <i>Xlib - C Language X Interface</i>.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen whose resource database is to be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtDisplayInitialize</b> function builds the resource database, calls the Xlib <b>XrmParseCommand</b> function to parse the command line, and performs other per display initialization. After <b>XrmParseCommand</b> has been called, argc and argv contain only those parameters that were not in the standard option table or in the table specified by the options argument. If the modified argc is not zero, most applications simply print out the modified argv along with a message listing the allowable options. On UNIX-based systems, the application name is usually the final component of argv[0]. If the synchronize resource is <b>True</b> for the specified application, <b>XtDisplayInitialize</b> calls the Xlib <b>XSynchronize</b> function to put Xlib into synchronous mode for this display connection. If the reverseVideo resource is <b>True</b>, the Intrinsics exchange <b>XtDefaultForeground</b> and <b>XtDefaultBackground</b> for widgets created on this display. (See Section 9.6.1).</p>
<p>The <b>XtOpenDisplay</b> function calls <b>XOpenDisplay</b> the specified display name. If display_string is NULL, <b>XtOpenDisplay</b> uses the current value of the -display option specified in argv and if no display is specified in argv, uses the user's default display (on UNIX-based systems, this is the value of the DISPLAY environment variable).</p>
<p>If this succeeds, it then calls <b>XtDisplayInitialize</b> and pass it the opened display and the value of the -name option specified in argv as the application name. If no name option is specified, it uses the application name passed to <b>XtOpenDisplay</b>. If the application name is NULL, it uses the last component of argv[0]. <b>XtOpenDisplay</b> returns the newly opened display or NULL if it failed.</p>
<p><b>XtOpenDisplay</b> is provided as a convenience to the application programmer.</p>
<p>The <b>XtCloseDisplay</b> function closes the specified display as soon as it is safe to do so. If called from within an event dispatch (for example, a callback procedure), <b>XtCloseDisplay</b> does not close the display until the dispatch is complete. Note that applications need only call <b>XtCloseDisplay</b> if they are to continue executing after closing the display; otherwise, they should call <b>XtDestroyApplicationContext</b> or just exit.</p>
<p>The <b>XtDatabase</b> function returns the fully merged resource database that was built by <b>XtDisplayInitialize</b> associated with the display that was passed in. If this display has not been initialized by <b>XtDisplayInitialize</b>, the results are not defined.</p>
<p>The <b>XtScreenDatabase</b> function returns the fully merged resource database associated with the specified screen. If the <i>screen</i> does not belong to a <b>Display</b> initialized by <b>XtDisplayInitialize</b>, the results are undefined.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappcreateshell/">XtAppCreateShell</a>(3), <a href="/docs/linux/man/3-xtcreateapplicationcontext/">XtCreateApplicationContext</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
