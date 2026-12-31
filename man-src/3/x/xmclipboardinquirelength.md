---
title: "xmclipboardinquirelength(3)"
name: "xmclipboardinquirelength"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardinquirelength/"
description: "XmClipboardInquireLength – A clipboard function that returns the length of the stored data \"XmClipboardInquireLength\" \"clipboard functions\" \"XmClipboardInquireLength\""
---

<p><b>XmClipboardInquireLength</b> – A clipboard function that returns the length of the stored data &quot;XmClipboardInquireLength&quot; &quot;clipboard functions&quot; &quot;XmClipboardInquireLength&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardInquireLength (display, window, format_name, length)
        Display * display;
        Window  window;
        char    * format_name;
        unsigned long   * length;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardInquireLength</b> returns the length of the data stored under a specified format name for the clipboard data item. If no data is found for the specified format, or if there is no item on the clipboard, this function returns a value of 0 (zero) in the <i>length</i> argument.</p>
<p>Any format passed by name is assumed to have <i>length</i> passed in a call to <b>XmClipboardCopy</b>, even though the data has not yet been transferred to the clipboard in that format.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>format_name</i></dt> 
<dd>Specifies the name of the format for the data item.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the length of the next data item in the specified format. This argument equals 0 (zero) if no data is found for the specified format, or if there is no item on the clipboard.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd> 
<dt><b>XmClipboardNoData</b></dt> 
<dd>The function could not find data on the clipboard corresponding to the format requested. This could occur because the clipboard is empty; there is data on the clipboard, but not in the requested format; or the data in the requested format was passed by name and is no longer available.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3) and <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
