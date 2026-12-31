---
title: "xmclipboardwithdrawformat(3)"
name: "xmclipboardwithdrawformat"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardwithdrawformat/"
description: "XmClipboardWithdrawFormat – A clipboard function that indicates that the application no longer wants to supply a data item \"XmClipboardWithdrawFormat\" \"clipboard functions\" \"XmClipboardWithdrawFormat\""
---

<p><b>XmClipboardWithdrawFormat</b> – A clipboard function that indicates that the application no longer wants to supply a data item &quot;XmClipboardWithdrawFormat&quot; &quot;clipboard functions&quot; &quot;XmClipboardWithdrawFormat&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardWithdrawFormat (display, window, data_id)
        Display * display;
        Window  window;
        long    data_id;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardWithdrawFormat</b> indicates that the application no longer supplies a data item to the clipboard that the application had previously passed by name.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each clipboard function it calls.</dd> 
<dt><i>data_id</i></dt> 
<dd>Specifies an identifying number assigned to the data item, that uniquely identifies the data item and the format. This was assigned to the item when it was originally passed by <b>XmClipboardCopy</b>.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3) and <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
