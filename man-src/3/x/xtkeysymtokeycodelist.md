---
title: "xtkeysymtokeycodelist(3)"
name: "xtkeysymtokeycodelist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtkeysymtokeycodelist/"
description: "XtGetKeysymTable, XtKeysymToKeycodeList – query keysyms and keycodes"
---

<p>XtGetKeysymTable, XtKeysymToKeycodeList – query keysyms and keycodes</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>KeySym* XtGetKeysymTable(Display* <i>display</i>, KeyCode* <i>min_keycode_return</i>, int *<i>keysyms_per_keycode_return</i>);</p>
<p>void XtKeysymToKeycodeList(Display* <i>display</i>, KeySym <i>keysym</i>, KeyCode** <i>keycodes_return</i>, Cardinal* <i>keycount_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the display whose table is required.</dd> 
<dt><i>min_keycode_return</i></dt> 
<dd>Returns the minimum KeyCode valid for the display.</dd> 
<dt><i>keysyms_per_keycode_return</i></dt> 
<dd>Returns the number of KeySyms stored for each KeyCode.</dd> 
<dt><i>keysym</i></dt> 
<dd>Specifies the KeySym for which to search.</dd> 
<dt><i>keycodes_return</i></dt> 
<dd>Returns a list of KeyCodes that have <i>keysym</i> associated with them, or NULL if <i>keycount_return</i> is 0.</dd> 
<dt><i>keycount_return</i></dt> 
<dd>Returns the number of KeyCodes in the keycode list.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtGetKeysymTable</b> returns a pointer to the Intrinsics' copy of the server's KeyCode-to-KeySym table. This table must not be modified.</p>
<p>The <b>XtKeysymToKeycodeList</b> procedure returns all the KeyCodes that have <i>keysym</i> in their entry for the keyboard mapping table associated with <i>display</i>. The caller should free the storage pointed to by <i>keycodes_return</i> using <b>XtFree</b> when it is no longer useful.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
