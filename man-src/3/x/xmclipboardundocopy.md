---
title: "xmclipboardundocopy(3)"
name: "xmclipboardundocopy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmclipboardundocopy/"
description: "XmClipboardUndoCopy – A clipboard function that deletes the last item placed on the clipboard \"XmClipboardUndoCopy\" \"clipboard functions\" \"XmClipboardUndoCopy\""
---

<p><b>XmClipboardUndoCopy</b> – A clipboard function that deletes the last item placed on the clipboard &quot;XmClipboardUndoCopy&quot; &quot;clipboard functions&quot; &quot;XmClipboardUndoCopy&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/CutPaste.h&gt;
int XmClipboardUndoCopy (display, window)
        Display * display;
        Window  window;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmClipboardUndoCopy</b> deletes the last item placed on the clipboard if the item was placed there by an application with the passed <i>display</i> and <i>window</i> arguments. Any data item deleted from the clipboard by the original call to <b>XmClipboardCopy</b> is restored. If the <i>display</i> or <i>window</i> IDs do not match the last copied item, no action is taken, and this function has no effect.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies a pointer to the <b>Display</b> structure that was returned in a previous call to <b>XOpenDisplay</b> or <b>XtDisplay</b>.</dd> 
<dt><i>window</i></dt> 
<dd>Specifies the window ID of a widget that relates the application window to the clipboard. The widget's window ID can be obtained through <b>XtWindow</b>. The same application instance should pass the same window ID to each clipboard function it calls.</dd>
</dl> <h2>RETURN</h2>
<dl> 
<dt><b>XmClipboardSuccess</b></dt> 
<dd>The function was successful.</dd> 
<dt><b>XmClipboardLocked</b></dt> 
<dd>The function failed because the clipboard was locked by another application. The application can continue to call the function again with the same parameters until the lock goes away. This gives the application the opportunity to ask if the user wants to keep trying or to give up on the operation.</dd>
</dl> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmclipboardlock/">XmClipboardLock</a></b>(3) and <b><a href="/docs/linux/man/3-xmclipboardstartcopy/">XmClipboardStartCopy</a></b>(3).</p>
