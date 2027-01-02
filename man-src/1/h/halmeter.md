---
title: "halmeter(1)"
name: "halmeter"
section: "1"
letter: "h"
url: "/docs/linux/man/1-halmeter/"
description: "halmeter – observe HAL pins, signals, and parameters"
---

<p>halmeter – observe HAL pins, signals, and parameters</p> <h2>SYNOPSIS</h2>
<pre><code>halmeter [-s] [pin|sig|param name] [-g X-position Y-position [Width]]</code></pre><h2>DESCRIPTION</h2>
<p><b>halmeter</b> is used to observe HAL (Hardware Abstraction Layer) pins, signals, or parameters. It serves the same purpose as a multimeter does when working on physical systems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>pin</b> <i>name</i></dt> 
<dd>Display the HAL pin <i>name</i>.</dd> 
<dt><b>sig</b> <i>name</i></dt> 
<dd>Display the HAL signal <i>name</i>.</dd> 
<dt><b>param</b> <i>name</i></dt> 
<dd>Display the HAL parameter <i>name</i>.</dd> 
<dt>If neither <b>pin</b>, <b>sig</b>, or <b>param</b> are specified, the window starts out blank and the user must select an item to observe.</dt> 
 
<dt><b>-s</b></dt> 
<dd>Small window. Non-interactive, must be used with <b>pin</b>, <b>sig</b>, or <b>param</b> to select the item to display. The item name is displayed in the title bar instead of the window, and there are no &quot;Select&quot; or &quot;Exit&quot; buttons. Handy when you want a lot of meters in a small space.</dd> 
<dt><b>-g</b></dt> 
<dd>Geometry position. Allows one to specify the initial starting position and optionally the width of the meter. Referenced from top left of screen in pixel units. Handy when you want to load a lot of meters in a script with out them displaying on top of each other.</dd>
</dl> <h2>USAGE</h2>
<p>Unless <b>\-s</b> is specified, there are two buttons, &quot;Select&quot; and &quot;Exit&quot;. &quot;Select&quot; opens a dialog box to select the item (pin, signal, or parameter) to be observed. &quot;Exit&quot; does what you expect.</p>
<p>The selection dialog has &quot;OK&quot;, &quot;Apply&quot;, and &quot;Cancel&quot; buttons. OK displays the selected item and closes the dialog. &quot;Apply&quot; displays the selected item but keeps the selection dialog open. &quot;Cancel&quot; closes the dialog without changing the displayed item.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>halmeter</b></dt> 
<dd>Opens a meter window, with nothing initially displayed. Use the &quot;Select&quot; button to choose an item to observe. Does not return until the window is closed.</dd> 
<dt><b>halmeter &amp;</b></dt> 
<dd>Open a meter window, with nothing initially displayed. Use the &quot;Select&quot; button to choose an item. Runs in the background leaving the shell free for other commands.</dd> 
<dt><b>halmeter pin</b> <i>parport.0.pin-03-out</i> <b>&amp;</b></dt> 
<dd>Open a meter window, initially displaying HAL pin <i>parport.0.pin-03-out</i>. The &quot;Select&quot; button can be used to display other items. Runs in background.  </dd> 
<dt><b>halmeter -s pin</b> <i>parport.0.pin-03-out</i> <b>&amp;</b></dt> 
<dd>Open a small meter window, displaying HAL pin <i>parport.0.pin-03-out</i>. The displayed item cannot be changed. Runs in background.  </dd> 
<dt><b>halmeter -s pin</b> <i>parport.0.pin-03-out</i> <b>-g</b> <i>100 500</i> <b>&amp;</b></dt> 
<dd>Open a small meter window, displaying HAL pin <i>parport.0.pin-03-out</i>. places it 100 pixels to the left and 500 pixels down from top of screen. The displayed item cannot be changed. Runs in background.  </dd> 
<dt><b>halmeter -s pin</b> <i>parport.0.pin-03-out</i> <b>-g</b> <i>100 500 400</i> <b>&amp;</b></dt> 
<dd>Open a small meter window, displaying HAL pin <i>parport.0.pin-03-out</i>. places it 100 pixels to the left and 500 pixels down from top of screen. The width will be 400 pixels (270 is default) The displayed item cannot be changed. Runs in background.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Original version by John Kasunich, as part of the LinuxCNC project. Improvements by several other members of the LinuxCNC development team.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at https://github.com/LinuxCNC/linuxcnc/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003 John Kasunich. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
