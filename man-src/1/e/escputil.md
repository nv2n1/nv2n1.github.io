---

title: "escputil(1)"
name: "escputil"
section: "1"
letter: "e"
url: "/docs/linux/man/1-escputil/"
description: "escputil – maintain Epson Stylus inkjet printers"
---

<p>escputil – maintain Epson Stylus inkjet printers</p> <h2>SYNOPSIS</h2>
<pre><code>escputil [ -P printer | -r device ] [ -m model ] [ -u ] [ -c | -n | -a | -i | -d | -o | -s | -l | -M | -h ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p><b>escputil</b> is a command line utility to perform various maintenance tasks on Epson Stylus inkjet printers. These tasks include head alignment, head cleaning, nozzle check, printer identification, and retrieval of ink level from the printer.</p> <h2>OPTIONS</h2>
<p><b>escputil</b> accepts the following options:</p>
<dl> 
<dt><b>-P, --printer-name=<i>printer</i></b></dt> 
<dd>Specify the name of the printer to operate on. The default is the default system printer.</dd> 
<dt><b>-r, --raw-device=<i>device</i></b></dt> 
<dd>Specify the name of the device to write to directly rather than going through a printer queue. You must use this (rather than specifying a printer) when retrieving ink levels or identifying the printer, or if you wish to perform head alignment without specifying the printer model.</dd> 
<dt><b>-m, --model=<i>model</i></b></dt> 
<dd>Specify the precise printer model for head alignment.</dd> 
<dt><b>-u, --new</b></dt> 
<dd>The printer is a new printer (Stylus Color 740 or newer).</dd> 
<dt><b>-c, --clean-head</b></dt> 
<dd>Clean the print head. This can also be performed from the printer front panel.</dd> 
<dt><b>-n, --nozzle-check</b></dt> 
<dd>Print a nozzle test pattern. Dirty or clogged nozzles will show as gaps in the pattern. If you see any gaps, you should run a head cleaning pass or two.</dd> 
<dt><b>-a, --align-head</b></dt> 
<dd>Align the print head. CAUTION: Misuse of this option may result in poor print quality and/or damage to the printer. You must either specify the printer model with the -m option, or use the raw printer device to allow escputil to detect the printer model.</dd> 
<dt><b>-i, --ink-level</b></dt> 
<dd>Obtain the ink level from the printer. This requires read/write access to the raw printer device.</dd> 
<dt><b>-d, --identify</b></dt> 
<dd>Query the printer for make and model information. This requires read/write access to the raw printer device.</dd> 
<dt><b>-o, --align-color</b></dt> 
<dd>Align the color print head (used by Stylus Color 480 and 580 only). CAUTION: Misuse of this option may result in poor print quality and/or damage to the printer.</dd> 
<dt><b>-s, --status</b></dt> 
<dd>Retrieve printer status.</dd> 
<dt><b>-l, --license</b></dt> 
<dd>Display the license/warranty terms of this program.</dd> 
<dt><b>-M, --list-models</b></dt> 
<dd>List the supported printer models.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a list of all command line options.</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress the banner.</dd>
</dl> <h2>BUGS</h2>
<p>USB-connected printers sometimes fail to identify or return ink levels. You may have to repeat the command. This is probably a timing issue in escputil, not a flaw in the printer.</p>
<p>Anything requiring bidirectional communication with the printer (identify, ink levels, or head alignment without specifying the printer model) requires read/write access to the printer port (for example /dev/lp0). This may require these operations to be performed as root. In addition, kernel support is required for bidirectional communication. For Linux version 2.2, <i>CONFIG_PRINTER_READBACK</i> should be enabled; this is called <i>CONFIG_PARPORT_1284</i> on 2.4 and later kernels.</p>
<p>If the printer is performing self-test or head cleaning on power up, the identify and ink level commands will time out, although the printer successfully receives the command. The command will need to be reissued when the printer is quiescent.</p> <h2>AUTHORS</h2>
<p>Robert Krawitz.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 Robert Krawitz (rlk@alum.mit.edu)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>OTHER INFORMATION</h2>
<p>The homepage of the Gutenprint project from which this utility was contributed is located at http://gimp-print.sourceforge.net/.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-lp/">lp</a></b>(4), <b><a href="/docs/linux/man/8-tunelp/">tunelp</a></b>(8).</p>
