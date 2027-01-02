---
title: "freenect-glview(1)"
name: "freenect-glview"
section: "1"
letter: "f"
url: "/docs/linux/man/1-freenect-glview/"
description: "freenect-glview – manual page for freenect camera test"
---

<p>freenect-glview – manual page for freenect camera test</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>freenect-glview</code></td> <td>[<b><i>device_index</i></b>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This is a simple demo program that illustrates the use of the libfreenect library. It also provide a simple way to test the communication with the freenect device.</p> <h3>Shortcuts</h3>
<dl> 
<dt><b>ESC</b></dt> 
<dd>Exit the program</dd> 
<dt><b>Key W</b></dt> 
<dd>Increase tilt</dd> 
<dt><b>Key S</b></dt> 
<dd>Reset tilt to 0</dd> 
<dt><b>Key X</b></dt> 
<dd>Decrease tilt</dd> 
<dt><b>Key F</b></dt> 
<dd>Change video format</dd> 
<dt><b>Key 1</b></dt> 
<dd>Change LED color to still green</dd> 
<dt><b>Key 2</b></dt> 
<dd>Change LED color to still red</dd> 
<dt><b>Key 3</b></dt> 
<dd>Change LED color to still yellow</dd> 
<dt><b>Key 4</b></dt> 
<dd>Change LED color to blinking green</dd> 
<dt><b>Key 5</b></dt> 
<dd>Change LED color to blinking green</dd> 
<dt><b>Key 6</b></dt> 
<dd>Change LED color to blinking red and yellow</dd> 
<dt><b>Key 0</b></dt> 
<dd>Switch off the LED</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b><i>device_index</i></b></dt> 
<dd>Specify the index of device that should be used. This option is useful when several devices are connected.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fakenect</b>(1), <b>freenect-glpcview</b>(1), <b>freenect-cppview</b>(1)</p>
