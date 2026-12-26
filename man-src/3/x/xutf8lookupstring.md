---
title: "xutf8lookupstring(3)"
name: "xutf8lookupstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8lookupstring/"
description: "XmbLookupString, XwcLookupString, Xutf8LookupString – obtain composed input from an input method"
---

<p>XmbLookupString, XwcLookupString, Xutf8LookupString – obtain composed input from an input method</p> <h2>SYNTAX</h2>
<p>int XmbLookupString(XIC <i>ic</i>, XKeyPressedEvent *<i>event</i>, char *<i>buffer_return</i>, int <i>bytes_buffer</i>, KeySym *<i>keysym_return</i>, Status *<i>status_return</i>);</p>
<p>int XwcLookupString(XIC <i>ic</i>, XKeyPressedEvent *<i>event</i>, wchar_t *<i>buffer_return</i>, int <i>wchars_buffer</i>, KeySym *<i>keysym_return</i>, Status *<i>status_return</i>);</p>
<p>int Xutf8LookupString(XIC <i>ic</i>, XKeyPressedEvent *<i>event</i>, char *<i>buffer_return</i>, int <i>bytes_buffer</i>, KeySym *<i>keysym_return</i>, Status *<i>status_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>buffer_return</i></dt> 
<dd>Returns a multibyte string or wide character string (if any) from the input method.</dd> 
<dt><i>bytes_buffer</i></dt> 
<dd></dd> 
<dt><i>wchars_buffer</i></dt> 
<dd>Specifies space available in the return buffer.</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the key event to be used.</dd> 
<dt><i>ic</i></dt> 
<dd>Specifies the input context.</dd> 
<dt><i>keysym_return</i></dt> 
<dd>Returns the KeySym computed from the event if this argument is not NULL.</dd> 
<dt><i>status_return</i></dt> 
<dd>Returns a value indicating what kind of data is returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbLookupString</b>, <b>XwcLookupString</b> and <b>Xutf8LookupString</b> functions return the string from the input method specified in the buffer_return argument. If no string is returned, the buffer_return argument is unchanged.</p>
<p>The KeySym into which the KeyCode from the event was mapped is returned in the keysym_return argument if it is non-NULL and the status_return argument indicates that a KeySym was returned. If both a string and a KeySym are returned, the KeySym value does not necessarily correspond to the string returned.</p>
<p><b>XmbLookupString</b> and <b>Xutf8LookupString</b> return the length of the string in bytes, and <b>XwcLookupString</b> returns the length of the string in characters. Both <b>XmbLookupString</b> and <b>XwcLookupString</b> return text in the encoding of the locale bound to the input method of the specified input context, and <b>Xutf8LookupString</b> returns text in UTF-8 encoding.</p>
<p>Each string returned by <b>XmbLookupString</b> and <b>XwcLookupString</b> begins in the initial state of the encoding of the locale (if the encoding of the locale is state-dependent).</p>
<p>Note: To ensure proper input processing, it is essential that the client pass only <b>KeyPress</b> events to <b>XmbLookupString</b>, <b>XwcLookupString</b> and <b>Xutf8LookupString</b>. Their behavior when a client passes a <b>KeyRelease</b> event is undefined.</p>
<p>Clients should check the status_return argument before using the other returned values. These three functions each return a value to status_return that indicates what has been returned in the other arguments. The possible values returned are:</p>
<table> <tr> <td>XBufferOverflow</td> <td>The input string to be returned is too large for the supplied buffer_return. The required size (for XmbLookupString , Xutf8LookupString in bytes; for XwcLookupString in characters) is returned as the value of the function, and the contents of buffer_return and keysym_return are not modified. The client should recall the function with the same event and a buffer of adequate size to obtain the string.</td> </tr> <tr> <td>XLookupNone</td> <td>No consistent input has been composed so far. The contents of buffer_return and keysym_return are not modified, and the function returns zero.</td> </tr> <tr> <td>XLookupChars</td> <td>Some input characters have been composed. They are placed in the buffer_return argument, using the encoding described above, and the string length is returned as the value of the function. The content of the keysym_return argument is not modified.</td> </tr> <tr> <td>XLookupKeySym</td> <td>A KeySym has been returned instead of a string and is returned in keysym_return. The content of the buffer_return argument is not modified, and the function returns zero.</td> </tr> <tr> <td>XLookupBoth</td> <td>Both a KeySym and a string are returned; XLookupChars and XLookupKeySym occur simultaneously.</td> </tr>
</table>
<p>It does not make any difference if the input context passed as an argument to <b>XmbLookupString</b>, <b>XwcLookupString</b> and <b>Xutf8LookupString</b> is the one currently in possession of the focus or not. Input may have been composed within an input context before it lost the focus, and that input may be returned on subsequent calls to <b>XmbLookupString</b>, <b>XwcLookupString</b> or <b>Xutf8LookupString</b> even though it does not have any more keyboard focus.</p>
<p>The function <b>Xutf8LookupString</b> is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xlookupkeysym/">XLookupKeysym</a></b>(3), <b><a href="/docs/linux/man/5-compose/">Compose</a></b>(5) <br/> <i>Xlib - C Language X Interface</i></p>
