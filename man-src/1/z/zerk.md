---
title: "zerk(1)"
name: "zerk"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zerk/"
description: "zerk – All purpose GREIS fitting"
---

<p>zerk – All purpose GREIS fitting</p> <h2>OPTIONS</h2>
<p><b>zerk</b> [OPTIONS] [server[:port[:device]]]</p>
<p><b>zerk</b> -h</p>
<p><b>zerk</b> -V</p> <h2>DESCRIPTION</h2>
<p><b>zerk</b> is an all purpose GREIS (GNSS Receiver External Interface Specification) fitting. If you do not have a Javad GPS that speaks the GREIS protocol then you can stop reading now.</p>
<p>This tool operates with your Javad GPS at a very low level. To understand <b>zerk</b> you must first be familiar with your Javad GPS and the documentation for the GREIS protocol. <i>GREIS Guide</i> &lt;https://www.javad.com/downloads/javadgnss/manuals/GREIS/GREIS_Reference_Guide.pdf&gt;.</p>
<p><b>zerk</b> can decode common GREIS messages, poll the GPS status, enable and disable GPS features, and send user-generated commands to the GPS. It can read GREIS messages from a file. It can read and write directly through a serial device, or through a running <b>gpsd</b> instance.</p>
<p><b>zerk</b> does not require root privileges, except maybe to access the serial port in direct mode. It will run fine as root. Running under sudo will cause loss of functionality.</p> <h2>OPTIONS</h2>
<p>The program accepts the following options:</p>
<p><b>-?</b>, <b>-h</b></p>
<p>Makes <b>zerk</b> print a usage message and exit.</p>
<p><b>-c COMMAND</b></p>
<p>Send a text string to the GPS. Accepts one parameter, COMMAND, the command string to send to the GPS. The string is sent verbatim, except a newline is appended.</p>
<p><b>-d OPTION</b></p>
<p>Disable an option in the GPS. Accepts one parameter, OPTION, the option to disable. <b>zerk</b> will exit after the GPS acknowledges the command, unless the <b>-W</b> is given.</p><p>4HZ</p>
<p>Disable basic GREIS messages at 4Hz. The messages are: [RT], [UO], [GT], [PV], [SG], [DP], [SI], [EL], [AZ], [EC], [SS], and [ET]</p>
<p>COMPASS</p>
<p>Disable use of the COMPASS (BeiDou) constellation.</p>
<p>CONS</p>
<p>Disable use of all constellations.</p>
<p>DEFMSG</p>
<p>Disable the default message set (/dev/msg) at 1Hz.</p>
<p>GALILEO</p>
<p>Disable use of the GALILEO constellation.</p>
<p>GLONASS</p>
<p>Disable use of the GLONASS constellation.</p>
<p>GPS</p>
<p>Disable use of the GPS constellation.</p>
<p>IPR</p>
<p>Disable all Integer Pseudo Range messages. These are [rx], [rc], [r1], [r2], [r3], [r5], [rl].</p>
<p>IRNSS</p>
<p>Disable use of the IRNSS constellation.</p>
<p>NMEA</p>
<p>Disable basic NMEA 4.1e messages at 4Hz. The messages are GBS, GGA, GSA, GST, GSV, RMC, VTG, and ZDA.</p>
<p>QZSS</p>
<p>Disable use of the QZSS constellation.</p>
<p>SBAS</p>
<p>Disable use of the SBAS constellation.</p>
<p>SNR</p>
<p>Disable all SNR messages, except [EC]. The messages disabled are: [E1], [E2], [E3], [E5], [El].</p> <p><b>-e OPTION</b></p>
<p>Enable an option in the GPS. Accepts one parameter, OPTION, the option to enable. <b>zerk</b> will exit after the GPS acknowledges the command, unless the <b>-W</b> is given. <b>-e</b> accepts the same OPTIONs as <b>-d</b>, except the action is to enable the option.</p>
<p><b>-f FILE</b></p>
<p>Connect to a file or device. Accepts one parameter, FILE, the file or device to open. Files are opened read-only. Character devices are opened read/write, unless the -r parameter is given. Requires the pyserial module.</p>
<p><b>-O OAF</b></p>
<p>Load an Option Authorization File (OAF) into the GPS. Accepts one parameter, OAF, command file to read. The OAF is just a special case of a '.jpo' (GREIS command file). -O will send any valid .jpo file to the GPS.</p>
<p><b>-p PRESET</b></p>
<p>Send a preset command the GPS. Accepts one parameter, PRESET, the name of the command to send. <b>zerk</b> will exit after the GPS acknowledges the command, unless the <b>-W</b> is given.</p><p>COLDBOOT</p>
<p>Coldboot the GPS.</p>
<p>CONS</p>
<p>Poll the enabled constellations.</p>
<p>DM</p>
<p>Disable all periodic GREIS messages.</p>
<p>ID</p>
<p>Poll the receiver ID.</p>
<p>IPR</p>
<p>Poll all Integer Pseudo Range messages. These are [rx], [rc], [r1], [r2], [r3], [r5], [rl].</p>
<p>OAF</p>
<p>Poll all OAF options.</p>
<p>RESET</p>
<p>Reset (reboot) the GPS.</p>
<p>SERIAL</p>
<p>Poll receiver serial number.</p>
<p>SNR</p>
<p>Poll all Signal to Noise Ratio (SNR) messages. [EC], [E1], [E2], [E3], [E5], [El].</p>
<p>VENDOR</p>
<p>Poll GPS vendor.</p>
<p>VER</p>
<p>Poll GPS version.</p> <p><b>-r</b></p>
<p>Read only. Do not send anything to the GPS.</p>
<p><b>-R RAW</b></p>
<p>Save all raw data from the GPS into the file RAW.</p>
<p><b>-S SPEED</b></p>
<p>Configure the GPS serial speed to SPEED bps.</p>
<p><b>-s SPEED</b></p>
<p>Set local serial port speed to SPEED bps. Default 115,200 bps.</p>
<p><b>-V</b></p>
<p>Print <b>zerk</b> version and exit.</p>
<p><b>-v VERBOSITY</b></p>
<p>Set verbosity level to VERBOSITY. Verbosity can be from 0 (very quiet), to 4 (very noisy). Default 2.</p>
<p><b>-W</b></p>
<p>Force waiting the entire wait time. No early exit for completion of <b>-d</b>, <b>-e</b> or <b>-p</b> command.</p>
<p><b>-w WAIT</b></p>
<p>Wait for WAIT seconds before exiting. Will exit early on command completion of <b>-d</b>, <b>-e</b> or <b>-p</b> command, unless <b>-W</b> is given. Default 2.0 second.</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>ENVIRONMENT</h2>
<p>Options can be placed in the ZERKOPTS environment variable. ZERKOPTS is processed before the CLI options.</p> <h2>EXAMPLES</h2>
<p>Print current Javad serial port of GPS connected to local running <b>gpsd</b>:</p>
 <pre> zerk -c &quot;print,/cur/term&quot;</pre> <p>Decode raw log file:</p>
 <pre>zerk -r -f greis-binary.log -v 2</pre> <p>Change GPS port speed of device on /dev/ttyAMA0 to 230,400 bps:</p>
 <pre>zerk -S 230400 -f /dev/ttyAMA0</pre> <p>Watch entire GPS reset cycle:</p>
 <pre>zerk -p RESET -v 2 -w 20 -W</pre> <p>Poll SVs Status:</p>
 <pre>zerk -W -w 2 -v 2 -c &quot;out,,jps/{CS,ES,GS,Is,WS,QS}&quot;</pre> <p>Dump <b>gpsd</b> data from remote server:</p>
 <pre>zerk -v 2 -w 5 server</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b>zerk</b> is written to conform to the official Javad documentation for the GREIS protocol. <i>GREIS Guide</i> &lt;https://www.javad.com/downloads/javadgnss/manuals/GREIS/GREIS_Reference_Guide.pdf&gt;.</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
