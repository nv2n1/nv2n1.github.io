---
title: "xmclipboardcopybyname(3)"
name: "xmclipboardcopybyname"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardcopybyname/"
description: "XmClipboardCopyByName – A clipboard function that copies a data item passed by name \"XmClipboardCopyByName\" \"clipboard functions\" \"XmClipboardCopyByName\""
---

<p><b>XmClipboardCopyByName</b> – A clipboard function that copies a data item passed by name &quot;XmClipboardCopyByName&quot; &quot;clipboard functions&quot; &quot;XmClipboardCopyByName&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardCopyByName (display, window, data_id,
        buffer, length, private_id)
        Display * display;
        Window  window;
        long    data_id;
        XtPointer       buffer;
        unsigned long   length;
        long    private_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardCopyByName</b> copies the actual data for a data item that was previously passed by name to the clipboard. Data is considered to be passed by name when a call to <b>XmClipboardCopy</b> is made with a NULL buffer parameter. Additional calls to this function append new data to the existing data.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each clipboard function it calls.</dd> 
<dt><i>data_id</i></dt> 
<dd>Specifies an identifying number assigned to the data item that uniquely identifies the data item and the format. This number was assigned by <b>XmClipboardCopy</b> to the data item.</dd> 
<dt><i>buffer</i></dt> 
<dd>Specifies the buffer from which the clipboard copies the data.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the number of bytes in the data item.</dd> 
<dt><i>private_id</i></dt> 
<dd>Specifies the private data that the application wants to store with the data item.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardlock/">XmClipboardLock</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardunlock/">XmClipboardUnlock</a></b>(3).</p>
