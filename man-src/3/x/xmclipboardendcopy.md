---
title: "xmclipboardendcopy(3)"
name: "xmclipboardendcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardendcopy/"
description: "XmClipboardEndCopy – A clipboard function that completes the copying of data to the clipboard \"XmClipboardEndCopy\" \"clipboard functions\" \"XmClipboardEndCopy\""
---

<p><b>XmClipboardEndCopy</b> – A clipboard function that completes the copying of data to the clipboard &quot;XmClipboardEndCopy&quot; &quot;clipboard functions&quot; &quot;XmClipboardEndCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardEndCopy (display, window, item_id)
        Display * display;
        Window  window;
        long    item_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardEndCopy</b> locks the clipboard from access by other applications, places data in the clipboard data structure, and unlocks the clipboard. Data items copied to the clipboard by <b>XmClipboardCopy</b> are not actually entered in the clipboard data structure until the call to <b>XmClipboardEndCopy</b>.</p>
<p>This function also frees up temporary storage that was allocated by <b>XmClipboardStartCopy</b>, which must be called before <b>XmClipboardEndCopy</b>. The latter function should not be called if <b>XmClipboardCancelCopy</b> has been called.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each clipboard function it calls.</dd> 
<dt><i>item_id</i></dt> 
<dd>Specifies the number assigned to this data item, which was returned by a previous call to <b>XmClipboardStartCopy</b>.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardFail</b></dt> 
<dd>The function failed because <b>XmClipboardStartCopy</b> was not called.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcancelcopy/">XmClipboardCancelCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3) and <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
