---
title: "imx_uart(1)"
name: "imx_uart"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imx_uart/"
description: "imx_uart – program to upload an u-boot image to the device and run"
---

<p>imx_uart – program to upload an u-boot image to the device and run</p> <h2>SYNOPSIS</h2>
<p>imx_uart [-v | --verify] [-d | --debugmode] [-n | --no-rtscts] [-N | --no-association] {UART} {CONFIG} {FILE} [-lLOADADDR] [-sSIZE]</p><p>imx_uart [{-h | --help}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>imx_uart</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>imx_uart</b> is a program that can upload an image to the device memory and run. Thus it is able to de-brick the device supported by this tool.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-v</b>, <b>--verify</b></p>
<p>Verify downloaded data.</p>
<p><b>-d</b>, <b>--debugmode</b></p>
<p>Enable debug logs.</p>
<p><b>-n</b>, <b>--no-rtscts</b></p>
<p>Do not use RTS/CTS flow control.</p>
<p><b>-N</b>, <b>--no-association</b></p>
<p>Do not do serial Association Phase.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p> <h2>FILES</h2>
<p>/usr/share/imx-usb-loader/imx-loader.d/*.conf</p>
<p>The system-wide configuration file to control the behaviour of imx_uart.</p> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p><b>imx_uart</b> provides some return codes, that can be used in scripts:</p>
<table> <tr> <td><i>Code</i></td> <td><i>Diagnostic</i></td> </tr> <tr> <td><b>0</b></td> <td>Program exited successfully.</td> </tr> <tr> <td><b>1</b></td> <td>Something wrong.</td> </tr>
</table>
 <h2>BUGS</h2>
<p>The upstreams BTS can be found at <b>https://github.com/boundarydevices/imx_uart_loader/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>imx_usb</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU Lesser General Public License can be found in /usr/share/common-licenses/LGPL-2.1.</p>
