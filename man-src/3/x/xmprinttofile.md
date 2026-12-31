---
title: "xmprinttofile(3)"
name: "xmprinttofile"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmprinttofile/"
description: "XmPrintToFile – Retrieves and saves data that would normally be printed by the X Print Server."
---

<p><b>XmPrintToFile</b> – Retrieves and saves data that would normally be printed by the X Print Server.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Print.h&gt;
XtEnumXmPrintToFile(
Display*dpy,
Stringfilename,
XPFinishProcfinish_proc,
XtPointerclient_data);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmPrintToFile</b> hides the details of X display connection and <b>XpGetDocumentData</b> to the Motif application programmer.</p>
<p>This function is a convenience routine that hides the details of the X and Xp internals to the application programmer by calling the <b>XpGetDocumentData</b> function with appropriate save and finish callbacks.</p>
<p>This is used in the context of X Printing when the user has specified the &quot;print-to-file&quot; option from a regular Print Setup Dialog box.</p>
<p><b>XmPrintToFile</b> first tries to open the given filename for writing and returns <b>False</b> if it can't. Else, it uses <b>XpGetDocumentData</b>, giving it a save proc that writes the data received in the file and a finish proc that closes the file or removes it on an unsuccessful termination. It calls <b>finish_proc</b> at that point, passing it the argument received from the Xp layer (<b>status == XPGetDocFinished</b> means the file is valid and was closed, otherwise the file was removed).</p>
<p><b>XmPrintToFile</b> is non-blocking; if it returns successfully, it just means the file was opened successfully, not that all the data was received.</p>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Print display connection.</dd> 
<dt><i>filename</i></dt> 
<dd>Name of the file to put the print data in.</dd> 
<dt><i>finish_proc</i></dt> 
<dd>Called when all the data has been received.</dd> 
<dt><i>client_data</i></dt> 
<dd>Passed with the <i>finish_proc</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>False</b> if the filename could not be created or opened for writing, <b>True</b> otherwise.</p> <h2>ERRORS/WARNINGS</h2>
<p>Not applicable</p> <h2>EXAMPLES</h2>
<p>A typical OK callback from a <b>DtPrintSetupBox</b>:</p>

<pre>PrintOKCallback(widget...)
/*-------------*/
{   int save_data = XPSpool;
    pshell = XmPrintSetup (widget, pbs-&gt;print_screen,
                                   &quot;Print&quot;, NULL, 0);
    XtAddCallback(pshell, XmNstartJobCallback, startJobCB, data);
    if (pbs-&gt;destination == DtPRINT_TO_FILE)
                 save_data = XPGetData;
    /* start job must precede XpGetDocumentData in XmPrintToFile */
    XpStartJob(XtDisplay(pshell), save_data);
    XFlush(XtDisplay(pshell));  /* maintain the sequence
                                 between startjob and getdocument */
    /* setup print to file */
    if (pbs-&gt;destination == DtPRINT_TO_FILE)
        XmPrintToFile(XtDisplay(pshell),
                                 pbs-&gt;dest_info, FinishPrintToFile, NULL);
    }
}
static void
startJobCB(Widget, XtPointer call_data, XtPointer client_data)
{
  print(p);   /* rendering happens here */
  XpEndJob(XtDisplay(p-&gt;print_shell));
  /* clean up */
  XtDestroyWidget(p-&gt;print_shell);
          XtCloseDisplay(XtDisplay(p-&gt;print_shell));
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmprintsetup/">XmPrintSetup</a></b>(3), <b><a href="/docs/linux/man/3-xmprintshell/">XmPrintShell</a></b>(3), <b><a href="/docs/linux/man/3-xmredisplaywidget/">XmRedisplayWidget</a></b>(3), <b><a href="/docs/linux/man/3-xmprintpopuppdm/">XmPrintPopupPDM</a></b>(3)</p>
