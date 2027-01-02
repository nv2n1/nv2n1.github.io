---
title: "dfu-prefix(1)"
name: "dfu-prefix"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dfu-prefix/"
description: "dfu-prefix – add, check, or remove special firmware file prefix"
---

<p>dfu-prefix – add, check, or remove special firmware file prefix</p> <h2>SYNOPSIS</h2>
<p>dfu-prefix [ -s address | -L ] --add DFU_FILE</p><p>dfu-prefix [ -T | -L ] --check DFU_FILE</p><p>dfu-prefix [ -T | -L ] --delete DFU_FILE</p><p>dfu-prefix --help</p><p>dfu-prefix --version</p><h2>DESCRIPTION</h2>
<p>The program <b>dfu-prefix</b> can be used to add, check or remove a prefix used by certain hardware manufacturers. The Stellaris format from TI and the LPC format from NXP is supported.</p>
<p>Note that a standard DFU firmware file has no concept of a prefix, and a DFU host tool like dfu-util passes the prefix on to the device as part of the normal firmware payload.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s, --stellaris-address <i>address</i></b></dt> 
<dd>(in combination with --add) Add TI Stellaris address prefix to file</dd> 
<dt><b>-T, --stellaris</b></dt> 
<dd>(in combination with --delete or --check) Act on TI Stellaris address prefix of file</dd> 
<dt><b>-L, --lpc-prefix</b></dt> 
<dd>(in combination with --add or --delete or --check) Use NXP LPC DFU prefix format</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays a help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays the software version.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b><b>dfu-prefix</b> --stellaris-address 0x0100 --add firmware.dfu</b></dt> 
<dd>Adds a Stellaris prefix with load address 0x0100</dd> 
<dt><b><b>dfu-prefix</b> --stellaris --check firmware.dfu</b></dt> 
<dd>Checks the file firmware.dfu for a Stellaris prefix</dd> 
<dt><b><b>dfu-prefix</b> --lpc-prefix --delete firmware.dfu</b></dt> 
<dd>Removes a LPC prefix from the file firmware.dfu</dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b><b>0</b></b></dt> 
<dd>Success (also if prefix is missing)</dd> 
<dt><b><b>-64</b></b></dt> 
<dd>Usage error</dd>
</dl> <h2>BUGS</h2>
<p>https://sourceforge.net/p/dfu-util/tickets/</p> <h2>COPYRIGHT</h2>
<p>License GPLv2: GNU GPL version 2</p> <h2>SEE ALSO</h2>
<p><b>dfu-suffix</b>(1), <b>dfu-util</b>(1)</p> <h2>AUTHORS</h2>
<p>See AUTHORS file in source.</p>
