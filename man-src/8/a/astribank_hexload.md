---
title: "astribank_hexload(8)"
name: "astribank_hexload"
section: "8"
letter: "a"
url: "/docs/linux/man/8-astribank_hexload/"
description: "astribank_hexload – Xorcom Astribank (xpp) firmware loader"
---

<p>astribank_hexload – Xorcom Astribank (xpp) firmware loader</p> <h2>SYNOPSIS</h2>
<p>astribank_hexload -D device-path -F [options] hexfile</p><p>astribank_hexload -D device-path -p [options] hexfile1 .. hexfile4</p><p>astribank_hexload -D device-path -O [-A] [-S span-specs] [options] imagefile</p><p>astribank_hexload -D device-path -o [options]</p><p>astribank_hexload -D device-path -E [options] hexfile</p><p>astribank_hexload -h</p><h2>DESCRIPTION</h2>
<p><b>astribank_hexload</b> is a second-stage firmware loader for Xorcom Astribanks.</p>
<p>Note that some very old models use <a href="/docs/linux/man/8-fpga_load/">fpga_load</a>(8) instead. This legacy tool hasn't been used for several releases. It can be found in version 2.6 and below of dahdi-tools.</p>
<p>The astribank_hexload(8) program is used to load a file in the Intel HEX format into a Xorcom Astribank. It can be used to load either an FPGA firmware or a PIC firmware. It is normally run by the script xpp_fxloader.</p>
 <h2>OPTIONS</h2>
<p><b>-D</b> <i>device-path</i></p>
<p>Required. The device to read from/write to. This is <i>bus_num</i>/<i>device_num</i>, where <i>bus_num</i> and <i>device_num</i> are the first two numbers in the output of <a href="/docs/linux/man/8-lsusb/">lsusb</a>(8) or <a href="/docs/linux/man/8-dahdi_hardware/">dahdi_hardware</a>(8). On older versions of this tool you needed a complete path to the device, which would be /dev/bus/usb/<i>bus_num</i>/<i>device_num</i>, or /proc/bus/usb/<i>bus_num</i>/<i>device_num</i>.</p>
<p>One of the following is required:</p>
<p><b>-F</b></p>
<p>The firmware to load is a FPGA firmware.</p>
<p><b>-p</b></p>
<p>The firmwares to load is are PIC firmwares. All (typically 4) should be on the command-line.</p>
<p><b>-O</b></p>
<p>The firmware to load is an Octasic echo canceller firmware image file.</p>
<p><b>-o</b></p>
<p>Don't load firmware. Just print the version number of the currently-loaded Octasic echo canceller firmware.</p>
<p><b>-E</b></p>
<p>The firmware to load is a special EEPROM burning one.</p>

<p>Other options:</p>
<p><b>-v</b></p>
<p>Increase verbosity. May be used multiple times.</p>
<p><b>-d <i>mask</i></b></p>
<p>Set debug mask to <i>mask</i>. Default is 0, 0xFF is &quot;everything&quot;.</p>
<p><b>-h</b></p>
<p>Displays usage message.</p>
<p><b>-A</b></p>
<p>When loading a Octasic echo canceller firmware, set the channels of the first Astribank module to use aLaw (G.711a). This is what you'd normally use for BRI and E1. If not set, the default mu-Law (G.711u), which is what you'd normally use for FXS, FXO and T1.</p>
<p><b>-S <i>span-specs</i></b></p>
<p>This option should only be used when loading Octasic echo canceller firmware and only if the first Astribank module is PRI.</p><p>Its goal is to allow specifying different <i>line-mode</i> (E1/T1/J1) in different ports of the PRI module. <b>astribank_hexload</b> use the <i>span-specs</i> argument to select aLaw/uLaw for each of the PRI ports in the module.</p>
<p>The <i>span-specs</i> is a list of items separated by whitespace or commas. Each item is composed of a port selector, colon and a <i>line-mode</i> specifier. This syntax follows the syntax of specifiers in <b>/etc/dahdi/span-types.conf</b>.</p>
<p>Examples:</p>
<p>3:E1 - The 3'rd port is E1.</p><p>*:T1 - Any unspecified port is T1 (wildcard match).</p>
<p>1:T1,2:T1,*:E1 - First and second ports are T1, the rest are E1.</p> <p>If the <b>-S</b> is not given, the PRI default is determined by the existence of the <b>-A-fR option.</b></p>  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fxload/">fxload</a>(8), <a href="/docs/linux/man/8-lsusb/">lsusb</a>(8), astribank_tool(8)</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Tzafrir Cohen &lt;tzafrir.cohen@xorcom.com&gt; . Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
