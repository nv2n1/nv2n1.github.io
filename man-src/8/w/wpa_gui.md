---
title: "wpa_gui(8)"
name: "wpa_gui"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wpa_gui/"
description: "wpa_gui – WPA Graphical User Interface"
---

<p>wpa_gui – WPA Graphical User Interface</p> <h2>SYNOPSIS</h2>
<pre><code>wpa_gui [ -p path to ctrl sockets ] [ -i ifname ] [ -m seconds ] [ -t ] [ -q ]</code></pre><h2>OVERVIEW</h2>
<p>wpa_gui is a QT graphical frontend program for interacting with wpa_supplicant. It is used to query current status, change configuration and request interactive user input.</p>
<p>wpa_gui supports (almost) all of the interactive status and configuration features of the command line client, wpa_cli. Refer to the wpa_cli manpage for a comprehensive list of the interactive mode features.</p> <h2>COMMAND ARGUMENTS</h2>
<dl> 
<dt><b>-p path</b></dt> 
<dd>Change the path where control sockets should be found.</dd> 
<dt><b>-i ifname</b></dt> 
<dd>Specify the interface that is being configured. By default, choose the first interface found with a control socket in the socket path.</dd> 
<dt><b>-m seconds</b></dt> 
<dd>Set the update interval in seconds for the signal strength meter. This value must be a positive integer, otherwise meter is not enabled (default behavior).</dd> 
<dt><b>-t</b></dt> 
<dd>Start program in the system tray only (if the window manager supports it). By default the main status window is shown.</dd> 
<dt><b>-q</b></dt> 
<dd>Run program in the quiet mode - do not display tray icon pop-up messages.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-wpa_cli/">wpa_cli</a></b>(8) <b><a href="/docs/linux/man/8-wpa_supplicant/">wpa_supplicant</a></b>(8)</p> <h2>LEGAL</h2>
<p>wpa_supplicant is copyright (c) 2003-2022, Jouni Malinen &lt;j@w1.fi&gt; and contributors. All Rights Reserved.</p>
<p>This program is licensed under the BSD license (the one with advertisement clause removed).</p>
