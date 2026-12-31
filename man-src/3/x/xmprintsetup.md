---
title: "xmprintsetup(3)"
name: "xmprintsetup"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmprintsetup/"
description: "XmPrintSetup – setup and create a Print Shell widget"
---

<p><b>XmPrintSetup</b> – setup and create a Print Shell widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Print.h&gt;
Widget XmPrintSetup(
Widget video_widget,
Screen *print_screen,
String print_shell_name,
ArgList args,
Cardinal num_args);</code></pre><h2>DESCRIPTION</h2>
<p>A function that does the appropriate setting and creates a realized <b>XmPrintShell</b> that it returns to the caller. This function hides the details of the <b>Xt</b> to set up a valid print shell hierarchy for the application. It is also meant to encourage consistency in the way applications root their print widget hierarchy.</p>
<p><b>print_screen</b> must belong to a Display connection that has already been initialized with <b>Xt</b>.</p>
<p>The <b>video_widget</b> is used to get at the application context, application name and class, and <b>argc/argv</b> stored on the <b>applicationShell</b> that roots this widget. If no <b>applicationShell</b> is found, <b>NULL argv/argc</b> are used.</p>
<p><b>XmPrintSetup</b> then creates an unrealized <b>ApplicationShell</b> with the same name and class as the one given by the video display, on the print display and on the print screen specified.</p>
<p>An <b>XmPrintShell</b> is then created as a child of this toplevel shell, using <b>XtCreatePopupShell</b>, with the name <b>print_shell_name</b>, and using the <b>args</b> provided. It then realizes and maps the print shell, using <b>XtPopup</b> with <b>XtGrabNone</b>.</p>
<p>This way, application resource files and users can specify print specific attributes using the following syntax (if <b>print_shell_name</b> is &quot;Print&quot;):</p>

<pre>Dtpad.Print*textFontList: somefont
*Print*background:white
*Print*highlightThickness:0</pre>
<dl> 
<dt><i>video_widget</i></dt> 
<dd>A video widget to fetch app video data from.</dd> 
<dt><i>print_screen</i></dt> 
<dd>A print screen on the print display - specifies the screen onto which the new shell is created.</dd> 
<dt><i>print_shell_name</i></dt> 
<dd>Specifies the name of the XmPrintShell created on the X Print server.</dd> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list from which to get the resources for the XmPrintShell.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the argument list.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The id the <b>XmPrintShell</b> widget created on the X Print Server connection, or NULL if an error has occured.</p> <h2>ERRORS/WARNINGS</h2>
<p>None.</p> <h2>EXAMPLES</h2>
<p>From the <b>OK</b> callback and the <b>SetUp</b> callback of the primary print dialog widget:</p>

<pre>static void
printOKCB(Widget, XtPointer call_data, XtPointer client_data)
{
  AppPrint *p = (AppPrint *) client_data;
  DtPrintSetupCallbackStruct *pbs =
                         (XmPrintCallbackStruct *) call_data;
  /* connect if not already done.
     the print dialog callback always provides valid
             printer name, print display and screen
             already initialized: XpInitContext called */
 */
  p-&gt;print_shell = XmPrintSetup (widget, pbs-&gt;print_screen,
                                              &quot;Print&quot;, NULL, 0);
  ...
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmprintshell/">XmPrintShell</a></b>(3), <b><a href="/docs/linux/man/3-xmredisplaywidget/">XmRedisplayWidget</a></b>(3), <b><a href="/docs/linux/man/3-xmprinttofile/">XmPrintToFile</a></b>(3), <b><a href="/docs/linux/man/3-xmprintpopuppdm/">XmPrintPopupPDM</a></b>(3)</p>
