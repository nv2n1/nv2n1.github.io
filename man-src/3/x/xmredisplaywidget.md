---
title: "xmredisplaywidget(3)"
name: "xmredisplaywidget"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmredisplaywidget/"
description: "XmRedisplayWidget – Synchronously activates the expose method of a widget to draw its content"
---

<p><b>XmRedisplayWidget</b> – Synchronously activates the <b>expose</b> method of a widget to draw its content</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
voidXmRedisplayWidget(
Widgetwidget);</code></pre><h2>DESCRIPTION</h2>
<p>This function is a convenience routine that hides the details of the Xt internals to the application programmer by calling the <b>expose</b> method of the given widget with a well formed <b>Expose</b> event and <b>Region</b> corresponding to the total area of the widget. If the widget doesn't have an <b>Expose</b> method, the function does nothing.</p>
<p>This is primarily used in the context of X Printing if the programming model chosen by the application is <i>synchronous</i>; that is, it doesn't rely of X Print events for the driving of page layout but wants to completely control the sequence of rendering requests.</p>
<p><b>XmRedisplayWidget</b> doesn't clear the widget window prior to calling the <b>expose</b> method, since this is handled by calls to <b>XpStartPage</b> .</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>The widget to redisplay.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>ERRORS/WARNINGS</h2>
<p>Not applicable</p> <h2>EXAMPLES</h2>
<p>In the following, a simple application wants to print the content of a multi-page text widget (similar to <b>dtpad</b>).</p>

<pre>PrintOKCallback(print_dialog...)
/*-------------*/
{
    pshell = XmPrintSetup (print_dialog, pbs-&gt;print_screen,
                                   &quot;Print&quot;, NULL, 0);
    XpStartJob(XtDisplay(pshell), XPSpool);
    /**** here I realize the shell, get its size, create my widget
     hierarchy: a bulletin board, and then a text widget,
     that I stuff with the video text widget buffer */
    /* get the total number of pages to print */
    XtVaGetValues(ptext, XmNrows, &amp;prows,
                         XmNtotalLines, n_lines, NULL);
    n_pages = n_lines / prows;
    /***** now print the pages in a loop */
    for (cur_page=0; cur_page != n_pages; cur_page++) {
               XpStartPage(XtDisplay(pshell), XtWindow(pshell), False);
               XmRedisplayWidget(ptext);  /* do the drawing */
               XpEndPage(XtDisplay(pshell));
        XmTextScroll(ptext, prows);  /* get ready for next page */
    }
    /***** I'm done */
    XpEndJob(XtDisplay(pshell));
}</pre>
<p>Of course, one could change the above code to include it in a <b>fork()</b> branch so that the main program is not blocked while printing is going on. Another way to achieve a &quot;print-in-the-background&quot; effect is to use an Xt workproc. Using the same sample application, that gives us:</p>

<pre>Boolean
PrintOnePageWP(XtPointer npages) /* workproc */
/*-------------*/
{
    static int cur_page = 0;
    cur_page++;
    XpStartPage(XtDisplay(pshell), XtWindow(pshell), False);
    XmRedisplayWidget(ptext);  /* do the drawing */
    XpEndPage(XtDisplay(pshell));
    XmTextScroll(ptext, prows);  /*  get ready for next page */
    if (cur_page == n_pages) { /***** I'm done */
        XpEndJob(XtDisplay(pshell));
        XtDestroyWidget(pshell);
        XtCloseDisplay(XtDisplay(pshell));
    }
    return (cur_page == n_pages);
}
PrintOKCallback(...)
/*-------------*/
{
    pshell = XmPrintSetup (widget, pbs-&gt;print_screen,
                                   &quot;Print&quot;, NULL, 0);
    XpStartJob(XtDisplay(pshell), XPSpool);
    /**** here I get the size of the shell, create my widget
          hierarchy: a bulletin board, and then a text widget,
                  that I stuff with the video text widget buffer */
    /* get the total number of pages to print */
    /* ... same code as above example */
    /***** print the pages in the background */
    XtAppAddWorkProc(app_context, PrintOnePageWP, n_pages);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmprintsetup/">XmPrintSetup</a></b>(3), <b><a href="/docs/linux/man/3-xmprintshell/">XmPrintShell</a></b>(3)</p>
