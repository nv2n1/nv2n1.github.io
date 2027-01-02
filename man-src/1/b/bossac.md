---
title: "bossac(1)"
name: "bossac"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bossac/"
description: "bossac – Command line programmer for Atmel SAM ARM microcontrollers"
---

<p><b>bossac</b> - Command line programmer for Atmel SAM ARM microcontrollers</p>
 <h2>SYNOPSIS</h2>
<pre><code>bossac [OPTIONS] [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>BOSSA - the Basic Open Source SAM-BA Application - is a flash programmer for Atmel SAM microcontrollers. This is the command line interface for writing binary images to the target microcontroller's FLASH or ROM over a USB or serial connection. Secondarily <b>bossac</b> may be used to dump binary data already on the target microcontroller or display diagnostic information about the device.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b>, <b>--erase</b></dt> 
<dd>Erase the target's entire flash memory before performing any read or write operations.  </dd> 
<dt><b>-w</b>, <b>--write</b></dt> 
<dd>Write <i>FILE</i> to the target's flash memory. This operation can be expedited immensely if used in conjunction with the <b>--erase</b> option.  </dd> 
<dt><b>-r</b>, <b>--read</b>[=<i>SIZE</i>]</dt> 
<dd>Read <i>SIZE</i> bytes from the target's flash memory and store the contents in <i>FILE</i>. If <i>SIZE</i> is not specified the entire contents on the target's flash memory will subsequently be read and written to disk.  </dd> 
<dt><b>-v</b>, <b>--verify</b></dt> 
<dd>Verify that <i>FILE</i> matches the contents of flash on the target, or vice-versa if you prefer.  </dd> 
<dt><b>-p</b>, <b>--port</b>[=<i>PORT</i>]</dt> 
<dd>Use the serial port <i>PORT</i> to communicate with the device. By default this program will automatically scan all serial ports looking for a supported device.  </dd> 
<dt><b>-b</b>, <b>--boot</b>[=<i>BOOL</i>]</dt> 
<dd>Boot from ROM if <i>BOOL</i> is 0. Boot from FLASH if <i>BOOL</i> is 1. (The latter is default.) This option is completely disregarded on unsupported devices.  </dd> 
<dt><b>-c</b>, <b>--bod</b>[=<i>BOOL</i>]</dt> 
<dd>Disable brownout detection if <i>BOOL</i> is 0. Enable brownout detection if <i>BOOL</i> is 1. (The latter is default.)  </dd> 
<dt><b>-t</b>, <b>--bor</b>[=<i>BOOL</i>]</dt> 
<dd>Disable brownout reset if <i>BOOL</i> is 0. Enable brownout reset if <i>BOOL</i> is 1. (The latter is default.)  </dd> 
<dt><b>-l</b>, <b>--lock</b>[=<i>REGION</i>]</dt> 
<dd>Lock the flash region <i>REGION</i>. Multiple regions may be specified as a comma-separated list. All regions will be locked if no <i>REGION</i> is given (default).  </dd> 
<dt><b>-u</b>, <b>--unlock</b>[=<i>REGION</i>]</dt> 
<dd>Unlock the flash region <i>REGION</i>. Multiple regions may be specified as a comma-separated list. All regions will be unlocked if no <i>REGION</i> is given (default).  </dd> 
<dt><b>-s</b>, <b>--security</b></dt> 
<dd>Set the flash security flag.  </dd> 
<dt><b>-U</b>, <b>--force_usb_port</b>[=<i>BOOL</i>]</dt> 
<dd>Enable automatic detection of the target's USB port if <i>BOOL</i> is false. Disable USB port autodetection if <i>BOOL</i> is true. (The former is default.)  </dd> 
<dt><b>-R</b>, <b>--reset</b></dt> 
<dd>Reset the CPU after writing <i>FILE</i> to the target. This option is completely disregarded on unsupported devices.  </dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Display diagnostic information identifying the target device.  </dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print verbose diagnostic messages for debug purposes.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display short command line help information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>bossac</b> -e -w -v -b image.bin # Erase FLASH, write <i>image.bin</i> to FLASH, verify the write, and set boot from FLASH <br/> <b>bossac</b> --port=ttyACM0 -U false -e -w -v -b -R image.bin # Do the same thing as the previous example, except forceably write to the device connected to <i>ttyACM0</i> and reset the CPU after verifying the write <br/> <b>bossac</b> -r0x10000 image.bin # Read 64KB from FLASH on the target device, then write it out to <i>image.bin</i> on your hard disk</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Karl Lenz &lt;xorangekiller@gmail.com&gt; for the Debian project (but may be used by others).</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 ShumaTech &lt;http://www.shumatech.com&gt;</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
<p>Bossac is provided &quot;as is&quot; with no warranty. This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. On Debian systems, the complete text of the GNU General Public License version 3 can be found in &quot;/usr/share/common-licenses/GPL-3&quot;.</p>
 <h2>SEE ALSO</h2>
<p><b>bossa</b>(1), <b>bossash</b>(1)</p>
