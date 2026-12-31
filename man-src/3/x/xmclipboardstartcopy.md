---
title: "xmclipboardstartcopy(3)"
name: "xmclipboardstartcopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardstartcopy/"
description: "XmClipboardStartCopy – A clipboard function that sets up a storage and data structure \"XmClipboardStartCopy\" \"clipboard functions\" \"XmClipboardStartCopy\""
---

<p><b>XmClipboardStartCopy</b> – A clipboard function that sets up a storage and data structure &quot;XmClipboardStartCopy&quot; &quot;clipboard functions&quot; &quot;XmClipboardStartCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardStartCopy (display, window, clip_label,
        timestamp, widget, callback, item_id)
        Display * display;
        Window  window;
        XmString        clip_label;
        Time    timestamp;
        Widget  widget;
        XmCutPasteProc  callback;
        long    * item_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardStartCopy</b> sets up storage and data structures to receive clipboard data. An application calls this function during a cut or copy operation. The data item that these structures receive then becomes the next data item in the clipboard.</p>
<p>Copying a large piece of data to the clipboard can take a long time. It is possible that, once the data is copied, no application will ever request that data. The Motif Toolkit provides a mechanism so that an application does not need to actually pass data to the clipboard until the data has been requested by some application.</p>
<p>Instead, the application passes format and length information in <b>XmClipboardCopy</b> to the clipboard functions, along with a widget ID and a callback function address that is passed in <b>XmClipboardStartCopy</b>. The widget ID is necessary for communications between the clipboard functions in the application that owns the data and the clipboard functions in the application that requests the data.</p>
<p>The callback functions are responsible for copying the actual data to the clipboard through <b>XmClipboardCopyByName</b>. The callback function is also called if the data item is removed from the clipboard and the actual data is no longer needed.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>clip_label</i></dt> 
<dd>Specifies the label to be associated with the data item. This argument is used to identify the data item, as in a clipboard viewer. An example of a label is the name of the application that places the data in the clipboard.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Specifies the time of the event that triggered the copy. A valid timestamp must be supplied; it is not sufficient to use <b>CurrentTime</b>.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget that receives messages requesting data previously passed by name. This argument must be present in order to pass data by name. Any valid widget ID in your application can be used for this purpose and all the message handling is taken care of by the cut and paste functions.</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the address of the callback function that is called when the clipboard needs data that was originally passed by name. This is also the callback to receive the <i>delete</i> message for items that were originally passed by name. This argument must be present in order to pass data by name.</dd> 
<dt><i>item_id</i></dt> 
<dd>Specifies the number assigned to this data item. The application uses this number in calls to <b>XmClipboardCopy</b>, <b>XmClipboardEndCopy</b>, and <b>XmClipboardCancelCopy</b>.</dd>
</dl>
<p>For more information on passing data by name, see <b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3) and <b><a href="/docs/linux/man/3-xmclipboardcopybyname/">XmClipboardCopyByName</a></b>(3).</p>
<p>The <i>widget</i> and <i>callback</i> arguments must be present in order to pass data by name. The callback format is as follows:</p>

<pre>void (*<i>callback)</i> (<i>widget, data_id, private, reason</i>)
        Widget  <i>widget</i>;
        long    *<i>data_id</i>;
        long    *<i>private</i>;
        int     *<i>reason</i>;
<b></b>(<b>void</b>)</pre>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget passed to this function.</dd> 
<dt><i>data_id</i></dt> 
<dd>Specifies the identifying number returned by <b>XmClipboardCopy</b>, which identifies the pass-by-name data.</dd> 
<dt><i>private</i></dt> 
<dd>Specifies the private information passed to <b>XmClipboardCopy</b>.</dd> 
<dt><i>reason</i></dt> 
<dd>Specifies the reason. <b>XmCR_CLIPBOARD_DATA_DELETE</b> or <b>XmCR_CLIPBOARD_DATA_REQUEST</b> are the possible values.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcancelcopy/">XmClipboardCancelCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardcopybyname/">XmClipboardCopyByName</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendcopy/">XmClipboardEndCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendretrieve/">XmClipboardEndRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirecount/">XmClipboardInquireCount</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquireformat/">XmClipboardInquireFormat</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirelength/">XmClipboardInquireLength</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirependingitems/">XmClipboardInquirePendingItems</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardlock/">XmClipboardLock</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardregisterformat/">XmClipboardRegisterFormat</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardretrieve/">XmClipboardRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartretrieve/">XmClipboardStartRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardundocopy/">XmClipboardUndoCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardunlock/">XmClipboardUnlock</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardwithdrawformat/">XmClipboardWithdrawFormat</a></b>(3).</p>
