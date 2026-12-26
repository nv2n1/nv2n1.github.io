---
title: "xrefreshkeyboardmapping(3)"
name: "xrefreshkeyboardmapping"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrefreshkeyboardmapping/"
description: "XLookupKeysym, XRefreshKeyboardMapping, XLookupString, XRebindKeysym – handle keyboard input events in Latin-1"
---

<p>XLookupKeysym, XRefreshKeyboardMapping, XLookupString, XRebindKeysym – handle keyboard input events in Latin-1</p> <h2>SYNTAX</h2>
<p>KeySym XLookupKeysym(XKeyEvent *<i>key_event</i>, int <i>index</i>);</p>
<p>int XRefreshKeyboardMapping(XMappingEvent *<i>event_map</i>);</p>
<p>int XLookupString(XKeyEvent *<i>event_struct</i>, char *<i>buffer_return</i>, int <i>bytes_buffer</i>, KeySym *<i>keysym_return</i>, XComposeStatus *<i>status_in_out</i>);</p>
<p>int XRebindKeysym(Display *<i>display</i>, KeySym <i>keysym</i>, KeySym <i>list</i>[], int <i>mod_count</i>, _Xconst unsigned char *<i>string</i>, int <i>num_bytes</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>buffer_return</i></dt> 
<dd>Returns the translated characters.</dd> 
<dt><i>bytes_buffer</i></dt> 
<dd>Specifies the length of the buffer. No more than bytes_buffer of translation are returned.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes in the string argument.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>event_map</i></dt> 
<dd>Specifies the mapping event that is to be used.</dd> 
<dt><i>event_struct</i></dt> 
<dd>Specifies the key event structure to be used. You can pass <b>XKeyPressedEvent</b> or <b>XKeyReleasedEvent</b>.</dd> 
<dt><i>index</i></dt> 
<dd>Specifies the index into the KeySyms list for the event's KeyCode.</dd> 
<dt><i>key_event</i></dt> 
<dd>Specifies the <b>KeyPress</b> or <b>KeyRelease</b> event.</dd> 
<dt><i>keysym</i></dt> 
<dd>Specifies the KeySym that is to be returned.</dd> 
<dt><i>keysym_return</i></dt> 
<dd>Returns the KeySym computed from the event if this argument is not NULL.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the KeySyms to be used as modifiers.</dd> 
<dt><i>mod_count</i></dt> 
<dd>Specifies the number of modifiers in the modifier list.</dd> 
<dt><i>status_in_out</i></dt> 
<dd>Specifies or returns the <b>XComposeStatus</b> structure or NULL.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string that is copied and will be returned by <b>XLookupString</b>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XLookupKeysym</b> function uses a given keyboard event and the index you specified to return the KeySym from the list that corresponds to the KeyCode member in the <b>XKeyPressedEvent</b> or <b>XKeyReleasedEvent</b> structure. If no KeySym is defined for the KeyCode of the event, <b>XLookupKeysym</b> returns <b>NoSymbol</b>.</p>
<p>The <b>XRefreshKeyboardMapping</b> function refreshes the stored modifier and keymap information. You usually call this function when a <b>MappingNotify</b> event with a request member of <b>MappingKeyboard</b> or <b>MappingModifier</b> occurs. The result is to update Xlib's knowledge of the keyboard.</p>
<p>The <b>XLookupString</b> function translates a key event to a KeySym and a string. The KeySym is obtained by using the standard interpretation of the <b>Shift</b>, <b>Lock</b>, group, and numlock modifiers as defined in the X Protocol specification. If the KeySym has been rebound (see <b>XRebindKeysym</b>), the bound string will be stored in the buffer. Otherwise, the KeySym is mapped, if possible, to an ISO Latin-1 character or (if the Control modifier is on) to an ASCII control character, and that character is stored in the buffer. <b>XLookupString</b> returns the number of characters that are stored in the buffer.</p>
<p>If present (non-NULL), the <b>XComposeStatus</b> structure records the state, which is private to Xlib, that needs preservation across calls to <b>XLookupString</b> to implement compose processing. The creation of <b>XComposeStatus</b> structures is implementation-dependent; a portable program must pass NULL for this argument.</p>
<p>The <b>XRebindKeysym</b> function can be used to rebind the meaning of a KeySym for the client. It does not redefine any key in the X server but merely provides an easy way for long strings to be attached to keys. <b>XLookupString</b> returns this string when the appropriate set of modifier keys are pressed and when the KeySym would have been used for the translation. No text conversions are performed; the client is responsible for supplying appropriately encoded strings. Note that you can rebind a KeySym that may not exist.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xbuttonevent/">XButtonEvent</a></b>(3), <b><a href="/docs/linux/man/3-xmapevent/">XMapEvent</a></b>(3), <b><a href="/docs/linux/man/3-xstringtokeysym/">XStringToKeysym</a></b>(3), <b><a href="/docs/linux/man/3-xkblookupkeysym/">XkbLookupKeySym</a></b>(3), <b><a href="/docs/linux/man/3-xkbrefreshkeyboardmapping/">XkbRefreshKeyboardMapping</a></b>(3), <b><a href="/docs/linux/man/3-xmblookupstring/">XmbLookupString</a></b>(3), <b><a href="/docs/linux/man/3-xwclookupstring/">XwcLookupString</a></b>(3), <b><a href="/docs/linux/man/3-xutf8lookupstring/">Xutf8LookupString</a></b>(3), <b><a href="/docs/linux/man/5-compose/">Compose</a></b>(5) <br/> <i>Xlib - C Language X Interface</i></p>
