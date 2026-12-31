---
title: "xmimmblookupstring(3)"
name: "xmimmblookupstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmimmblookupstring/"
description: "XmImMbLookupString – An input manager function that retrieves a composed string from an input method \"XmImMbLookupString\" \"input manager functions\" \"XmImMbLookupString\""
---

<p><b>XmImMbLookupString</b> – An input manager function that retrieves a composed string from an input method &quot;XmImMbLookupString&quot; &quot;input manager functions&quot; &quot;XmImMbLookupString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XmIm.h&gt;
int XmImMbLookupString(
Widget widget,
XKeyPressedEvent *event,
char *buffer_return,
int bytes_buffer,
KeySym *keysym_return,
int *status_return);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmImMbLookupString</b> returns a string composed in the locale associated with the widget's input method and a KeySym that is currently mapped to the keycode in a KeyPress event. The KeySym is obtained by using the standard interpretation of Shift, Lock and Group modifiers as defined in the X Protocol specification.</p>
<p>An XIM will be created, but an XIC will not be created. One of the functions, <b>XmImSetValues</b>, <b>XmImVaSetValues</b>, or <b>XmImGetXIC</b>, needs to be called to create an XIC.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget registered with the input manager</dd> 
<dt><i>event</i></dt> 
<dd>Specifies the key press event</dd> 
<dt><i>buffer_return</i></dt> 
<dd>Specifies the buffer in which the string is returned</dd> 
<dt><i>bytes_buffer</i></dt> 
<dd>Specifies the size of the buffer in bytes</dd> 
<dt><i>keysym_return</i></dt> 
<dd>Specifies a pointer to the KeySym returned if one exists</dd> 
<dt><i>status_return</i></dt> 
<dd>Specifies the status values returned by the function. These status values are the same as those for the <b>XmbLookupString</b> function. The possible status values are:</dd>
</dl> <dl> 
<dt><b>XBufferOverflow</b></dt> 
<dd>The size of the buffer was insufficient to handle the returned string. The contents of <i>buffer_return</i> and <i>keysym_return</i> are not modified. The required buffer size is returned as a value of the function. The client should repeat the call with a larger buffer size to receive the string.</dd> 
<dt><b>XLookupNone</b></dt> 
<dd>No consistent input was composed. The contents of <i>buffer_return</i> and <i>keysym_return</i> are not modified and the function returns a value of 0.</dd> 
<dt><b>XLookupChars</b></dt> 
<dd>Some input characters were composed and returned in <i>buffer_return</i>. The content of <i>keysym_return</i> is not modified. The function returns the length of the string in bytes.</dd> 
<dt><b>XLookupKeysym</b></dt> 
<dd>A keysym value was returned instead of a string. The content of <i>buffer_return</i> is not modified and the function returns a value of 0.</dd> 
<dt><b>XLookupBoth</b></dt> 
<dd>A keysym value and a string were returned. The keysym value may not necessarily correspond to the string returned. The function returns the length of the string in bytes.</dd>
</dl> <h2>RETURN</h2>
<p>Return values depend on the status returned by the function. Refer to the description of status values above.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmimgetxim/">XmImGetXIM</a></b>(3), <b><a href="/docs/linux/man/3-xmimgetxic/">XmImGetXIC</a></b>(3), <b><a href="/docs/linux/man/3-xmimregister/">XmImRegister</a></b>(3), <b><a href="/docs/linux/man/3-xmimsetvalues/">XmImSetValues</a></b>(3), and <b><a href="/docs/linux/man/3-xmimunregister/">XmImUnregister</a></b>(3).</p>
