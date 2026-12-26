---
title: "xkeycodetokeysym(3)"
name: "xkeycodetokeysym"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkeycodetokeysym/"
description: "XStringToKeysym, XKeysymToString, XKeycodeToKeysym, XKeysymToKeycode, XConvertCase – convert keysyms"
---

<p>XStringToKeysym, XKeysymToString, XKeycodeToKeysym, XKeysymToKeycode, XConvertCase – convert keysyms</p> <h2>SYNTAX</h2>
<p>KeySym XStringToKeysym(_Xconst char *<i>string</i>);</p>
<p>char *XKeysymToString(KeySym <i>keysym</i>);</p>
<p>KeySym XKeycodeToKeysym(Display *<i>display</i>, KeyCode <i>keycode</i>, int <i>index</i>);</p>
<p>KeyCode XKeysymToKeycode(Display *<i>display</i>, KeySym <i>keysym</i>);</p>
<p>void XConvertCase(KeySym <i>keysym</i>, KeySym *<i>lower_return</i>, KeySym *<i>upper_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the element of KeyCode vector.</dd> 
<dt><i>keycode</i></dt> 
<dd>Specifies the KeyCode.</dd> 
<dt><i>keysym</i></dt> 
<dd>Specifies the KeySym that is to be searched for or converted.</dd> 
<dt><i>lower_return</i></dt> 
<dd>Returns the lowercase form of keysym, or keysym.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the name of the KeySym that is to be converted.</dd> 
<dt><i>upper_return</i></dt> 
<dd>Returns the uppercase form of keysym, or keysym.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Standard KeySym names are obtained from <b>X11/keysymdef.h</b> by removing the XK_ prefix from each name. KeySyms that are not part of the Xlib standard also may be obtained with this function. The set of KeySyms that are available in this manner and the mechanisms by which Xlib obtains them is implementation-dependent.</p>
<p>If the KeySym name is not in the Host Portable Character Encoding, the result is implementation-dependent. If the specified string does not match a valid KeySym, <b>XStringToKeysym</b> returns <b>NoSymbol</b>.</p>
<p>The returned string is in a static area and must not be modified. The returned string is in the Host Portable Character Encoding. If the specified KeySym is not defined, <b>XKeysymToString</b> returns a NULL.</p>
<p>The <b>XKeycodeToKeysym</b> function uses internal Xlib tables and returns the KeySym defined for the specified KeyCode and the element of the KeyCode vector. If no symbol is defined, <b>XKeycodeToKeysym</b> returns <b>NoSymbol</b>. <b>XKeycodeToKeysym</b> predates the XKB extension. If you want to lookup a KeySym while using XKB you have to use <b>XkbKeycodeToKeysym</b>.</p>
<p>If the specified KeySym is not defined for any KeyCode, <b>XKeysymToKeycode</b> returns zero.</p>
<p>The <b>XConvertCase</b> function returns the uppercase and lowercase forms of the specified Keysym, if the KeySym is subject to case conversion; otherwise, the specified KeySym is returned to both lower_return and upper_return. Support for conversion of other than Latin and Cyrillic KeySyms is implementation-dependent.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbkeycodetokeysym/">XkbKeycodeToKeysym</a></b>(3), <b><a href="/docs/linux/man/3-xlookupkeysym/">XLookupKeysym</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
