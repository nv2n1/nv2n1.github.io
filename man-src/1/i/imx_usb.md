---
title: "imx_usb(1)"
name: "imx_usb"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imx_usb/"
description: "imx_usb – program to upload an u-boot image to the device and run"
---

<p>imx_usb – program to upload an u-boot image to the device and run</p> <h2>SYNOPSIS</h2>
<p>imx_usb [-v | --verify] [-d | --debugmode] [-c DIR | --configdir=DIR] [-b NUM | --bus=NUM] [-D NUM | --device=NUM] {FILE} [-lLOADADDR] [-sSIZE]</p><p>imx_usb [{-h | --help}]</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>imx_usb</b> command.</p>
<p>This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>imx_usb</b> is a program that can upload an image to the device memory and run. Thus it is able to de-brick the device supported by this tool.</p> <h2>OPTIONS</h2>
<p>The program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<p><b>-v</b>, <b>--verify</b></p>
<p>Verify downloaded data.</p>
<p><b>-d</b>, <b>--debugmode</b></p>
<p>Enable debug logs.</p>
<p><b>-c </b><b></b><i>DIR</i>, <b>--configdir=</b><b></b><i>DIR</i></p>
<p>Reading configuration directory from non standard directory.</p>
<p><b>-b </b><b></b><i>NUM</i>, <b>--bus=</b><b></b><i>NUM</i></p>
<p>Filter bus number.</p>
<p><b>-D </b><b></b><i>NUM</i>, <b>--device=</b><b></b><i>NUM</i></p>
<p>Filter device address.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show summary of options.</p> <h2>FILES</h2>
<p>/usr/share/imx-usb-loader/imx-loader.d/*.conf</p>
<p>The system-wide configuration file to control the behaviour of imx_usb.</p> <h2>DIAGNOSTICS</h2>
<p>The following diagnostics may be issued on stderr:</p>
<p>no matching USB device found.</p>
<p>The supported device cannot be found on USB bus. Use the <b>--debugmode</b> option, to get more info.</p>
<p><b>imx_usb</b> provides some return codes, that can be used in scripts:</p>
<table> <tr> <td><i>Code</i></td> <td><i>Diagnostic</i></td> </tr> <tr> <td><b>0</b></td> <td>Program exited successfully.</td> </tr> <tr> <td><b>1</b></td> <td>Something wrong.</td> </tr>
</table>
 <h2>BUGS</h2>
<p>The program is currently limited to only work with the libusb-1.0 library.</p>
<p>The upstreams BTS can be found at <b>https://github.com/boundarydevices/imx_usb_loader/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>imx_uart</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ying-Chun Liu</b> &lt;paulliu@debian.org&gt;</p>
<p>Wrote this manpage for the Debian system.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2017 Ying-Chun Liu (PaulLiu) <br/>
</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Lesser General Public License, Version 2.1 or (at your option) any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU Lesser General Public License can be found in /usr/share/common-licenses/LGPL-2.1.</p>
