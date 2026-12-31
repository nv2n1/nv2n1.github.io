---
title: "xmclipboardendretrieve(3)"
name: "xmclipboardendretrieve"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardendretrieve/"
description: "XmClipboardEndRetrieve – A clipboard function that completes retrieval of data from the clipboard \"XmClipboardEndRetrieve\" \"clipboard functions\" \"XmClipboardEndRetrieve\""
---

<p><b>XmClipboardEndRetrieve</b> – A clipboard function that completes retrieval of data from the clipboard &quot;XmClipboardEndRetrieve&quot; &quot;clipboard functions&quot; &quot;XmClipboardEndRetrieve&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardEndRetrieve (display, window)
        Display * display;
        Window  window;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardEndRetrieve</b> suspends copying data incrementally from the clipboard. It tells the clipboard routines that the application is through copying an item from the clipboard. Until this function is called, data items can be retrieved incrementally from the clipboard with <b>XmClipboardRetrieve</b>. The act of copying data is started with the <b>XmClipboardStartRetrieve</b> function.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained with <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardretrieve/">XmClipboardRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardstartretrieve/">XmClipboardStartRetrieve</a></b>(3).</p>
