---
title: "dfu-suffix(1)"
name: "dfu-suffix"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dfu-suffix/"
description: "dfu-suffix – add, check, or remove DFU firmware file suffix"
---

<p>dfu-suffix – add, check, or remove DFU firmware file suffix</p> <h2>SYNOPSIS</h2>
<p>dfu-suffix [options] --add DFU_FILE</p><p>dfu-suffix --check DFU_FILE</p><p>dfu-suffix --delete DFU_FILE</p><p>dfu-suffix --help</p><p>dfu-suffix --version</p><h2>DESCRIPTION</h2>
<p>The program <b>dfu-suffix</b> can be used to add, check or remove a DFU firmware file suffix, recommended for safely matching a firmware file and device.</p>
<p>Note that a suffix is recommended by the DFU standard, but not required. A DFU host tool like dfu-util will recognize the suffix and use it to check that the device is matching, but not transfer the suffix to the device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --vid <i>vendorID</i></b></dt> 
<dd>Specify USB vendor ID (hexadecimal)</dd> 
<dt><b>-p, --pid <i>productID</i></b></dt> 
<dd>Specify USB product ID (hexadecimal)</dd> 
<dt><b>-d, --did <i>deviceID</i></b></dt> 
<dd>Specify USB device ID (hexadecimal)</dd> 
<dt><b>-S, --spec <i>version</i></b></dt> 
<dd>Specify DFU specification version (hexadecimal)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays a help message.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays the software version.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b><b>dfu-suffix</b> --vid 0123 --add firmware.dfu</b></dt> 
<dd>Adds a suffix matching vendor 0x0123 and product ID 0x4567. Since product and device ID are not specified, they will contain the wildcard value 0xFFFF.</dd> 
<dt><b><b>dfu-suffix</b> --check firmware.dfu</b></dt> 
<dd>Checks the file firmware.dfu for a valid DFU suffix</dd> 
<dt><b><b>dfu-suffix</b> --delete firmware.dfu</b></dt> 
<dd>Removes a valid DFU suffix from the file firmware.dfu</dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b><b>0</b></b></dt> 
<dd>Success (also if suffix is missing)</dd> 
<dt><b><b>-64</b></b></dt> 
<dd>Usage error</dd>
</dl> <h2>LIMITATIONS</h2>
<p><b>dfu-suffix</b> can not tell a broken DFU suffix (e.g. checksum mismatch) from a non-existing suffix, so only a valid suffix can be removed.</p> <h2>BUGS</h2>
<p>https://sourceforge.net/p/dfu-util/tickets/</p> <h2>COPYRIGHT</h2>
<p>License GPLv2: GNU GPL version 2</p> <h2>SEE ALSO</h2>
<p><b>dfu-prefix</b>(1), <b>dfu-util</b>(1)</p> <h2>AUTHORS</h2>
<p>See AUTHORS file in source.</p>
