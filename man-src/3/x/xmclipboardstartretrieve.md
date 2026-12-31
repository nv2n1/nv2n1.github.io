---
title: "xmclipboardstartretrieve(3)"
name: "xmclipboardstartretrieve"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardstartretrieve/"
description: "XmClipboardStartRetrieve – A clipboard function that prepares to retrieve data from the clipboard \"XmClipboardStartRetrieve\" \"clipboard functions\" \"XmClipboardStartRetrieve\""
---

<p><b>XmClipboardStartRetrieve</b> – A clipboard function that prepares to retrieve data from the clipboard &quot;XmClipboardStartRetrieve&quot; &quot;clipboard functions&quot; &quot;XmClipboardStartRetrieve&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardStartRetrieve (display, window, timestamp)
        Display * display;
        Window  window;
        Time    timestamp;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardStartRetrieve</b> tells the clipboard routines that the application is ready to start copying an item from the clipboard. The clipboard is locked by this routine and stays locked until <b>XmClipboardEndRetrieve</b> is called. Between a call to <b>XmClipboardStartRetrieve</b> and a call to <b>XmClipboardEndRetrieve</b>, multiple calls to <b>XmClipboardRetrieve</b> with the same format name result in data being incrementally copied from the clipboard until the data in that format has all been retrieved.</p>
<p>A return value of <b>XmClipboardTruncate</b> from calls to <b>XmClipboardRetrieve</b> indicates that more data remains to be copied in the given format. It is recommended that any calls to the <b>Inquire</b> functions that the application needs to make to complete the copy from the clipboard be made between the call to <b>XmClipboardStartRetrieve</b> and the first call to <b>XmClipboardRetrieve</b>. This way, the application does not need to call <b>XmClipboardLock</b> and <b>XmClipboardUnlock</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Specifies the time of the event that triggered the copy. A valid timestamp must be supplied; it is not sufficient to use <b>CurrentTime</b>.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function is successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardendretrieve/">XmClipboardEndRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirecount/">XmClipboardInquireCount</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquireformat/">XmClipboardInquireFormat</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirelength/">XmClipboardInquireLength</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirependingitems/">XmClipboardInquirePendingItems</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardlock/">XmClipboardLock</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardretrieve/">XmClipboardRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardunlock/">XmClipboardUnlock</a></b>(3).</p>
