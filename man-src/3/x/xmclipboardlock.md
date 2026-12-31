---
title: "xmclipboardlock(3)"
name: "xmclipboardlock"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardlock/"
description: "XmClipboardLock – A clipboard function that locks the clipboard \"XmClipboardLock\" \"clipboard functions\" \"XmClipboardLock\""
---

<p><b>XmClipboardLock</b> – A clipboard function that locks the clipboard &quot;XmClipboardLock&quot; &quot;clipboard functions&quot; &quot;XmClipboardLock&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardLock (display, window)
        Display * display;
        Window  window;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardLock</b> locks the clipboard from access by another application until <b>XmClipboardUnlock</b> is called. All clipboard functions lock and unlock the clipboard to prevent simultaneous access. This function allows the application to keep the clipboard data from changing between calls to <b>Inquire</b> and other clipboard functions. The application does not need to lock the clipboard between calls to <b>XmClipboardStartCopy</b> and <b>XmClipboardEndCopy</b> or to <b>XmClipboardStartRetrieve</b> and <b>XmClipboardEndRetrieve</b>.</p>
<p>If the clipboard is already locked by another application, <b>XmClipboardLock</b> returns an error status. Multiple calls to this function by the same application increase the lock level.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardendcopy/">XmClipboardEndCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendretrieve/">XmClipboardEndRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartretrieve/">XmClipboardStartRetrieve</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardunlock/">XmClipboardUnlock</a></b>(3).</p>
