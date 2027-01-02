---
title: "mtinkd(8)"
name: "mtinkd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mtinkd/"
description: "mtinkd – daemon to control your EPSON printer"
---

<p>mtinkd – daemon to control your EPSON printer</p> <h2>SYNOPSIS</h2>
<pre><code>mtinkd [-dev device_file] [-name model] [-usbbase pattern_device_file] [-nodaemaon] [-model model_name] [-debug] [[start] | [stop] | [status]]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mtinkd</b> command.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>mtinkd</b> is a status monitor for EPSON ink jet printer</p>
<p>It permits one to watch the remaining ink while printing.</p>
<p>As it keeps /dev/lp* open, you have to change your printing parameter to link the printer to /var/run/mtink/printer</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p>Options for <b>mtinkd</b></p>
<p><b>-dev </b><b></b><i>device_file</i></p>
<p>This option is mandatory and is also used in order to get the status or to stop a running server. Device file is the name of the character device on which the printer is attached (/dev/lp0, /dev/usb/lp0, /dev/ecpp0).</p>
<p><b>-nodaemon</b></p>
<p>This option is for test purpose, without this option mtink start in the background.</p>
<p><b>-name </b><b></b><i>model</i></p>
<p>If the printer don't return it identity you may tell which printer is attached. The name is derived from the official name and space characters are to be replaced by the &quot;_&quot; character. This will be the case for the Stylus Scan 2500 (model name is Scan_2500).</p><p>This option may also be useful for multifunction device as the Stylus Photo 895 under Linux. If the printer is powered off and then on, the usb kernel will not detect the printer properly and mtinkd must be at least stopped and started again.</p> <p><b>-model </b><b></b><i>model_name</i></p>
<p>The name of the named pipe will be set according to this name. If the -model option is not given, mtinkd will terminate if the identification returned don't comply with passed name.</p>
<p><b>-usbbase</b></p>
<p>This option requires a special system call which is only implemented into newer kernels.</p><p>The -type name option is required !</p>
<p>path and device file base may be /usr/usblp or /usr/usb/lp. All device files matching whith the passed name will be scanned for the wanted printer, the device file will then be used later.</p>
<p>If the kernel don't support the special call, scanning will fail and if the -dev device_file option was given, the given device file name will then be used.</p> <p><b>start</b></p>
<p>The server will be started. start may be ommited.</p>
<p><b>stop</b></p>
<p>An running server will be stopped.</p>
<p><b>status</b></p>
<p>This allow to ask if a server is running.</p> <h2>LICENSE</h2>
<p>This manual page was written by Sylvain Le Gall &lt;gildor@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or any later version published by the Free Software Foundation; considering as source code all the file that enable the production of this manpage.</p> <h2>SEE ALSO</h2>
<p>/usr/share/doc/mtink/html/index.html</p> <h2>AUTHOR</h2>
<p><b>Sylvain Le Gall</b> &lt;gildor@debian.org&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002, 2003, 2004, 2005, 2006 Sylvain Le Gall</p>
