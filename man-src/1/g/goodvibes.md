---
title: "goodvibes(1)"
name: "goodvibes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-goodvibes/"
description: "goodvibes – a lightweight internet radio player for GNU/Linux"
---

<p>goodvibes – a lightweight internet radio player for GNU/Linux</p>
 <h2>SYNOPSIS</h2>
<pre><code>goodvibes [OPTIONS...] [STATION]</code></pre><h2>DESCRIPTION</h2>
<p><b>Goodvibes</b> is a lightweight internet radio player for GNU/Linux. It offers a simple way to have your favorite radio stations at easy reach. It provides everything you can expect from a modern media player: multimedia keys binding, mpris2 support, notifications, and sleep inhibition. It can be launched with or without GUI, and comes with a command-line client.</p>
<p>This manual page is only a short reference for Goodvibes. Complete documentation is available at <i>https://gitlab.com/goodvibes/goodvibes</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--colorless</b></dt> 
<dd>Disable colors in log messages.</dd> 
<dt><b>-l</b>, <b>--log-level</b>=<i>level</i></dt> 
<dd>Set the log level, amongst: trace, debug, info, warning, critical, error. The default is <i>warning</i>.</dd> 
<dt><b>-o</b>, <b>--output-file</b>=<i>file</i></dt> 
<dd>Redirect log messages to a file.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version and exit.</dd> 
<dt><b>--without-ui</b></dt> 
<dd>Disable the graphical user interface at startup.</dd> 
<dt><b>--status-icon</b></dt> 
<dd>Launch as a status icon (no main window, only an icon in the system tray). Deprecated. Doesn't work on Wayland desktops, might not work on X11 desktops.  </dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Arnaud Rebillout.</p>
 <h2>SEE ALSO</h2>
<pre><b>goodvibes-client</b>(1)
<i>https://gitlab.com/goodvibes/goodvibes</i></pre>
