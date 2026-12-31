---
title: "xmimsetvalues(3)"
name: "xmimsetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimsetvalues/"
description: "XmImSetValues – An input manager function that updates attributes of an input context \"XmImSetValues\" \"input manager functions\" \"XmImSetValues\""
---

<p><b>XmImSetValues</b> – An input manager function that updates attributes of an input context &quot;XmImSetValues&quot; &quot;input manager functions&quot; &quot;XmImSetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
void XmImSetValues(
Widget widget,
ArgList arglist,
Cardinal argcount,
);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImSetValues</b> updates attributes of the input context associated with the specified widget. The <i>arglist</i> argument is a list of attribute/value pairs for the input context. This function passes the attributes and values to <b>XICSetValues</b>. The initial call to this routine should pass in all of the input context attributes. Thereafter, the application programmer calls <b>XmImSetValues</b>, for an XIC, only if a value has changed.</p>
<p>If the previous parameters for the widget's XIC do not allow the previously registered XIC to be reused, that XIC will be unregistered, and a new one will be created and registered with the widget. Note that sharing of data is preserved.</p>
<p>Note that the Text and TextField widgets call the <b>XmImSetValues</b> function when they receive focus. Therefore, further calls to the <b>XmImSetValues</b> function for these widgets are unnecessary.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered with the input manager</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the list of attribute/value pairs to be passed to <b>XICSetValues</b>; the following attributes are accepted: <b>XmNpreeditStartCallback</b> <b>XmNpreeditDoneCallback</b> <b>XmNpreeditDrawCallback</b> and <b>XmNpreeditCaretCallback</b>. These attributes accept an accompanying value of type pointer to structure of type <b>XIMCallback</b>.</dd> 
 
<dd>These callbacks are used only when the <b>XmNpreeditType</b> resource of the relevant <b>VendorShell</b> has the &quot;onthespot&quot; value, and that the XIM supports <b>XIMPreeditCallbacks</b> input style. These values are ignored if the condition is not met.</dd> 
 
<dd>For each of these callbacks, if the callback value is not set by this function, no action will be taken when the Input Method tries to call this callback. Refer to the &quot;Xlib - C Language X Interface, X Version 11, Release 6,&quot; Chapter 13 for the detail of these callbacks.</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/values pairs in the argument list (<i>arglist)</i></dd>
</dl>
<p>Resources that can be set for the input context include:</p>
<dl> 
<dt><b>XmNbackground</b></dt> 
<dd>Specifies the pixel value for the background color.</dd> 
<dt><b>XmNbackgroundPixmap</b></dt> 
<dd>Specifies a pixmap for tiling the background.</dd> 
<dt><b>XmNfontList</b></dt> 
<dd>Specifies the font list used by the widget. The input method uses the first occurrence of a font set tagged with <b>XmFONTLIST_DEFAULT_TAG</b>. If no such instance is found, the first font set in the font list is used. If the font list does not contain a font set, a value is not passed to <b>XICSetValues</b>.</dd> 
<dt><b>XmNforeground</b></dt> 
<dd>Specifies the pixel value for the foreground color.</dd> 
<dt><b>XmNlineSpace</b></dt> 
<dd>Specifies the line spacing used in the pre-edit window.</dd> 
<dt><b>XmNrenderTable</b></dt> 
<dd>Specifies the render table used by the widget.</dd> 
<dt><b>XmNspotLocation</b></dt> 
<dd>Specifies the <i>x</i> and <i>y</i> coordinates of the position where text will be inserted in the widget handling input, whose input method style is <b>&quot;OverTheSpot&quot;</b>. The <i>y</i> coordinate is the position of the baseline used by the current text line.</dd>
</dl>
<p>The caller may also pass any other vendor-defined resources to this function. For additional information on the internationalization interface, see the Xlib documentation.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimsetfocusvalues/">XmImSetFocusValues</a></b>(3), <b><a href="/docs/linux/man/3-xmimvasetfocusvalues/">XmImVaSetFocusValues</a></b>(3), and <b><a href="/docs/linux/man/3-xmimvasetvalues/">XmImVaSetValues</a></b>(3).</p>
