---
title: "xtcallbacknonexclusive(3)"
name: "xtcallbacknonexclusive"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcallbacknonexclusive/"
description: "XtPopup, XtPopupSpringLoaded, XtCallbackNone, XtCallbackNonexclusive, XtCallbackExclusive – map a pop-up"
---

<p>XtPopup, XtPopupSpringLoaded, XtCallbackNone, XtCallbackNonexclusive, XtCallbackExclusive – map a pop-up</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtPopup(Widget <i>popup_shell</i>, XtGrabKind <i>grab_kind</i>);</p>
<p>void XtPopupSpringLoaded(Widget <i>popup_shell</i>);</p>
<p>void XtCallbackNone(Widget <i>w</i>, XtPointer <i>client_data</i>, XtPointer <i>call_data</i>);</p>
<p>void XtCallbackNonexclusive(Widget <i>w</i>, XtPointer <i>client_data</i>, XtPointer <i>call_data</i>);</p>
<p>void XtCallbackExclusive(Widget <i>w</i>, XtPointer <i>client_data</i>, XtPointer <i>call_data</i>);</p> <h2>ACTIONS</h2>
<p>void XtMenuPopup(String <i>shell_name</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>call_data</i></dt> 
<dd>Specifies the callback data, which is not used by this procedure.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the pop-up shell.</dd> 
<dt><i>grab_kind</i></dt> 
<dd>Specifies the way in which user events should be constrained.</dd> 
<dt><i>popup_shell</i></dt> 
<dd>Specifies the widget shell.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtPopup</b> function performs the following:</p>
<ul> <li>Calls <b>XtCheckSubclass</b> to ensure popup_shell is a subclass of <b>Shell</b>.</li> <li>Generates an error if the shell's popped_up field is already <b>True</b>.</li> <li>Calls the callback procedures on the shell's popup_callback list.</li> <li>Sets the shell popped_up field to <b>True</b>, the shell spring_loaded field to <b>False</b>, and the shell grab_kind field from grab_kind.</li> <li>If the shell's create_popup_child field is non-NULL, <b>XtPopup</b> calls it with popup_shell as the parameter.</li> <li>If grab_kind is either <b>XtGrabNonexclusive</b> or <b>XtGrabExclusive</b>, it calls:</li>
</ul>
 <pre>XtAddGrab(popup_shell, (grab_kind == XtGrabExclusive), False)</pre> <ul> <li>Calls <b>XtRealizeWidget</b> with popup_shell specified.</li> <li>Calls <b>XMapWindow</b> with popup_shell specified.</li>
</ul>
<p>The <b>XtPopupSpringLoaded</b> function performs exactly as <b>XtPopup</b> except that it sets the shell <i>spring_loaded</i> field to <b>True</b> and always calls <b>XtAddGrab</b> with <i>exclusive</i> <b>True</b> and <i>spring_loaded</i> <b>True</b>.</p>
<p>The <b>XtCallbackNone</b>, <b>XtCallbackNonexclusive</b>, and <b>XtCallbackExclusive</b> functions call <b>XtPopup</b> with the shell specified by the client data argument and grab_kind set as the name specifies. <b>XtCallbackNone</b>, <b>XtCallbackNonexclusive</b>, and <b>XtCallbackExclusive</b> specify <b>XtGrabNone</b>, <b>XtGrabNonexclusive</b>, and <b>XtGrabExclusive</b>, respectively. Each function then sets the widget that executed the callback list to be insensitive by using <b>XtSetSensitive</b>. Using these functions in callbacks is not required. In particular, an application must provide customized code for callbacks that create pop-up shells dynamically or that must do more than desensitizing the button.</p>
<p><b>XtMenuPopup</b> is known to the translation manager, which must perform special actions for spring-loaded pop-ups. Calls to <b>XtMenuPopup</b> in a translation specification are mapped into calls to a nonexported action procedure, and the translation manager fills in parameters based on the event specified on the left-hand side of a translation.</p>
<p>If <b>XtMenuPopup</b> is invoked on <b>ButtonPress</b> (possibly with modifiers), the translation manager pops up the shell with grab_kind set to <b>XtGrabExclusive</b> and spring_loaded set to <b>True</b>. If <b>XtMenuPopup</b> is invoked on <b>EnterWindow</b> (possibly with modifiers), the translation manager pops up the shell with grab_kind set to <b>XtGrabNonexclusive</b> and spring_loaded set to <b>False</b>. Otherwise, the translation manager generates an error. When the widget is popped up, the following actions occur:</p>
<ul> <li>Calls <b>XtCheckSubclass</b> to ensure popup_shell is a subclass of <b>Shell</b>.</li> <li>Generates an error if the shell's popped_up field is already <b>True</b>.</li> <li>Calls the callback procedures on the shell's popup_callback list.</li> <li>Sets the shell popped_up field to <b>True</b> and the shell grab_kind and spring_loaded fields appropriately.</li> <li>If the shell's create_popup_child field is non-NULL, it is called with popup_shell as the parameter.</li> <li>Calls:</li>
</ul>
 <pre>XtAddGrab(popup_shell, (grab_kind == XtGrabExclusive), spring_loaded)</pre> <ul> <li>Calls <b>XtRealizeWidget</b> with popup_shell specified.</li> <li>Calls <b>XMapWindow</b> with popup_shell specified.</li>
</ul>
<p>(Note that these actions are the same as those for <b>XtPopup</b>.) <b>XtMenuPopup</b> tries to find the shell by searching the widget tree starting at the parent of the widget in which it is invoked. If it finds a shell with the specified name in the pop-up children of that parent, it pops up the shell with the appropriate parameters. Otherwise, it moves up the parent chain as needed. If <b>XtMenuPopup</b> gets to the application widget and cannot find a matching shell, it generates an error.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtcreatepopupshell/">XtCreatePopupShell</a>(3), <a href="/docs/linux/man/3-xtpopdown/">XtPopdown</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
