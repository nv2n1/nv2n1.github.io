---
title: "xkblookupkeybinding(3)"
name: "xkblookupkeybinding"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkblookupkeybinding/"
description: "XkbLookupKeyBinding – Find the string bound to a key by XRebindKeySym"
---

<p>XkbLookupKeyBinding – Find the string bound to a key by XRebindKeySym</p> <h2>SYNOPSIS</h2>
<pre><code>int XkbLookupKeyBinding (Display
    *dpy, KeySym sym, unsigned int
    state, char *buf, int
    nbytes, int *extra_rtrn);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to server</dd> 
<dt><i>sym</i></dt> 
<dd>connection to server</dd> 
<dt><i>state</i></dt> 
<dd>state for which string is to be looked up</dd> 
<dt><i>buf</i></dt> 
<dd>buffer into which returned string is written</dd> 
<dt><i>nbytes</i></dt> 
<dd>size of buffer in bytes</dd> 
<dt><i>extra_rtrn</i></dt> 
<dd>backfilled with number bytes overflow</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbLookupKeyBinding</i> is the equivalent of the core <i>XLookupString</i> function.</p>
<p><i>XRebindKeysym</i> binds an ASCII string to a specified keysym, so that the string and keysym are returned when the key is pressed and a specified list of modifiers are also being held down. <i>XkbLookupKeyBinding</i> returns in <i>buf</i> the string associated with the keysym <i>sym</i> and modifier state <i>state. buf</i> is NULL terminated unless there's an overflow. If the string returned is larger than <i>nbytes,</i> a count of bytes that does not fit into the buffer is returned in <i>extra_rtrn.</i> <i>XkbTranslateKeySym</i> returns the number of bytes that it placed into <i>buf.</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbtranslatekeysym/">XkbTranslateKeySym</a></b>(3), <b><a href="/docs/linux/man/3-xlookupstring/">XLookupString</a></b>(3), <b><a href="/docs/linux/man/3-xrebindkeysym/">XRebindKeysym</a></b>(3)</p>
