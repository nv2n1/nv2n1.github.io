---
title: "xmclipboardcopy(3)"
name: "xmclipboardcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardcopy/"
description: "XmClipboardCopy – A clipboard function that copies a data item to temporary storage for later copying to clipboard \"XmClipboardCopy\" \"clipboard functions\" \"XmClipboardCopy\""
---

<p><b>XmClipboardCopy</b> – A clipboard function that copies a data item to temporary storage for later copying to clipboard &quot;XmClipboardCopy&quot; &quot;clipboard functions&quot; &quot;XmClipboardCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardCopy (display, window, item_id, format_name,
        buffer, length, private_id, data_id)
        Display * display;
        Window  window;
        long    item_id;
        char    * format_name;
        XtPointer       buffer;
        unsigned long   length;
        long    private_id;
        long    * data_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardCopy</b> copies a data item to temporary storage. The data item is moved from temporary storage to the clipboard data structure when a call to <b>XmClipboardEndCopy</b> is made. Additional calls to <b>XmClipboardCopy</b> before a call to <b>XmClipboardEndCopy</b> add additional data item formats to the same data item or append data to an existing format. Formats are described in the <i>Inter-Client Communication Conventions Manual</i> (ICCCM) as targets.</p>
<p><b>NOTE:</b> Do not call <b>XmClipboardCopy</b> before a call to <b>XmClipboardStartCopy</b> has been made. The latter function allocates temporary storage required by <b>XmClipboardCopy</b>.</p>
<p>If the <i>buffer</i> argument is NULL, the data is considered to be passed by name. When data that has been passed by name is later requested by another application, the application that owns the data receives a callback with a request for the data. The application that owns the data must then transfer the data to the clipboard with the <b>XmClipboardCopyByName</b> function. When a data item that was passed by name is deleted from the clipboard, the application that owns the data receives a callback stating that the data is no longer needed.</p>
<p>For information on the callback function, see the callback argument description for <b>XmClipboardStartCopy</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>item_id</i></dt> 
<dd>Specifies the number assigned to this data item. This number was returned by a previous call to <b>XmClipboardStartCopy</b>.</dd> 
<dt><i>format_name</i></dt> 
<dd>Specifies the name of the format in which the data item is stored on the clipboard. The format was known as target in the ICCCM.</dd> 
<dt><i>buffer</i></dt> 
<dd>Specifies the buffer from which the clipboard copies the data.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length, in bytes, of the data being copied to the clipboard.</dd> 
<dt><i>private_id</i></dt> 
<dd>Specifies the private data that the application wants to store with the data item.</dd> 
<dt><i>data_id</i></dt> 
<dd>Specifies an identifying number assigned to the data item that uniquely identifies the data item and the format. This argument is required only for data that is passed by name.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardFail</b></dt> 
<dd>The function failed because <b>XmClipboardStartCopy</b> was not called or because the data item contains too many formats.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcopybyname/">XmClipboardCopyByName</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendcopy/">XmClipboardEndCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
