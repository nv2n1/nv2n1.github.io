---
title: "ppscheck(8)"
name: "ppscheck"
section: "8"
letter: "p"
url: "/docs/linux/man/8-ppscheck/"
description: "ppscheck – tool to check a serial port for PPS"
---

<p>ppscheck – tool to check a serial port for PPS</p> <h2>SYNOPSIS</h2>
<p>ppscheck [-?] [--help] [-p] [--pps] [--version] [-h] [-V]</p><p>ppscheck [-m] device</p><h2>DESCRIPTION</h2>
<p><b>ppscheck</b> watches a specified serial port for transitions that might be PPS. It looks for changes in handshake lines CD, CTS, DSR, and RI by running ioctl(...., TIOCMIWAIT, ...) in a loop. When it sees a state change it emits a timestamped line of output dumping the state of the handshake signals. It’s useful for checking whether a device is emitting PPS.</p>
<p><b>ppscheck</b> can run as a normal user, but that user must have permissions to read the target device. Running under <b>sudo</b> may, or may not, work. Running as root will always work.</p>
<p>To check the first serial port do this:</p>
 <pre># ppscheck /dev/ttyS0</pre> <p>As a side effect, <b>ppscheck</b> will try to create the matching /dev/ppsX by setting the tty line discipline (ldisc) to N_PPS (18). You should then have a device /dev/pps0. Note that not all serial devices support ldisc N_PPS.</p>
<p>You can now use <b>ppscheck</b> to see if the KPPS (RFC 2783) interface is working:</p>
 <pre># ppscheck /dev/pps0</pre> <p><b>ppscheck</b> is not intended for routine use, but rather for diagnostic purposes. Once you have verified a particular device can output PPS signals you will never need to use it again on that device.</p> <h2>OPTIONS</h2>
<p>The program accepts the following options:</p>
<p>-?, `-h, `--help</p>
<p>Print help message, then exit.</p>
<p>-m, `--match</p>
<p>Find PPS device that matches <i>device</i>.</p>
<p>-p, `--pps</p>
<p>Print active PPS devices, then exit.</p>
<p>-V, `--version</p>
<p>Dump version, then exit.</p>
<p><b>-x SEC</b>, <b>--seconds SEC</b><b></b></p>
<p>Exit after delay of SEC seconds.</p> <h2>ARGUMENTS</h2>
<p>The <i>device</i> argument should be the pathname of a device. Such as /dev/ttyS0 or /dev/pps0. It will be the device monitored.</p>
<p>For a tty device, each output line is the second and nanosecond parts of a timestamp followed by the names of the handshake signals then asserted. Off transitions may generate lines with no signals asserted.</p>
<p>For a pps device, each output line will contain the assert and clear times last detected by KPPS.</p>
<p>If you don’t see output within a second, use <b>cgps</b>, <b>xgps</b>, or some other equivalent tool to check that your device has a satellite lock and is getting 3D fixes before giving up on the possibility of PPS.</p>
<p>Check your cable. Cheap DB9 to DB9 cables such as those issued with UPSes often carry TXD/RXD/GND only, omitting handshake lines such as CD. Suspect this especially if the cable jacket looks too skinny to hold more than three leads!</p>
<p>Most GPS that have built in USB do not support PPS. When in doubt, contact the vendor for confirmation that your device does supply PPS.</p> <h2>RETURN VALUES</h2>
<p>0</p>
<p>OK</p>
<p>1</p>
<p>if the device could not be opened, or some other failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cgps/">cgps</a></b>(1), <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1), <b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
