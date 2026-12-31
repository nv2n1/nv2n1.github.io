---
title: "xmclipboardinquireformat(3)"
name: "xmclipboardinquireformat"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardinquireformat/"
description: "XmClipboardInquireFormat – A clipboard function that returns a specified format name \"XmClipboardInquireFormat\" \"clipboard functions\" \"XmClipboardInquireFormat\""
---

<p><b>XmClipboardInquireFormat</b> – A clipboard function that returns a specified format name &quot;XmClipboardInquireFormat&quot; &quot;clipboard functions&quot; &quot;XmClipboardInquireFormat&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardInquireFormat (display, window, index, format_name_buf,
        buffer_len, copied_len)
        Display * display;
        Window  window;
        int     index;
        XtPointer       format_name_buf;
        unsigned long   buffer_len;
        unsigned long   * copied_len;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardInquireFormat</b> returns a specified format name for the data item in the clipboard. If the name must be truncated, the function returns a warning status.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies which of the ordered format names to obtain. If this index is greater than the number of formats for the data item, this function returns a 0 (zero) in the <i>copied_len</i> argument.</dd> 
<dt><i>format_name_buf</i></dt> 
<dd>Specifies the buffer that receives the format name.</dd> 
<dt><i>buffer_len</i></dt> 
<dd>Specifies the number of bytes in the format name buffer.</dd> 
<dt><i>copied_len</i></dt> 
<dd>Specifies the number of bytes in the data item copied to the buffer. If this argument equals 0 (zero), there is no <i>n</i>th format for the data item.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardTruncate</b></dt> 
<dd>The data returned is truncated because the user did not provide a buffer large enough to hold the data.</dd> 
<dt><b>XmClipboardNoData</b></dt> 
<dd>The function could not find data on the clipboard corresponding to the format requested. This could occur because the clipboard is empty; there is data on the clipboard, but not in the requested format; or the data in the requested format was passed by name and is no longer available.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
