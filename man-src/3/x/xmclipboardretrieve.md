---
title: "xmclipboardretrieve(3)"
name: "xmclipboardretrieve"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardretrieve/"
description: "XmClipboardRetrieve – A clipboard function that retrieves a data item from the clipboard \"XmClipboardRetrieve\" \"clipboard functions\" \"XmClipboardRetrieve\""
---

<p><b>XmClipboardRetrieve</b> – A clipboard function that retrieves a data item from the clipboard &quot;XmClipboardRetrieve&quot; &quot;clipboard functions&quot; &quot;XmClipboardRetrieve&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardRetrieve (display, window, format_name,
        buffer, length, num_bytes, private_id)
        Display * display;
        Window  window;
        char    * format_name;
        XtPointer       buffer;
        unsigned long   length;
        unsigned long   * num_bytes;
        long    * private_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardRetrieve</b> retrieves the current data item from clipboard storage. It returns a warning if the clipboard is locked, if there is no data on the clipboard, or if the data needs to be truncated because the buffer length is too short.</p>
<p>Between a call to <b>XmClipboardStartRetrieve</b> and a call to <b>XmClipboardEndRetrieve</b>, multiple calls to <b>XmClipboardRetrieve</b> with the same format name result in data being incrementally copied from the clipboard until the data in that format has all been copied.</p>
<p>The return value <b>XmClipboardTruncate</b> from calls to <b>XmClipboardRetrieve</b> indicates that more data remains to be copied in the given format. It is recommended that any calls to the <b>Inquire</b> functions that the application needs to make to effect the copy from the clipboard be made between the call to <b>XmClipboardStartRetrieve</b> and the first call to <b>XmClipboardRetrieve</b>. This way, the application does not need to call <b>XmClipboardLock</b> and <b>XmClipboardUnlock</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>format_name</i></dt> 
<dd>Specifies the name of a format in which the data is stored on the clipboard.</dd> 
<dt><i>buffer</i></dt> 
<dd>Specifies the buffer to which the application wants the clipboard to copy the data. The function allocates space to hold the data returned into the buffer. The application is responsible for managing this allocated space. The application can recover this allocated space by calling <b>XtFree</b>.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length of the application buffer.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes of data copied into the application buffer.</dd> 
<dt><i>private_id</i></dt> 
<dd>Specifies the private data stored with the data item by the application that placed the data item on the clipboard. If the application did not store private data with the data item, this argument returns 0 (zero).</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardTruncate</b></dt> 
<dd>The data returned is truncated because the user did not provide a buffer large enough to hold the data.</dd> 
<dt><b>XmClipboardNoData</b></dt> 
<dd>The function could not find data on the clipboard corresponding to the format requested. This could occur because the clipboard is empty; there is data on the clipboard but not in the requested format; or the data in the requested format was passed by name and is no longer available.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardendretrieve/">XmClipboardEndRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardlock/">XmClipboardLock</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartretrieve/">XmClipboardStartRetrieve</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardunlock/">XmClipboardUnlock</a></b>(3).</p>
