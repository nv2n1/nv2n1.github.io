---
title: "xgetpointermapping(3)"
name: "xgetpointermapping"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetpointermapping/"
description: "XSetPointerMapping, XGetPointerMapping – manipulate pointer settings"
---

<p>XSetPointerMapping, XGetPointerMapping – manipulate pointer settings</p> <h2>SYNTAX</h2>
<p>int XSetPointerMapping(Display *<i>display</i>, _Xconst unsigned char <i>map</i>[], int <i>nmap</i>);</p>
<p>int XGetPointerMapping(Display *<i>display</i>, unsigned char <i>map_return</i>[], int <i>nmap</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>map</i></dt> 
<dd>Specifies the mapping list.</dd> 
<dt><i>map_return</i></dt> 
<dd>Returns the mapping list.</dd> 
<dt><i>nmap</i></dt> 
<dd>Specifies the number of items in the mapping list.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XSetPointerMapping</b> function sets the mapping of the pointer. If it succeeds, the X server generates a <b>MappingNotify</b> event, and <b>XSetPointerMapping</b> returns <b>MappingSuccess</b>. Element map[i] defines the logical button number for the physical button i+1. The length of the list must be the same as <b>XGetPointerMapping</b> would return, or a <b>BadValue</b> error results. A zero element disables a button, and elements are not restricted in value by the number of physical buttons. However, no two elements can have the same nonzero value, or a <b>BadValue</b> error results. If any of the buttons to be altered are logically in the down state, <b>XSetPointerMapping</b> returns <b>MappingBusy</b>, and the mapping is not changed.</p>
<p><b>XSetPointerMapping</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XGetPointerMapping</b> function returns the current mapping of the pointer. Pointer buttons are numbered starting from one. <b>XGetPointerMapping</b> returns the number of physical buttons actually on the pointer. The nominal mapping for a pointer is map[i]=i+1. The nmap argument specifies the length of the array where the pointer mapping is returned, and only the first nmap elements are returned in map_return.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xchangekeyboardcontrol/">XChangeKeyboardControl</a></b>(3), <b><a href="/docs/linux/man/3-xchangekeyboardmapping/">XChangeKeyboardMapping</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
