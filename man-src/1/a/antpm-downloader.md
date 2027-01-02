---
title: "antpm-downloader(1)"
name: "antpm-downloader"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antpm-downloader/"
description: "antpm-downloader – console based ANT-FS information retrieval client for Garmin GPS products."
---

<p>antpm-downloader – console based ANT-FS information retrieval client for Garmin GPS products.</p> <h2>SYNOPSIS</h2>
<pre><code>antpm-downloader [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>antpm-downloader</b> is a small command-line utility to retrieve information (sports tracks, etc.) from Garmin GPS products over the wireless ANT-FS protocols. Currently supported devices are the Forerunner 310XT. It is expected that the Forerunner 60, Forerunner 610, Forerunner 910XT, FR70 and Swim models work, but user feedback is required.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-P</b> [ <b>--pairing</b> ]</dt> 
<dd>Force pairing first</dd> 
<dt><b>--dir-only</b></dt> 
<dd>Download and list device directory</dd>
</dl>
<p><b>-D</b> [ <b>--download</b> ] arg Download a single file (hex id e.g. 0x12FB) from device</p>
<dl> 
<dt><b>--erase</b> arg</dt> 
<dd>Erase a single file (hex id e.g. 0x12FB) from device</dd> 
<dt><b>--v</b> arg</dt> 
<dd>Adjust verbosity level, varies in [1, 6]</dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>produce help message</dd> 
<dt><b>-V</b> [ <b>--version</b> ]</dt> 
<dd>Print version information</dd>
</dl> <h2>LINUX USER'S GUIDE</h2>
<p>Make sure you're using the latest released version of ANT+minus.</p>
<p>Make sure that the cp210x kernel module is loaded: &quot;sudo modprobe cp210x&quot;. Verify by looking at non-empty output of &quot;lsmod | grep cp210x&quot;.</p>
<p>Make sure that the USB2ANT stick is connected to the machine.</p>
<p>Make sure cp210x driver was assigned to your USB2ANT. Verify by &quot;dmesg | grep tty&quot; and look for a line similar to: &quot;[ 3274.854726] usb 6-2: cp210x converter now attached to ttyUSB0&quot;. Also make sure &quot;ls /dev/ttyUSB*&quot; lists your device node.</p>
<p>Your user must be able to access the /dev/ttyUSB0 device. This can be achieved e.g. by the installing the <a href="https://github.com/ralovich/antpm/blob/master/scripts/80-ant-stick.rules"><b>https://github.com/ralovich/antpm/blob/master/scripts/80-ant-stick.rules</b></a> udev rule into <i>/etc/udev/rules.d</i>. Restart udev. Verify by &quot;cat /dev/ttyUSB0&quot;.</p>
<p>Install the antpm binary package.</p>
<p>Enable &quot;pairing mode&quot; on your watch.</p>
<p>Bring your watch to ~50cm from the USB2ANT stick. Sometimes avoiding the proximity of a WiFi network helps.</p>
<p>Run <b>antpm-downloader</b> on your machine. This will attempt connecting to the watch and pair with it first.</p>
<p>During pairing, you have to click &quot;Yes&quot; on the watch to complete pairing.</p>
<p>Afterwards all activity information from the watch is downloaded to your machine. This can take some time.</p>
<p>The downloaded files are stored on your machine to the folder ConfigFolder/*device-id*/*current-date-time* (where ConfigFolder equals $XDG_CONFIG_HOME which usually points to $HOME/.config/antpm/ or $ANTPM_DIR/ if that is set).</p>
<p>The 310XT stores all information in .fit files. These files can describe waypoints/tracks/activities.</p>
<p>To convert the downloaded .fit files to a more commonly used .gpx format, issue the command &quot;antpm-fit2gpx -F ConfigFolder/*device-id*/*current-date-time*&quot; e.g. &quot;antpm-fit2gpx -F ~/.config/antpm/4531082473/2013_03_26_10_58_19&quot;. This will populate the given folder with .gpx files.</p> <h2>HOW TO SUBMIT A BUG-REPORT</h2>
<p>Please open a bug report at <a href="https://github.com/ralovich/antpm"><b>https://github.com/ralovich/antpm</b></a></p>
<p>In your report please include:</p>

<p>The log of the program in question (usually saved under ~/.config/antpm)?</p>

<p>What steps will reproduce the problem?</p>

<p>What is the expected output? What do you see instead?</p>

<p>What version of ANT+minus are you using? On what operating system? Is it pre-built of from sources?</p>

<p>What GPS are you trying to use? What firmware version?</p> <h2>WINDOWS USER'S GUIDE</h2>
<p>Make sure that the USB2ANT stick is connected to the machine.</p>
<p>Install the libusb driver by running &quot;3rd_party/libusb-win32-bin-1.2.6.0/driver_installer/inf-wizard.exe&quot;</p> <h2>DEVICES</h2>
<p>Wireless ANT communications happens over a USB2ANT dongle. Under Linux the dongle is driven by <b>cp210x</b> kernel module, and presented to user-space as a USB serial port, <b>/dev/ttyUSBxxx</b> where <b>xxx</b> is an integer. The dongle is typically carrying the USB vendor id/product id pair of 0fcf/1004 or 0fcf/1008. Recent Linux systems employ <b>udev</b> to handle device nodes and permissions, thus appropriate</p> <h2>FILES</h2>
<dl> 
<dt><b>/lib/modules/`uname -r`/kernel/drivers/usb/serial/cp210x.ko</b></dt> 
<dd>Kernel driver module for USB2ANT dongle.</dd> 
<dt><b>/dev/ttyUSBxxx</b></dt> 
<dd>Serial device created for dongle.</dd> 
<dt><b>$XDG_CONFIG_HOME/antpm ($HOME/.config/antpm)</b></dt> 
<dd>Default config folder (downloaded content is also stored here).</dd> 
<dt><b>ANTPM_DIR</b></dt> 
<dd>The <b>ANTPM_DIR</b> environment variable is honored to override the default config folder.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>antpm-downloader</b> was written by Kristóf Ralovich. This man page is Copyright © 2010-2013 Kristóf Ralovich.</p> <h2>SEE ALSO</h2>
<p><a href="https://github.com/ralovich/antpm"><b>https://github.com/ralovich/antpm</b></a></p>
