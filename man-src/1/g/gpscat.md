---

title: "gpscat(1)"
name: "gpscat"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpscat/"
description: "gpscat – dump the output from a GPS"
---

<p>gpscat – dump the output from a GPS</p> <h2>SYNOPSIS</h2>
<p>gpscat [OPTIONS] file-or-serial-port</p><p>gpscat -h</p><p>gpscat -V</p><h2>DESCRIPTION</h2>
<p><b>gpscat</b> is a simple program for logging and packetizing GPS data streams. It takes input from a specified file or serial device (presumed to have a GPS attached) and reports to standard output. The program runs until end of input or it is interrupted by ^C or other means. It does not terminate on a bad packet; this is intentional.</p>
<p>In raw mode (the default) <b>gpscat</b> simply dumps its input to standard output. Nonprintable characters other than ASCII whitespace are rendered as hexadecimal string escapes.</p>
<p>In packetizing mode, <b>gpscat</b> uses the same code as <b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)'s packet sniffer to break the input into packets. Packets are reported one per line; line breaks in the packets themselves are escaped.</p>
<p>This program is useful as a sanity checker when examining a new device. It can be used as a primitive NMEA logger, but beware that (a) interrupting it likely to cut off output in mid-sentence, and (b) to avoid displaying incomplete NMEA sentences right up next to shell prompts that often contain a $, raw mode always emits an extra final linefeed.</p>
<p>Also, be aware that packetizing mode will produce useless results -- probably consuming the entirety of input and appearing to hang -- if it is fed data that is not a sequence of packets of one of the known types.</p> <h2>OPTIONS</h2>
<p>The program accepts the following options:</p>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Display program usage and exit.</p>
<p><b>-D LVL</b>, <b>--debug LVL</b></p>
<p>In packetizer mode, enable progress messages from the packet getter. Probably only of interest to developers testing packet getter changes. Higher arguments to <b>-D</b> produce more output.</p>
<p><b>-p</b>, <b>--packetizer</b></p>
<p>Invoke packetizer mode.</p>
<p><b>-s SPEED</b>, <b>--speed SPEED</b></p>
<p>Set the port’s baud rate (and optionally its parity and stop bits) to SPEED before reading. Argument should begin with one of the normal integer baud rates (300, 1200, 4800, 9600, 19200, 38400, etc.). It may be followed by an optional suffix [NOE][12] to set parity (None, Odd, Even) and stop bits (1 or 2). Specifying <b>-s 4800N1</b> is frequently helpful with unknown devices.</p>
<p><b>-t</b>, <b>--typeflag</b></p>
<p>Invoke packetizer mode, with the packet type and length (in parentheses) reported before a colon and space on each line.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display program version and exit.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpsfake/">gpsfake</a></b>(1). <b><a href="/docs/linux/man/1-cgps/">cgps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Eric S. Raymond</p>
