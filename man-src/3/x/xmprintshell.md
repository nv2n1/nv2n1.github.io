---
title: "xmprintshell(3)"
name: "xmprintshell"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmprintshell/"
description: "XmPrintShell – a shell widget class used for printing in Motif"
---

<p><b>XmPrintShell</b> – a shell widget class used for printing in Motif</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Print.h&gt;
Boolean XmIsPrintShell(
Widget);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>XmPrintShell</b> provides the Motif application programmer with an Xt widget oriented API to some of the X Print resources and a callback to drive the pagination.</p>
<p>The <b>XmPrintShell</b> provides a simple callback to handle the pagination logic, and a set of resources to get and set common printer attributes.</p>
<p>If not created on an <b>XPrint</b> connection, <b>XmPrintShell</b> behaves as a regular applicationShell.</p>
<p>The <b>XmPrintShell</b> also initializes the <b>Xp</b> extension event handling mechanism, by registering an extension selector that calls <b>XpSelectInput</b> and event dispatcher for print and attributes <b>Xp</b> events, so applications can use <b>XtInsertEventTypeHandler</b> to register their own handler with the <b>Xp</b> events.</p> <h3>Arguments</h3>
<p>No <b>XmCreate</b> function is provided, since this is a toplevel shell, most likely created thru some <b>Xt</b> shell creation routine or <b>XmPrintSetup</b>.</p> <h3>Classes</h3>
<p><b>XmPrintShell</b> is a subclass of <b>ApplicationShell</b>; it inherits behavior, resources and traits from all its superclasses. The class pointer is <b>XmPrintShellWidgetClass</b>.</p> <h3>New Resources</h3>
<table> <tr> <td colspan="5" style="text-align: center;"><b>XmPrintShell Resource Set</b></td> </tr> <tr> <td><b>Name</b></td> <td><b>Class</b></td> <td><b>Type</b></td> <td><b>Default</b></td> <td><b>Access</b></td> </tr> <tr> <td><b>XmNstartJobCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td><b>NULL</b></td> <td><b>CSG</b></td> </tr> <tr> <td><b>XmNendJobCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td><b>NULL</b></td> <td><b>CSG</b></td> </tr> <tr> <td><b>XmNpageSetupCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td><b>NULL</b></td> <td><b>CSG</b></td> </tr> <tr> <td><b>XmNminX</b></td> <td><b>XmCMinX</b></td> <td><b>Dimension</b></td> <td><b>dynamic</b></td> <td><b>G</b></td> </tr> <tr> <td><b>XmNminY</b></td> <td><b>XmCMinY</b></td> <td><b>Dimension</b></td> <td><b>dynamic</b></td> <td><b>G</b></td> </tr> <tr> <td><b>XmNmaxX</b></td> <td><b>XmCMaxX</b></td> <td><b>Dimension</b></td> <td><b>dynamic</b></td> <td><b>G</b></td> </tr> <tr> <td><b>XmNmaxY</b></td> <td><b>XmCMaxY</b></td> <td><b>Dimension</b></td> <td><b>dynamic</b></td> <td><b>G</b></td> </tr> <tr> <td><b>XmNdefaultPixmapResolution</b></td> <td><b>XmCDefaultPixmapResolution</b></td> <td><b>unsigned short</b></td> <td><b>100</b></td> <td><b>CSG</b></td> </tr> <tr> <td><b>XmNpdmNotificationCallback</b></td> <td><b>XmCCallback</b></td> <td><b>XtCallbackList</b></td> <td><b>NULL</b></td> <td><b>CSG</b></td> </tr>
</table>
<dl> 
<dt><i>XmNstartJobCallback</i></dt> 
<dd>Specifies the callback driving the beginning of rendering. It is safe for an application to start rendering after this callback has been activated. <b>XpStartJob</b> must be called to trigger this callback.</dd> 
<dt><i>XmNendJobCallback</i></dt> 
<dd>Specifies the callback driving the end of rendering. Notify the client that all rendering has been processed (whether on print-to-file or regular spool). <b>XpEndJob</b> is called by the print shell to trigger this callback.</dd> 
<dt><i>XmNpageSetupCallback</i></dt> 
<dd>Specifies the callback driving the page layout. It is safe for an app to start rendering from this callback even if the <b>XmNstartJobCallback</b> is not used.</dd> 
<dt><i>XmNminX, XmNminY, XmNmaxX, XmNmaxY</i></dt> 
<dd>Specify the imageable area of the page in the current print context. <b>XmPrintShell</b> also maintains a proper size at all times by updating its own widget dimension whenever an attribute, such as resolution or orientation, changes. It is sized in its <b>Initialize</b> routine so that the application can rely on a proper size before the first <b>StartPage</b> call is issued.</dd> 
<dt><i>XmNdefaultPixmapResolution</i></dt> 
<dd>Indicates the resolution in dpi (dot per inch) of the image files read and converted by Motif for the widget descendants of this shell. It is used to determine a scaling ratio to be applied to pixmap created thru regular pixmap/icon conversion of the following Widget resources:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmLabel</b>.label*Pixmap, <b>XmIconG</b>.*IconPixmap <b>XmToggleB</b>.selectPixmap, <b>XmPushBG</b>.armPixmap, <b>XmIconG</b>.*IconMask, <b>XmMessageBox</b>.symbolPixmap, <b>XmContainer</b>.*StatePixmap, ...</dd> 
<dt> •</dt> 
<dd>Leaving out the pixmap resources being used for tiling (XmNhighlightPixmap, XmNtopShadowPixmap, XmNbottomShadowPixmap, XmNbackgroundPixmap, ...)</dd>
</dl> <dl> 
<dt><i>XmNpdmNotificationCallback</i></dt> 
<dd>A callback notifying the application about the status of the PDM (see XmPrintPopupPDM). A XmPrintShellCallbackStruct is used, with reason:</dd>
</dl> <dl> 
<dt> •</dt> 
<dd><b>XmCR_PDM_NONE</b>: no PDM available on this display for the named selection (provided in detail)</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_START_VXAUTH</b> : the PDM is not authorized to connect to the video display.</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_START_PXAUTH</b> : the PDM is not authorized to connect to the print display.</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_UP</b> : the PDM is up and running</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_OK</b> : the PDM has exited with OK status</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_CANCEL</b> : the PDM has exited with CANCEL</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_START_ERROR</b> : the PDM cannot start due to some error (usually logged)</dd> 
<dt> •</dt> 
<dd><b>XmCR_PDM_EXIT_ERROR</b> : the PDM has exited with an error</dd>
</dl> <h3>Callback Information</h3>
<p>The <b>XmNstartJobCallback</b>, <b>XmNendJobCallback,</b> <b>XmNpageSetupCallback</b> and <b>XmNpdmNotificationCallback</b> operate on a <b>XmPrintShellCallbackStruct</b>, which is defined as follow:</p>

<pre>typedef struct
{
    int     reason;  /* XmCR_START_JOB, XmCR_END_JOB,
                        XmCR_PAGE_SETUP, XmCR_PDM_* */
    XEvent  *event;
    XPContext print_context;
    Boolean last_page; /* in_out */
    XtPointer detail;
} XmPrintShellCallbackStruct;</pre> <h3>Additional Behavior</h3>
<p>The <b>last_page</b> field is only meaningful when the reason is <b>XmCR_PAGE_SETUP</b>.</p>
<p>The page setup callback is called with <b>last_page</b> <b>False</b> to notify the application that it has to get its internal layout state ready for the next page. Typically, a widget based application will change the content of a <b>Label</b> showing the page number, or scroll the content of the <b>Text</b> widget.</p>
<p>When the application has processed its last page, it should set the <b>last_page</b> field in the callback struct to <b>True</b>. The callback will be called a last time after that with <b>last_page</b> <b>False</b> to notify the application that it can safely clean-up its internal state (e.g., destroy widgets).</p>
<p>No drawing should occur from within the callback function in the application, this is an Exposure event-driven programming model where widgets render themselves from their expose methods.</p>
<p>The print shell calls <b>XpStartPage</b> after the <b>pageSetupCallback</b> returns, and <b>XpEndPage</b> upon reception of <b>StartPageNotify</b>.</p> <h2>ERRORS/WARNINGS</h2>
<p><b>XmPrintShell</b> can generate the following warnings:</p>
<dl> 
<dt> •</dt> 
<dd><b>Not connected to a valid X Print Server: behavior undefined.</b></dd> 
<dt> •</dt> 
<dd><b>Attempt to set an invalid resolution on a printer: %s</b></dd> 
<dt> •</dt> 
<dd><b>Attempt to set an invalid orientation on a printer: %s</b></dd>
</dl> <h2>RETURN VALUE</h2>
<p>Not applicable</p> <h2>EXAMPLES</h2>
<pre>PrintOnePageCB(Widget pshell, XtPointer npages,
/*----------*/ XmPrintSetPageCBStruct psp)
{
    static int cur_page = 0;
    cur_page++;
    if (! psp-&gt;last_page
        &amp;&amp; curPage &gt; 1) /* no need to scroll for the first page */
    {
        XmTextScroll(ptext, prows);  /* get ready for next page */
    } else {    /**** I'm done */
       XtDestroyWidget(pshell);
       XtCloseDisplay(XtDisplay(pshell));
    }
    if (cur_page == (int) n_pages) psp-&gt;last_page = True;
}
PrintOKCallback(...)
/*-------------*/
{
    pshell = XmPrintSetup (widget, pbs-&gt;print_screen,
                                   &quot;Print&quot;, NULL, 0);
    XpStartJob(XtDisplay(pshell), XPSpool);
    /**** here I get the size of the shell, create my widget
          hierarchy: a bulleting board, and then a text widget,
          that I stuff with the video text widget buffer */
    /* get the total number of pages to print */
    /* same code as previous example to get n_pages */
    /****  set up my print callback */
    XtAddCallback(pshell,  XmNpageSetUpCallback,
                           PrintOnePageCB, n_pages);
}</pre>
<p>Examples of <b>XmNdefaultPixmapResolution</b> usage:</p>
<dl> 
<dt> •</dt> 
<dd>An application reuses the same image sources it uses for the video interface, in XBM, XPM, PNG or JPEG, to layout on its printed pages. In this case, scaling is seamless.</dd>
</dl>

<pre>    ! icon.xpm is 30x30 pixels
    app*dialog.pushb.labelPixmap:icon.xpm
    ! print is 400dpi
    app.print*form.lab.labelPixmap:icon.xpm
    ! 120x120 pixels on the paper (auto scaling)</pre>
<dl> 
<dt> •</dt> 
<dd>An application provides a new set of image files, for a given printer resolution (say 300). It doesn't want automatic scaling by the toolkit for that resolution, it wants scaling based on these 300dpi images for higher resolution. It creates its print shell inside using the name &quot;printHiRes&quot; and adds the following in its resource file:</dd>
</dl>

<pre>    app.printHiRes.defaultPixmapResolution:300
    ! icon300.xpm is 120x120 pixels
    app.printHiRes*form.lab.labelPixmap:icon300.xpm
    ! 120x120 pixels on the paper (no scaling)</pre>
<p>This way a printer resolution of 600 will result in a scale of a 300 dpi image by 2 (dpi=600 divided by base=300), while a printer resolution of 150 (using default print shell name &quot;print&quot;) will use the 100 dpi icon scaled by 1.5 (dpi=150 divided by default base=100).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmprintsetup/">XmPrintSetup</a></b>(3), <b><a href="/docs/linux/man/3-xmredisplaywidget/">XmRedisplayWidget</a></b>(3), <b><a href="/docs/linux/man/3-xmprinttofile/">XmPrintToFile</a></b>(3), <b><a href="/docs/linux/man/3-xmprintpopuppdm/">XmPrintPopupPDM</a></b>(3)</p>
