---
title: "ubertooth-dfu(1)"
name: "ubertooth-dfu"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-dfu/"
description: "ubertooth-dfu – Device firmware update for Ubertooth"
---

<p>ubertooth-dfu – Device firmware update for Ubertooth</p> <h2>SYNOPSIS</h2>
<p>To update firmware, run:</p><pre><code>ubertooth-dfu -d bluetooth_rxtx.dfu -r</code></pre><h2>DESCRIPTION</h2>
<p><b>ubertooth-dfu</b>(1) is a utility for updating firmware on Ubertooth. It can also download the currently running firmware from the device.</p>
<p>Running the upload or download command automatically resets the device into the firmware update bootloader. The USB ID of the Ubertooth will change in the bootloader, and this may cause problems when attempting to update firmware from inside a VM.</p>
<p>In the DFU bootloader, the TX, RX, and USR LEDs will turn on and off in sequence. If this does not occur, you can try to manually force the device to boot into the bootloader. Refer to [MANUALLY ENTERING BOOTLOADER][].</p> <h2>OPTIONS</h2>
<p>Major modes:</p> <ul> <li><b>-d &lt;firmware.dfu&gt;</b> : Download - write DFU file to device</li> <li><b>-u &lt;output.dfu&gt;</b> : Upload - read DFU file from device</li> <li><b>-r</b> : Reset device after performing operation</li>
</ul> <p>Miscellaneous:</p> <ul> <li><b>-s &lt;file.bin&gt;</b> : Add DFU suffix to binary firmware file</li> <li><b>-U &lt;0-7&gt;</b> : Which Ubertooth device to use</li>
</ul> <h2>MANUALLY ENTERING BOOTLOADER</h2>
<p>If the device does not enter the bootloader when running the upload or download commands, it is possible to force the device to boot into that mode when it is inserted. To do so, you will need to jumper two pins on the expansion header.</p>
<p>The expansion header is a 2x3 pin header between the two largest chips on the board, about halfway between the USB connector and antenna. It is labeled &quot;EXPAND&quot; on the back side of the board. Holding the board so USB is pointed up, on the front side of the board the expansion header looks like this:</p>
 <pre>  +-------+
6 + O | O | 3
  +---+---+
5 + O | O | 2
  +---+---+
4 + O | X | 1
  +---+---+</pre> <p>PIN #1, marked X, is square.</p>
<p>With Ubertooth unplugged, use a piece of wire, paperclip, staple, etc to connect pins 1 and 2 together. When it it plugged in, the Ubertooth should enter bootloader mode (LEDs will be turning on and off in sequence).</p>
<p>The bootloader will exit after 5 seconds of no activity and boot into the main firmware.</p> <h2>SEE ALSO</h2>
<p><b>ubertooth</b>(7): overview of Project Ubertooth</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-dfu</b>(1) is Copyright (c) 2010-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
