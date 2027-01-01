---
title: "kwboot(1)"
name: "kwboot"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kwboot/"
description: "kwboot – Boot Marvell Kirkwood (and others 32-bit) SoCs over a serial link."
---

<p>kwboot – Boot Marvell Kirkwood (and others 32-bit) SoCs over a serial link.</p> <h2>SYNOPSIS</h2>
<pre><code>kwboot [-b image] [-t] [-B baudrate] TTY</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kwboot</b> program boots boards based on Marvell's 32-bit platforms including Kirkwood, Dove, Avanta, A370, AXP, A375, A38x and A39x over their integrated UART. Boot image files will typically contain a second stage boot loader, such as U-Boot. The image file must conform to Marvell's BootROM firmware image format (<i>kwbimage v0</i> or <i>v1</i>), created using a tool such as <b>mkimage</b>.</p>
<p>Following power-up or a system reset, system BootROM code polls the UART for a brief period of time, sensing a handshake message which initiates an image upload. This program sends this boot message until it receives a positive acknowledgement. The image is transferred using Xmodem.</p>
<p>Additionally, this program implements a minimal terminal mode, which can be used either standalone, or entered immediately following boot image transfer completion. This is often useful to catch early boot messages, or to manually interrupt a default boot procedure performed by the second-stage loader.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b <i>image</i></b></dt> 
<dd>Handshake; then upload file <i>image</i> over <i>TTY</i>. <p>Note that for the encapsulated boot code to be executed, <i>image</i> must be of type &quot;UART boot&quot; (0x69). The <b>kwboot</b> program changes this type automatically, unless the <i>image</i> is signed, in which case it cannot be changed.</p> <p>This mode writes handshake status and upload progress indication to stdout. It is possible that <i>image</i> contains an optional binary code in it's header which may also print some output via UART (for example U-Boot SPL does this). In such a case, this output is also written to stdout after the header is sent.</p>  </dd> 
<dt><b>-b</b></dt> 
<dd>Do only handshake on <i>TTY</i> without uploading any file. File upload could be done later via option <b>-D</b> or via any other Xmodem application, like <b>sx</b>(1).  </dd> 
<dt><b>-d</b></dt> 
<dd>Do special handshake on <i>TTY</i> for console debug mode. <p>This will instruct BootROM to enter builtin simple console debug mode. Should be combined with option <b>-t</b>.</p> <p>To get a BootROM help, type this command followed by ENTER key:</p>  </dd>
</dl> <dl> 
<dt><b>?</b></dt> 

<dd> <p>Armada 38x BootROM has a bug which cause that BootROM's standard output is turned off on UART when default boot source location contains valid boot image. Nevertheless BootROM's standard input and BootROM's terminal echo are active and working fine. To workaround this BootROM bug with standard output, it is possible to manually overwrite BootROM variables stored in SRAM which BootROM use for checking if standard output is enabled or not. To enable BootROM standard output on UART, type this command followed by ENTER key:</p>  </dd></dl> <dl> 
<dt><b>w 0x40034100 1</b></dt> 

</dl> 
<dl> 
<dt><b>-D</b><i> image</i></dt> 
<dd>Upload file <i>image</i> over <i>TTY</i> without initial handshake. <p>This method is used primary on Dove platforms, where BootROM does not support initial handshake for entering UART upload mode and strapping pins (exported via e.g. buttons) are used instead.</p>  </dd> 
<dt><b>-p</b></dt> 
<dd>Obsolete. Does nothing. <p>In the past, when this option was used, the program patched the header in the image prior upload, to &quot;UART boot&quot; type. This is now done by default.</p>  </dd> 
<dt><b>-q</b></dt> 
<dd>Obsolete. Does nothing. <p>It is unknown whether it did something in the past.</p>  </dd> 
<dt><b>-s</b><i> response-timeout</i></dt> 
<dd>Specify custom response timeout when doing handshake. Default value is 50 ms. It is the timeout between sending two consecutive handshake patterns, meaning how long to wait for response from BootROM. Affects only option <b>-b</b> with image file and option <b>-d</b>. <p>Option <b>-a</b> specify response timeout suitable for Armada XP BootROM and currently it is 1000 ms.</p> <p>Some testing showed that specifying 24 ms as response timeout make handshake with Armada 385 BootROM more stable.</p>  </dd> 
<dt><b>-t</b></dt> 
<dd>Run a terminal program, connecting standard input and output to <i>TTY</i>. <p>If used in combination with <b>-b</b>, <b>-D</b> or <b>-d</b> option, terminal mode is entered immediately following a successful image upload or successful handshake (if not doing image upload).</p> <p>If standard I/O streams connect to a console, this mode will terminate after receiving <b>ctrl-\</b> followed by <b>c</b> from console input.</p>  </dd> 
<dt><b>-B <i>baudrate</i></b></dt> 
<dd>If used in combination with <b>-b</b>, inject into the image header code that changes baud rate to <i>baudrate</i> after uploading image header, and code that changes the baud rate back to the default (115200 Bd) before executing payload, and also adjust the baud rate on <i>TTY</i> correspondingly. This can make the upload significantly faster. <p>If used in combination with <b>-t</b>, adjust the baud rate to <i>baudrate</i> on <i>TTY</i> before starting terminal.</p> <p>If both <b>-b</b> and <b>-t</b> are used, the baud rate is changed back to 115200 after the upload.</p> <p>Tested values for <i>baudrate</i> for Armada 38x include: 115200, 230400, 460800, 500000, 576000, 921600, 1000000, 1152000, 1500000, 2000000, 2500000, 3125000, 4000000 and 5200000.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Instruct BootROM to enter boot Xmodem boot mode, send <i>u-boot-with-spl.kwb</i> kwbimage file via Xmodem on <i>/dev/ttyUSB0</i> at 115200 Bd and run terminal program:</p>
<dl> 
 
<dd><b>kwboot -b u-boot-with-spl.kwb -t /dev/ttyUSB0</b>  </dd>
</dl>
<p>Instruct BootROM to enter boot Xmodem boot mode, send header of <i>u-boot-with-spl.kwb</i> kwbimage file via Xmodem at 115200 Bd, then instruct BootROM to change baudrate to 5200000 Bd, send data part of the kwbimage file via Xmodem at high speed, then change baudrate back to 115200 Bd, and finally run terminal program:</p>
<dl> 
 
<dd><b>kwboot -b u-boot-with-spl.kwb -B 5200000 -t /dev/ttyUSB0</b>  </dd>
</dl>
<p>Only send <i>u-boot-with-spl.kwb</i> kwbimage file via Xmodem on <i>/dev/ttyUSB0</i> at 115200 Bd:</p>
<dl> 
 
<dd><b>kwboot -D u-boot-with-spl.kwb /dev/ttyUSB0</b>  </dd>
</dl>
<p>Instruct BootROM to enter console debug mode and run terminal program on <i>/dev/ttyUSB0</i> at 115200 Bd:</p>
<dl> 
 
<dd><b>kwboot -d -t /dev/ttyUSB0</b>  </dd>
</dl>
<p>Only run terminal program on <i>/dev/ttyUSB0</i> at 115200 Bd:</p>
<dl> 
 
<dd><b>kwboot -t /dev/ttyUSB0</b>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1), <b>sx</b>(1)</p>
 <h2>AUTHORS</h2>
<p>Daniel Stodden &lt;daniel.stodden@gmail.com&gt; <br/> Luka Perkov &lt;luka@openwrt.org&gt; <br/> David Purdy &lt;david.c.purdy@gmail.com&gt; <br/> Pali Rohár &lt;pali@kernel.org&gt; <br/> Marek Behún &lt;kabel@kernel.org&gt;</p>
