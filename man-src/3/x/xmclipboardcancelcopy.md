---
title: "xmclipboardcancelcopy(3)"
name: "xmclipboardcancelcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardcancelcopy/"
description: "XmClipboardCancelCopy – A clipboard function that cancels a copy to the clipboard \"XmClipboardCancelCopy\" \"clipboard functions\" \"XmClipboardCancelCopy\""
---

<p><b>XmClipboardCancelCopy</b> – A clipboard function that cancels a copy to the clipboard &quot;XmClipboardCancelCopy&quot; &quot;clipboard functions&quot; &quot;XmClipboardCancelCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardCancelCopy (display, window, item_id)
        Display * display;
        Window  window;
        long    item_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardCancelCopy</b> cancels the copy to clipboard that is in progress and frees up temporary storage. When a copy is to be performed, <b>XmClipboardStartCopy</b> allocates temporary storage for the clipboard data. <b>XmClipboardCopy</b> copies the appropriate data into the the temporary storage. <b>XmClipboardEndCopy</b> copies the data to the clipboard structure and frees up the temporary storage structures. If <b>XmClipboardCancelCopy</b> is called, the <b>XmClipboardEndCopy</b> function does not have to be called. A call to <b>XmClipboardCancelCopy</b> is valid only after a call to <b>XmClipboardStartCopy</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies a widget's window ID that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>item_id</i></dt> 
<dd>Specifies the number assigned to this data item. This number was returned by a previous call to <b>XmClipboardStartCopy</b>.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardFail</b></dt> 
<dd>The function failed because <b>XmClipboardStartCopy</b> was not called or because the data item contains too many formats.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendcopy/">XmClipboardEndCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
