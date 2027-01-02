---
title: "aupanel(1)"
name: "aupanel"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aupanel/"
description: "aupanel – allows user adjustment of Network Audio System device attributes"
---

<p>aupanel – allows user adjustment of Network Audio System device attributes</p> <h2>SYNOPSIS</h2>
<pre><code>aupanel [-audio servername] [-device id] [-interval seconds]</code></pre><h2>DESCRIPTION</h2>
<p><i>aupanel</i> provides an X-based window-oriented interface allowing the user to adjust the attributes of the devices provided by the Network Audio System service.</p> <h2>OPTIONS</h2>
<p>The following options may be used with <i>aupanel</i>:</p>
<dl> 
<dt><b>-audio </b><i>servername</i></dt> 
<dd>This option specifies the Network Audio System server to contact.</dd> 
<dt><b>-device </b><i>id</i></dt> 
<dd>This option specifies the initially activated audio device on the server. If the <i>id</i> is a decimal number <b>n</b>, the <b>n</b><i>th</i> device returned by the server is used. If it is a hexadecimal number (starting with <i>0x</i>) it is used as the resource identifier of the desired device. Otherwise, <i>id</i> should be the exact device name (e.g. Stereo Channel Output). You can use <i>auinfo</i> to query an audioserver for this information.</dd> 
<dt><b>-interval </b><i>seconds</i></dt> 
<dd><i>aupanel</i> queries the device attributes in regular intervals with a default length of <b>10</b> seconds. With this option a different interval length can be specified. Using an interval length of <b>0</b> disables the automatic querying.</dd>
</dl>
<p>Additionally, options from the Athena Widget Set can be used.</p> <h2>AUPANEL AND THE ATHENA WIDGET SET</h2>
<p><i>aupanel</i> uses the X Toolkit Intrinsics and the Athena Widget Set. For more information, see the Athena Widget Set documentation.</p> <h2>ADJUSTING DEVICE ATTRIBUTES</h2>
<p>To adjust the attributes of a device, select the desired device from the <b>Devices</b> menu. The device gain may be adjusted using the <b>Gain</b> slider. If applicable, the device input mode can be toggled between <i>Line-In</i> and <i>Microphone</i> by clicking on the appropriate box. If applicable, the device output mode can be selected by clicking on the <i>Speaker</i>, <i>Headphone</i>, and <i>Line-Out</i> boxes. Some output devices may support combinations of these selections.</p>
<p>To query the current device attributes, click on the <b>Query</b> button.</p>
<p>To mute (resp. unmute) the current device, click on the <b>Mute</b> button.</p> <h2>ENVIRONMENT</h2>
<p>In addition to the standard toolkit environment variables, the following environment variables are used by <i>aupanel</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This variable specifies the default audio server to contact if <i>-audio</i> is not specified on the command line. If this variable is not set and the <i>-audio</i> is not specified on the command line, <i>aupanel</i> will attempt to connect to the audio server running on the X Window System display.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), auctl(1), auinfo(1), X(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Greg Renda, Network Computing Devices, Inc.</p>
