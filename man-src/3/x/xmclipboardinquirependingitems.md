---
title: "xmclipboardinquirependingitems(3)"
name: "xmclipboardinquirependingitems"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardinquirependingitems/"
description: "XmClipboardInquirePendingItems – A clipboard function that returns a list of data ID/private ID pairs \"XmClipboardInquirePending\\%Items\" \"clipboard functions\" \"XmClipboardInquirePending\\%Items\""
---

<p><b>XmClipboardInquirePendingItems</b> – A clipboard function that returns a list of data ID/private ID pairs &quot;XmClipboardInquirePending\%Items&quot; &quot;clipboard functions&quot; &quot;XmClipboardInquirePending\%Items&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardInquirePendingItems (display, window, format_name, item_list, count)
        Display * display;
        Window  window;
        char    * format_name;
        XmClipboardPendingList  * item_list;
        unsigned long   * count;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardInquirePendingItems</b> returns a list of data ID/private ID pairs for the specified format name. A data item is considered pending if the application originally passed it by name, the application has not yet copied the data, and the item has not been deleted from the clipboard. The application is responsible for freeing the memory provided by this function to store the list. To free the memory, call <b>XtFree</b>.</p>
<p>This function is used by an application when exiting, to determine if the data that is passed by name should be sent to the clipboard.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>format_name</i></dt> 
<dd>Specifies a string that contains the name of the format for which the list of data ID/private ID pairs is to be obtained.</dd> 
<dt><i>item_list</i></dt> 
<dd>Specifies the address of the array of data ID/private ID pairs for the specified format name. This argument is a type <b>XmClipboardPendingList</b>. The application is responsible for freeing the memory provided by this function for storing the list.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of items returned in the list. If there is no data for the specified format name, or if there is no item on the clipboard, this argument equals 0 (zero).</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
