---
title: "xmclipboardinquirecount(3)"
name: "xmclipboardinquirecount"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardinquirecount/"
description: "XmClipboardInquireCount – A clipboard function that returns the number of data item formats \"XmClipboardInquireCount\" \"clipboard functions\" \"XmClipboardInquireCount\""
---

<p><b>XmClipboardInquireCount</b> – A clipboard function that returns the number of data item formats &quot;XmClipboardInquireCount&quot; &quot;clipboard functions&quot; &quot;XmClipboardInquireCount&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardInquireCount (display, window, count,
        max_format_name_length)
        Display * display;
        Window  window;
        int     * count;
        unsigned long   * max_format_name_length;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardInquireCount</b> returns the number of data item formats available for the data item in the clipboard. This function also returns the maximum name-length for all formats in which the data item is stored.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>count</i></dt> 
<dd>Returns the number of data item formats available for the data item in the clipboard. If no formats are available, this argument equals 0 (zero). The count includes the formats that were passed by name.</dd> 
<dt><i>max_format_name_length</i></dt> 
<dd>Specifies the maximum length of all format names for the data item in the clipboard.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardNoData</b></dt> 
<dd>The function could not find data on the clipboard corresponding to the format requested. This could occur because the clipboard is empty; there is data on the clipboard, but not in the requested format; or the data in the requested format was passed by name and is no longer available.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
