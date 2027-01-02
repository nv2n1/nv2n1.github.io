---
title: "ttink(1)"
name: "ttink"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttink/"
description: "ttink – program to control your EPSON printer"
---

<p>ttink – program to control your EPSON printer</p> <h2>SYNOPSIS</h2>
<p>ttink [[-d | --device] device_file] [[-m | --model] model_number] [-r | --reset] [-c | --clean] [-n | --nozzle-check] [-s | --status] [-a | --align-head] [-e | --exchange-ink] [-i | --identity] [-v | --version] [-l | --list-printer]</p><p>mtink [-noAutoDetect]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ttink</b> and <b>mtink</b> commands.</p>
<p><b>ttink</b> is the command line version of <b>mtink</b></p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>mtink</b> is a status monitor for EPSON ink jet printer</p>
<p>With <b>mtink</b> you will be able to display the remaining ink quantity and the state of your printer. Operation as check nozzle, clean nozzle and align head are also implemented.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p>Options for <b>ttink</b></p>
<p><b>-d</b>, <b>--device</b></p>
<p>Specify the device file associated with the printer. Depending on what kind of printer you have, it could be /dev/parport, /dev/usb/lp0...</p>
<p><b>-m</b>, <b>--model</b></p>
<p>Specify the printer or the entry number corresponding to your printer. If not supplied, the program try to guess what kind of printer you have.</p>
<p><b>-r</b>, <b>--reset</b></p>
<p>To command the reset of the printer.</p>
<p><b>-n</b>, <b>--nozzle-check</b></p>
<p>Print a pattern. You can then check if nozzle are well aligned.</p>
<p><b>-s</b>, <b>--status</b></p>
<p>This is the default option. It prints the remaining quantities of ink in each cartridge.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show version of program.</p>
<p><b>-l</b>, <b>--list-printer</b></p>
<p>Show all the printer handled by the program.</p>
<p><b>-a</b>, <b>--align-head</b></p>
<p>Begin an head alignement.</p>
<p><b>-e</b>, <b>--exchange-ink</b></p>
<p>Exchange the cartridge (not all printer).</p>
<p><b>-i</b>, <b>--identity</b></p>
<p>Show the identity of the printer.</p>
<p><b>-c</b>, <b>--clean</b></p>
<p>Clean nozzle.</p>
<p>Options for <b>mtink</b></p>
<p><b>-noAutodetect</b></p>
<p>Disable autodetection of the printer.</p> <h2>LICENSE</h2>
<p>This manual page was written by Sylvain Le Gall &lt;gildor@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or any later version published by the Free Software Foundation; considering as source code all the file that enable the production of this manpage.</p> <h2>SEE ALSO</h2>
<p>/usr/share/doc/mtink/html/index.html</p> <h2>AUTHOR</h2>
<p><b>Sylvain Le Gall</b> &lt;gildor@debian.org&gt;</p>
<p>Author.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002, 2003, 2004, 2005, 2006 Sylvain Le Gall</p>
