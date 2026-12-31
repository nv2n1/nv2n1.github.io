---
title: "setvtrgb(8)"
name: "setvtrgb"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setvtrgb/"
description: "setvtrgb – set the virtual terminal RGB colors"
---

<p>setvtrgb – set the virtual terminal RGB colors</p> <h2>SYNOPSIS</h2>
<pre><code>setvtrgb [options] vga|FILE|-</code></pre><h2>DESCRIPTION</h2>
<p>The <i>setvtrgb</i> command takes a single argument, either the string <b>vga</b> , or a path to a file containing the colors to be used by the Linux virtual terminals.</p>
<p>You can choose to write the colors in decimal or hexadecimal format, it will be detected on runtime.</p>
<p>Decimal <b>FILE</b> format should be exactly 3 lines of 16 comma-separated decimal values for RED, GREEN, and BLUE.</p>
<p>To seed a valid <b>FILE</b> :</p>
<p><b>cat /sys/module/vt/parameters/default_{red,grn,blu} &gt; FILE</b></p>
<p>And then edit the values in <b>FILE</b></p>
<p>Hexadecimal <b>FILE</b> format should be exactly 16 lines of hex triplets for RED, GREEN and BLUE, prefixed with a number sign (#). For example:</p> <pre><b>#000000</b>
<b>#AA0000</b>
<b>#00AA00</b>
<b>#AA5500</b>
<b>#0000AA</b>
<b>#AA00AA</b>
<b>#00AAAA</b>
<b>#AAAAAA</b>
<b>#555555</b>
<b>#FF5555</b>
<b>#55FF55</b>
<b>#FFFF55</b>
<b>#5555FF</b>
<b>#FF55FF</b>
<b>#55FFFF</b>
<b>#FFFFFF</b></pre> 
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints usage message and exits.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Prints version number and exists.  </dd>
</dl> <h2>AUTHORS</h2>
<p>The utility is written by Alexey Gladkov, Seth Forshee, Dustin Kirkland.</p>
 <h2>DOCUMENTATION</h2>
<p>Documentation by Dustin Kirkland.</p>
