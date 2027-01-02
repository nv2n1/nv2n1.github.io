---
title: "input-kbd(8)"
name: "input-kbd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-input-kbd/"
description: "input-kbd – print or modify keyboard maps for input devices"
---

<p>input-kbd – print or modify keyboard maps for input devices</p>
 <h2>SYNOPSIS</h2>
<p>input-kbd num</p><p>input-kbd [-f file] devnr</p><h2>DESCRIPTION</h2>
<p><b>input-kbd</b> prints the keyboard map of kernel input device <i>devnr</i> on stdout. The keyboard map maps scancodes to keycodes.</p>

<p>If the device supports a keyboard map, it is printed in the following format (from the output for an AT keyboard):</p>
<dl> 
 
<dd>0x0001 = 67 # KEY_F9 <br/> 0x0002 = 65 # KEY_F7 <br/> 0x0003 = 63 # KEY_F5 <br/> 0x0004 = 61 # KEY_F3   </dd>
</dl>
<p>If the device does not support a keyboard map, <b>input-kbd</b> just lists the keys and buttons supported by the device, like this (for a mouse):</p>
<dl> 
 
<dd>bits: BTN_LEFT <br/> bits: BTN_RIGHT <br/> bits: BTN_MIDDLE   </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>devnr</i></dt> 
<dd>The index of the input device to use (0 for /dev/input/event0 and so on).  </dd> 
<dt><b>-f</b> <i>file</i></dt> 
<dd>Read a keyboard map from a file and reconfigure the device with this map. If the file name is '-' then stdin is used. The map file uses the same format as the output of this command. Blank lines are ignored. A '#' character and anything following it on the same line are ignored as a comment. Scancodes and keycodes are decimal values unless proceeded by &quot;0x&quot; for hexadecimal. To remove a mapping entirely, set it to 0x00 (RESERVED). Key names are also accepted instead of keycodes, like this:</dd>
<dd>	0x0001 = KEY_F9</dd></dl>
<dl> 
<dt>Be careful setting values from 0 to 9, as they will be parsed as the key symbols, not the decimal numbers. If you want to list a single-digit decimal keycode, specify it as a hexadecimal value to remove any ambiguity.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
