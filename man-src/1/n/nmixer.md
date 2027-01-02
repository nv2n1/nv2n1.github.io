---
title: "nmixer(1)"
name: "nmixer"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nmixer/"
description: "nmixer – An interactive text-based sound-mixer control program"
---

<p>nmixer – An interactive text-based sound-mixer control program</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>nmixer</b> [<b>-q</b>] [[<b>-s mixdev=setting] ...</b>]</dt> 
<dd><b>nasmixer</b> [<b>-q</b>] [[<b>-s mixdev=setting] ...</b>]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>NMixer</i> is an interactive text-based sound-mixer control program that you can use to set the volume of each supported mixer device of your soundcard. It automagically detects all devices that are supported by your sound hardware, and shows a list of scrollbars for each of these devices.</p>
<p>You can use the up and down arrow keys (or k and j resp.) to scroll though the list of scrollbars (some do not fit on the screen, but you can reach them by simply scrolling down at the bottom of the screen). The left and right arrow keys (or h and l resp.) change the volume for the currently highlighted device, and (if you're lucky), you can use home/end/PgUp/PgDn on the numerical keyboard to set left and right volume independently. You can also use 0..5 to set the volume to the position indicated by the numbers on top of the screen.</p>
<p>If a device can be recorded from, red brackets will be displayed under the device's name. If it's selected as recording source, a red 'X' is displayed as well. You can set a recording device with the space bar.</p>
<p>If nmixer is compiled with NAS (Network Audio System) support and it's called as 'nasmixer', it will show the settings for the NAS mixer device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d device</b></dt> 
<dd>Setst the mixer device to use (default = /dev/mixer) <b>-s mixdev=setting</b> Sets a specific mixer device to the volume specified by setting. Example: bass=100</dd> 
<dt><b>-q</b></dt> 
<dd>Immediately quit (after the command-line specified settings are set!). This only makes sense if you use command-line options to set volumes. (currently, the interface is drawn while setting the mixer, and removed afterwards, which might be annoying, but it's in the way of being changed :)</dd>
</dl> <h2>BUGS</h2>
<p>If you find bugs, please report them on the sourceforge project site.</p> <h2>AUTHOR</h2>
<p><i>nmixer</i> was written, directed and performed by <b>Bram Avontuur &lt;bram@avontuur.org&gt; &lt;http://www.stack.nl/~brama/&gt;</b></p>
<p>Please send comments, suggestions, complaints, bug fixes, coffee and porting experiences to me, including the version number of nmixer in your mail.</p>
