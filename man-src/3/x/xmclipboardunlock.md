---
title: "xmclipboardunlock(3)"
name: "xmclipboardunlock"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardunlock/"
description: "XmClipboardUnlock – A clipboard function that unlocks the clipboard \"XmClipboardUnlock\" \"clipboard functions\" \"XmClipboardUnlock\""
---

<p><b>XmClipboardUnlock</b> – A clipboard function that unlocks the clipboard &quot;XmClipboardUnlock&quot; &quot;clipboard functions&quot; &quot;XmClipboardUnlock&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardUnlock (display, window, remove_all_locks)
        Display * display;
        Window  window;
        Boolean remove_all_locks;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardUnlock</b> unlocks the clipboard, enabling it to be accessed by other applications.</p>
<p>If multiple calls to <b>XmClipboardLock</b> have occurred, the same number of calls to <b>XmClipboardUnlock</b> is necessary to unlock the clipboard, unless <i>remove_all_locks</i> is set to True.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each of the clipboard functions that it calls.</dd> 
<dt><i>remove_all_locks</i></dt> 
<dd>When True, indicates that all nested locks should be removed. When False, indicates that only one level of lock should be removed.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardFail</b></dt> 
<dd>The function failed because the clipboard was not locked or was locked by another application.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardcancelcopy/">XmClipboardCancelCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardcopy/">XmClipboardCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendcopy/">XmClipboardEndCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardendretrieve/">XmClipboardEndRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirecount/">XmClipboardInquireCount</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquireformat/">XmClipboardInquireFormat</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirelength/">XmClipboardInquireLength</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardinquirependingitems/">XmClipboardInquirePendingItems</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardlock/">XmClipboardLock</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardregisterformat/">XmClipboardRegisterFormat</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardretrieve/">XmClipboardRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardstartretrieve/">XmClipboardStartRetrieve</a></b>(3), <b><a href="/docs/linux/man/3-xmclipboardundocopy/">XmClipboardUndoCopy</a></b>(3), and <b><a href="/docs/linux/man/3-xmclipboardwithdrawformat/">XmClipboardWithdrawFormat</a></b>(3).</p>
