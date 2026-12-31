---
title: "xmprintpopuppdm(3)"
name: "xmprintpopuppdm"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmprintpopuppdm/"
description: "XmPrintPopupPDM – Send a notification for the PDM to be popped up"
---

<p><b>XmPrintPopupPDM</b> – Send a notification for the PDM to be popped up</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Print.h&gt;
XtEnum XmPrintPopupPDM(
Widgetprint_shell,
Widgetvideo_transient_for);</code></pre><h2>DESCRIPTION</h2>
<p>A convenience function that sends a notification to start a Print Dialog Manager on behalf of the application, <b>XmPrintPopupPDM</b> hides the details of the X selection mechanism used to notify the PDM that a new dialog must be popped up for this application.</p>
<p><b>XmPrintPopupPDM</b> sends a selection request to either the print display of the print shell, or the video display of the transient_for video widget (depending on the environment variable <b>XPDMDISPLAY</b>, which can only takes the value &quot;print&quot; or &quot;video&quot;), asking for the PDM windows to be popped up on behalf of the app.</p>
<p>Return right away with status of <b>XmPDM_NOTIFY_FAIL</b> (e.g. if the function couldn't malloc memory for the selection value, or if <b>XPDMDISPLAY</b> is not &quot;print&quot; or &quot;video&quot;) or with <b>XmPDM_NOTIFY_SUCCESS</b> , which only means a &quot;message&quot; was sent out to the PDM specified by <b>XPDMSELECTION</b> , not that it's already up on the screen yet.</p>
<p>In order to know if the PDM is up, or not running, the application must register a <b>XmNpdmNotificationCallback</b> with the Print Shell.</p>
<p><b>XmPrintPopupPDM</b> puts up an <b>InputOnly</b> window on top of the dialog, so that the end user doesn't use the print setup dialog while the PDM is trying to come up. This window is automatically removed when the shell is about to call the callback for the first time.</p>
<dl> 
<dt><i>print_shell</i></dt> 
<dd>The Print Shell used for this print job and context.</dd> 
<dt><i>video_transient_for</i></dt> 
<dd>The video widget dealing with application print setup.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns <b>XmPDM_NOTIFY_SUCCESS</b> if the function was able to send the notification out to the PDM process, <b>XmPDM_NOTIFY_FAIL</b> otherwise.</p> <h2>ERRORS/WARNINGS</h2>
<p>Not applicable.</p> <h2>EXAMPLES</h2>
<p>Example of callback from a Print set up dialog box &quot;Setup...&quot; button:</p>

<pre>PrintSetupCallback(print_dialog...)
/*-------------*/
{
    if (XmPrintPopupPDM (pshell, XtParent(print_dialog)) !=
                                    XmPDM_NOTIFY_SUCCESS) {
        /* some error dialog */
    }
}</pre>
<p>Example of <b>XmNpdmNotificationCallback</b> from a Print Shell:</p>

<pre>pdmNotifyCB(print_shell...)
{
    XmPrintShellCallBackStruct * pr_cb = ...
    switch (pr_cb-&gt;reason) {
       case XmCR_PDM_NONE:
           /* no PDM available */
           PostErrorDialog(...);
           break;
       case XmCR_PDM_VXAUTH:
           /* PDM is not authorized ... */
           PostErrorDialog(...);
           break;
       case XmCR_PDM_UP: the PDM is up and running
           /* everything is fine */
           break;
               default: /* other cases */
   }
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xmprintsetup/">XmPrintSetup</a></b>(3), <b><a href="/docs/linux/man/3-xmprintshell/">XmPrintShell</a></b>(3), <b><a href="/docs/linux/man/3-xmredisplaywidget/">XmRedisplayWidget</a></b>(3), <b><a href="/docs/linux/man/3-xmprinttofile/">XmPrintToFile</a></b>(3)</p>
