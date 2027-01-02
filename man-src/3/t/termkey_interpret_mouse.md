---
title: "termkey_interpret_mouse(3)"
name: "termkey_interpret_mouse"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_interpret_mouse/"
description: "termkey_interpret_mouse – interpret opaque mouse event data"
---

<p>termkey_interpret_mouse – interpret opaque mouse event data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
TermKeyResult termkey_interpret_mouse(TermKey *tk, const TermKeyKey *key, 
    TermKeyMouseEvent *ev, int *button, int *line, int *col);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_interpret_mouse</b>() fills in variables in the passed pointers according to the mouse event found in <i>key</i>. It should be called if <b>termkey_getkey</b>(3) or similar have returned a key event with the type of <b>TERMKEY_TYPE_MOUSE</b>.</p>
<p>Any pointer may instead be given as <b>NULL</b> to not return that value.</p>
<p>The <i>ev</i> variable will take one of the following values: <br/>
</p>
<dl> 
<dt><b>TERMKEY_MOUSE_UNKNOWN</b></dt> 
<dd>an unknown mouse event.</dd> 
<dt><b>TERMKEY_MOUSE_PRESS</b></dt> 
<dd>a mouse button was pressed; <i>button</i> will contain its number.</dd> 
<dt><b>TERMKEY_MOUSE_DRAG</b></dt> 
<dd>the mouse was moved while holding a button; <i>button</i> will contain its number.</dd> 
<dt><b>TERMKEY_MOUSE_RELEASE</b></dt> 
<dd>a mouse button was released, or the mouse was moved while no button was pressed. If known, <i>button</i> will contain the number of the button released. Not all terminals can report this, so it may be 0 instead.</dd>
</dl>
<p>The <i>line</i> and <i>col</i> variables will be filled in with the mouse position, indexed from 1. Note that due to the limited number of bytes in the <b>TermKeyKey</b> structure, the line and column numbers are limited to 2047 and 4095 respectively.</p> <h2>RETURN VALUE</h2>
<p>If passed a <i>key</i> event of the type <b>TERMKEY_TYPE_MOUSE</b>, this function will return <b>TERMKEY_RES_KEY</b> and will affect the variables whose pointers were passed in, as described above.</p>
<p>For other event types it will return <b>TERMKEY_RES_NONE</b>, and its effects on any variables whose pointers were passed in, are undefined.</p> <h2>SEE ALSO</h2>
<p><b>termkey_waitkey</b>(3), <b>termkey_getkey</b>(3), <b>termkey</b>(7)</p>
