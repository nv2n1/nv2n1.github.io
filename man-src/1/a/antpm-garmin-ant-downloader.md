---
title: "antpm-garmin-ant-downloader(1)"
name: "antpm-garmin-ant-downloader"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antpm-garmin-ant-downloader/"
description: "gant – console based ANT+ information retrieval client for Garmin GPS products"
---

<p>gant – console based ANT+ information retrieval client for Garmin GPS products</p> <h2>SYNOPSIS</h2>
<pre><code>gant [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gant</b> is a small command-line utility to retrieve information (sports tracks, etc.) from Garmin GPS products over the wireless ANT/ANT+ protocols. Currently supported devices are the Forerunner 405.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>authfile</i></dt> 
<dd>Provide authfile (default ~/.gant).</dd> 
<dt><b>-f </b><i>name</i></dt> 
<dd>Assign a name to the ANT device. (default garmin)</dd> 
<dt><b>-d </b><i>devno</i></dt> 
<dd>ttyUSB <i>devno</i> Device no. (default 0)</dd> 
<dt><b>-i </b><i>id</i></dt> 
<dd>ID for pairing (default random)</dd> 
<dt><b>-m </b><i>mydev</i></dt> 
<dd>(default 0)</dd> 
<dt><b>-p</b></dt> 
<dd>Passive</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose</dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Debug</dd> 
<dt><b>-r</b></dt> 
<dd>Reset the device</dd> 
<dt><b>-n</b></dt> 
<dd>Do not write auth file</dd> 
<dt><b>-z</b></dt> 
<dd>Do not pair</dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show command line options.</dd>
</dl> <h2>EXAMPLE 1</h2>
<p>Put 405 in pairing mode gant -f paul -a auth405</p>
<p>This gives your garmin a name of &quot;paul&quot; and an auth file of &quot;auth405&quot; The 405 will ask you if you wish to pair with &quot;paul&quot;. Obviously you might want to use a different name :)</p>
<p>Download with: gant -nza auth405 &gt; output</p>
<p>or -Dnza if you want lots of debug output</p>
<p>It doesn't seem to be very reliable at starting the download and I haven't investigated why yet. So, if it doesn't start downloading press ctrl-c and try again. I find it helps to take the watch out of power save mode.</p>
<p>If you've already downloaded the data, then you'll need to set &quot;force send&quot; to yes on the watch.</p>
<p>Compare output with .TCX file produce by windows ANT Agent.</p> <h2>EXAMPLE 2</h2>
<p>	HOWTO USE gant</p>
<p>1. plugin your ANT+ stick 2. the system will load the kernel module &quot;cp210x&quot; 3. to find out what ttyUSB device is used run</p>

<p># dmesg|grep &quot;cp210x converter&quot;</p>
<p>[...] cp210x 3-1:1.0: cp210x converter detected</p>
<p>[...] usb 3-1: cp210x converter now attached to ttyUSB3</p>
<p>In this case you have to use the optione &quot;-d 3&quot;. If it is ttyUSB0 then you don't need the -d option because 0 is the default 4. put the watch into paring mode (menu -&gt; configuration -&gt; ANT+ -&gt; <br/> computer -&gt; pairing on) 5. pair the computer with the watch (&quot;mywatch&quot; as name for the watch and <br/> the file &quot;auth405&quot; as an authorization file which will be created)</p>

<p># gant -d 3 -f mywatch -a auth405</p>
<p>6. download saved tracks from the watch</p>

<p># gant -d 3 -f mywatch -nza auth405</p>
<p>You get the possible options with</p>

<p># gant -h</p>
<p>To convert the downloaded TCX file (e.g. 2011-07-22-123456.tcx) you can use gpsbabel:</p>

<p># gpsbabel -t -i gtrnctr -f 2011-07-22-123456.tcx -o gpx -F 2011-07-22-123456.gpx</p>
<p>-- 2011-07-22 Noèl Köthe &lt;noel@debian.org&gt;</p> <h2>DEVICES</h2>
<p>Wireless ANT communications happens over a USB2ANT dongle. Under Linux the dongle is driven by <b>cp210x</b> kernel module, and presented to user-space as a USB serial port, <b>/dev/ttyUSBxxx</b> where <b>xxx</b> is an integer. The dongle is typically carrying the USB vendor id/product id pair of 0fcf/1004 or 0fcf/1008. Recent Linux systems employ <b>udev</b> to handle device nodes and permissions, thus appropriate</p> <h2>FILES</h2>
<dl> 
<dt><b>/lib/modules/`uname -r`/kernel/drivers/usb/serial/cp210x.ko</b></dt> 
<dd>Kernel driver module for USB2ANT dongle.</dd> 
<dt><b>/dev/ttyUSBxxx</b></dt> 
<dd>Serial device created for dongle.</dd> 
<dt><b>$HOME/.gant</b></dt> 
<dd>Default authentication file.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>gant</b> was written by paul@ant.sbrk.co.uk, Wali and Klaus@Ethgen.de. This man page is Copyright © 2013 Kristóf Ralovich.</p> <h2>SEE ALSO</h2>
<p><a href="https://github.com/ralovich/antpm"><b>https://github.com/ralovich/antpm</b></a></p>
