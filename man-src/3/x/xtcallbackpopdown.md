---
title: "xtcallbackpopdown(3)"
name: "xtcallbackpopdown"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcallbackpopdown/"
description: "XtPopdown, XtCallbackPopdown – unmap a pop-up"
---

<p>XtPopdown, XtCallbackPopdown – unmap a pop-up</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtPopdown(Widget <i>popup_shell</i>);</p>
<p>void XtCallbackPopdown(Widget <i>w</i>, XtPointer <i>client_data</i>, XtPointer <i>call_data</i>);</p> <h2>ACTIONS</h2>
<p>void XtMenuPopdown(String <i>shell_name</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>call_data</i></dt> 
<dd>Specifies the callback data, which is not used by this procedure.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies a pointer to the <b>XtPopdownID</b> structure.</dd> 
<dt><i>popup_shell</i></dt> 
<dd>Specifies the widget shell to pop down.</dd> 
<dt><i>shell_name</i></dt> 
<dd>Specifies the name of the widget shell to pop down.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtPopdown</b> function performs the following:</p>
<ul> <li>Calls <b>XtCheckSubclass</b> to ensure popup_shell is a subclass of <b>Shell</b>.</li> <li>Checks that popup_shell is currently popped_up; otherwise, it generates an error.</li> <li>Unmaps popup_shell's window.</li> <li>If popup_shell's grab_kind is either <b>XtGrabNonexclusive</b> or <b>XtGrabExclusive</b>, it calls <b>XtRemoveGrab</b>.</li> <li>Sets pop-up shell's popped_up field to <b>False</b>.</li> <li>Calls the callback procedures on the shell's popdown_callback list.</li>
</ul>
<p>The <b>XtCallbackPopdown</b> function casts the client data parameter to an <b>XtPopdownID</b> pointer:</p>
 <pre>typedef struct {
        Widget shell_widget;
        Widget enable_widget;
} XtPopdownIDRec, *XtPopdownID;
</pre> <p>The shell_widget is the pop-up shell to pop down, and the enable_widget is the widget that was used to pop it up.</p>
<p><b>XtCallbackPopdown</b> calls <b>XtPopdown</b> with the specified shell_widget and then calls <b>XtSetSensitive</b> to resensitize the enable_widget.</p>
<p>If a shell name is not given, <b>XtMenuPopdown</b> calls <b>XtPopdown</b> with the widget for which the translation is specified. If a shell_name is specified in the translation table, <b>XtMenuPopdown</b> tries to find the shell by looking up the widget tree starting at the parent of the widget in which it is invoked. If it finds a shell with the specified name in the pop-up children of that parent, it pops down the shell; otherwise, it moves up the parent chain as needed. If <b>XtMenuPopdown</b> gets to the application top-level shell widget and cannot find a matching shell, it generates an error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtcreatepopupshell/">XtCreatePopupShell</a>(3), <a href="/docs/linux/man/3-xtpopup/">XtPopup</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
