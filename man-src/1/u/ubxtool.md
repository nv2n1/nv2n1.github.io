---
title: "ubxtool(1)"
name: "ubxtool"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubxtool/"
description: "ubxtool – u-blox tool"
---

<p>ubxtool – u-blox tool</p> <h2>SYNOPSIS</h2>
<p>ubxtool [OPTIONS} [server[:port[:device]]]</p><p>ubxtool -h</p><p>ubxtool -V</p><h2>DESCRIPTION</h2>
<p><b>ubxtool</b> is a tool for u-blox GPS. If you do not have a u-blox GPS then you can stop reading now.</p>
<p>This tool operates with your u-blox GPS at a very low level. To understand <b>ubxtool</b> you must first be familiar with your u-blox GPS and the documentation for the u-blox binary protocol. The u-blox protocol varies greatly depending on GPS model and firmware revision. Use the u-blox documentation for your model and firmware.</p>
<p><b>ubxtool</b> can decode common u-blox binary messages, poll the GPS status, enable and disable GPS features, and send user generated commands to the GPS. It can read binary messages from a file. It can read and write directly through a serial device, or through a running <b>gpsd</b> instance.</p>
<p><b>ubxtool</b> does not require root privileges, except maybe to access the serial port in direct access mode (<b>-f FILE</b>). It will run fine as root. Running under sudo will cause loss of functionality.</p> <h2>OPTIONS</h2>
<p>The program accepts the following options:</p>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Makes <b>ubxtool</b> print a usage message and exit. Use with <b>-v 2</b> to see all enable/disable and preset values. Use with <b>-v 3</b> to additionally see all configuration items (long).</p>
<p><b>-c COMMAND</b>, <b>--command COMMAND</b></p>
<p>Send a command to the GPS. Accepts one parameter, COMMAND, a comma-separated list of hexadecimal bytes specifying the class, the ID, and any needed payload. The header, length, and checksum are added automatically.</p>
<p><b>--device DEVICE</b></p>
<p>The DEVICE on the <b>gpsd</b> to connect to. Defaults to all.</p>
<p><b>-d OPTION</b>, <b>--disable OPTION</b></p>
<p>Disable an option in the GPS. Accepts one parameter, OPTION, the option to disable. Run &quot;ubxtool -h -v 2&quot; to see all possible OPTIONs. A few possible OPTIONs are:</p><p>BEIDOU</p>
<p>Disable use of the BeiDou (COMPASS) constellation.</p>
<p>BINARY</p>
<p>Disable sending of the basic binary messages.</p>
<p>ECEF</p>
<p>Disable sending of ECEF binary messages.</p>
<p>GALILEO</p>
<p>Disable use of the GALILEO constellation.</p>
<p>GLONASS</p>
<p>Disable use of the GLONASS constellation.</p>
<p>GPS</p>
<p>Disable use of the GPS and QZSS constellations.</p>
<p>NED</p>
<p>Disable sending of NED binary messages. UBX-NAV-VELNED and UBX-NAV-RELPOSNED.</p>
<p>NMEA</p>
<p>Disable sending basic NMEA messages. The messages are GBS, GGA, GSA, GGL, GST, GSV, RMC, VTG, and ZDA.</p>
<p>PPS</p>
<p>Disable TIMEPULSE 0.</p>
<p>RAWX</p>
<p>Disable sending of the UBX-RXM-RAWX messages.</p>
<p>SBAS</p>
<p>Disable use of the SBAS constellation.</p>
<p>SFRBX</p>
<p>Disable use of the SFRBX messages.</p>
<p>SURVEYIN</p>
<p>Disable survey-in mode with TMODE2.</p>
<p>TP</p>
<p>Disable sending UBX-TIM-TP.</p> <p><b>-e OPTION</b>, <b>--enable OPTION</b></p>
<p>Enable an option in the GPS. Accepts one parameter, OPTION, the option to enable. <b>-e</b> accepts the same OPTIONs as <b>-d</b>, except the action is to enable the option.</p>
<p><b>-f FILE</b>, <b>--file FILE</b></p>
<p>Connect directly to a file or device. Accepts one parameter, FILE, the file or device to open. Files are opened read-only. Character devices are opened read/write, unless the <b>-r</b> parameter is given. Requires the pyserial module.</p>
<p><b>-g ITEM,LAYER,POSITION,END</b>, <b>--getitem ITEM,LAYER,POSITION,END</b></p>
<p>Get the value of ITEM from LAYER, starting at POSITION, up to END key/value pairs (UBX-CFG-VALGET). All parameters past ITEM are optional and decimal. If LAYER is absent, then layers 0, 1, 2 and 7 are all requested. See the section on CONFIGURATION ITEMS</p>
<p><b>--host HOST</b></p>
<p>Connect to the <b>gpsd</b> on HOST (server). Defaults to localhost.</p>
<p><b>-i port</b>, <b>--portid port</b></p>
<p>Specifies port ID # (interface) for port-related commands such as UBX_CFG-PRT.</p>
<p><b>-p PRESET</b>, <b>--preset PRESET</b></p>
<p>Send a preset command to the GPS. Usually accepts one parameter, PRESET, the name of the command to send. A few PRESETS, like LOG-FINDTIME, accept additional comma separated parameters. More than one -p may be used.</p>
<p>Only the common PRESETS are shown here. To see the full list, including optional parameters, run &quot;ubxtool -h -v 2&quot;.</p>
<p>COLDBOOT</p>
<p>Coldboot the GPS (UBX-CFG-RST).</p>
<p>HOTBOOT</p>
<p>Hotboot the GPS (UBX-CFG-RST).</p>
<p>MODEL,model</p>
<p>Configure the Dynamic Platform Model to model. (UBX-CFG-NAV5). Model is the decimal number of the desired mode.</p>
<p>PMS</p>
<p>Set power management settings (UBX-CFG-PMS). &quot;PMS,pow&quot; where pow is powerSetupValue.</p>
<p>RATE</p>
<p>Set measurement and nav rate (UBX-CFG-RATE). &quot;RATE,meas,nav&quot; meas is the measRate in milli seconds. The nav argument is the navRate in cycles and defaults to 1.</p>
<p>RESET</p>
<p>Reset configuration to defaults (UBX-CFG-CFG).</p>
<p>SAVE</p>
<p>Save current configuration (UBX-CFG-CFG).</p>
<p>MON-RESETODO</p>
<p>Reset the odometer (UBX-MON-RESETODO).</p>
<p>MON-VER</p>
<p>Poll GPS version (UBX-MON-VER).</p>
<p>WARMBOOT</p>
<p>Warmboot the GPS (UBX-CFG-RST).</p>
<p>Most PRESET parameters are simple poll commands. They merely poll the GPS to respond with the associated message. For example &quot;ubxtool -p CFG-GNSS&quot; asks the GPS to respond with a UBX-CFG-GNSS message describing the current GNSS configuration. Increase the verbosity of the output by adding the &quot;-v 2&quot; or &quot;-v 3&quot; options.</p>
<p><b>--port PORT</b></p>
<p>Use PORT to connect to <b>gpsd</b>. Defaults to 2947.</p>
<p><b>-P protver</b>, <b>--protver protver</b></p>
<p>Sets the protocol version to use for sending commands. Minimum 6 (Antaris 4). Use &quot;ubxtool -p MON-VER&quot; to see the version your receiver supports. Many newer u-blox receivers will fail silently or oddly if this is not set correctly. Default 10 (u-blox 5).</p>
<p><b>-r</b>, <b>-readonly</b></p>
<p>Read only. Do not send anything to the GPS.</p>
<p><b>-R RAW</b>, <b>--rawfile RAW</b></p>
<p>Save all raw serial data received from the GPS into the file RAW.</p>
<p><b>-s SPEED</b>, <b>--inspeed SPEED</b></p>
<p>Set local serial port speed to SPEED bps. Default 9,600 bps.</p>
<p><b>-S SPEED</b>, <b>--setspeed SPEED</b></p>
<p>Set the GPS serial port speed to SPEED bps.</p>
<p><b>-t</b>, <b>--timestamp</b></p>
<p>Timestamp decoded messages with seconds since the epoch. Use it twice and also get UTC time.</p>
<p><b>-v VERBOSITY</b>, <b>--verbosity VERBOSITY</b></p>
<p>Set verbosity level to VERBOSITY. Verbosity can be from 0 (very quiet), 2 (decode messages), to 4 (very noisy). Default 1.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print <b>ubxtool</b> version and exit.</p>
<p><b>-w WAIT</b>, <b>--wait WAIT</b></p>
<p>Wait for WAIT seconds before exiting. Use 0 to wait forever. Default 2 seconds.</p>
<p><b>-x ITEM,LAYERS</b>, <b>--delitem ITEM,LAYERS</b></p>
<p>Delete the value of ITEM name from LAYERS. The bit map LAYERS is optional. By default, delete in both the BBR and FLASH layers in the receiver (UBX_CFG-VALDEL). Returning to the receiver default for that item. See the section on CONFIGURATION ITEMS</p>
<p><b>-z ITEM,VAL,LAYERS</b>, <b>--setitem ITEM,VAL,LAYERS</b></p>
<p>Set the value of ITEM name to VAL in LAYERS in the GPS (UBX-CFG-VALSET). VAL and the bit mask LAYERS are decimal. &quot;,LAYERS&quot; is optional. The default LAYERS are RAM and FLASH. See the section on CONFIGURATION ITEMS</p> <h2>ARGUMENTS</h2>
<p>By default, clients collect data from the local <b>gpsd</b> daemon running on localhost, using the default GPSD port 2947. The optional argument to any client may override this behavior: <b>[server[:port[:device]]]</b></p>
<p>For further explanation, and examples, see the <b>ARGUMENTS</b> section in the <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1) man page</p> <h2>CONFIGURATION ITEMS</h2>
<p>Configuring u-blox GPS with the traditional configuration messages is fraught with problems. Many configuration messages interact in odd ways. Something as simple as changing the serial port speed requires you to read the current configuration using UBX-CFG-PRT for the proper port, merging in the change, the writing back the changed UBX-CFG-PRT message. Or just guessing at the current configuration and overwriting it all.</p>
<p>The u-blox 9 series, protocol version 27+, tries, but does not completely succeed, to solve the problem with Configuration Items. If your GPS does not support protocol version 27+, then this section does not apply to you.</p>
<p>Most of the configuration variables in the GPS have been assigned a 32-bit Key ID. Each Key references one specific value. A typical receiver may have over 1,100 Key IDs. Each Key ID has been assigned a Key Name. Most of the Key Names are documented by u-blox and supported by <b>ubxtool</b>. To see all the Key Name understood by <b>ubxtool</b> run: &quot;ubxtool -h -v 3&quot;.</p>
<p>To get the value related to an item, use &quot;-g ITEM&quot;.</p>
<p>To reset the value related to an item to it default value, use &quot;-x ITEM&quot;.</p>
<p>To set an ITEM name to a value, use &quot;-z ITEM,VAL&quot;.</p>
<p>If you only want to set an ITEM in one layer, use &quot;-z ITEM,VAL,LAYER&quot;.</p>
<p>See the EXAMPLES section for concrete examples.</p> <h2>EXAMPLES</h2>
<p>All examples assume that UBXOPTS is set with the protocol version of your receiver. Be sure to replace the &quot;-P 18&quot; with your correct prototype version.</p>
 <pre>export UBXOPTS=&quot;-P 18&quot;</pre> <p>Dump configuration and status of the GNSS recceiver. The &quot;-w 4&quot; is to provide extra time for the operations to complete.</p>
 <pre>ubxtool -p CONFIG -p STATUS -w 4 -v 2</pre> <p>Decode raw log file:</p>
 <pre>ubxtool -r -f ublox-neo-m8n.log</pre> <p>Change GPS port speed of device on /dev/ttyAMA0 to 230,400 bps:</p>
 <pre>ubxtool -S 230400 -f /dev/ttyAMA0</pre> <p>Watch entire GPS reset cycle, include $GPTXT messages:</p>
 <pre>ubxtool -p COLDBOOT -w 20 -v 2</pre> <p>Poll Enabled Constellations:</p>
 <pre>ubxtool -p CFG-GNSS</pre> <p>Dump <b>gpsd</b> data from a remote server named x.example.com:</p>
 <pre>ubxtool -w 5 x.example.com</pre> <h3>CFG-TP5</h3>
<p>Some of the &quot;-p&quot; and &quot;--preset&quot; commands can take multiple options. One of these is &quot;--preset CFG-TP5&quot;.</p>
<p>Synopsis:</p>
 <pre>-p CFG-TP5,[tpIdx = 0],[antCableDelay = 2],[rfGroupDelay = 0],[freqPeriod = 1000000],[freqPeriodLock = 1000000],[pulseLenRatio = 0],[pulseLenRatioLock = 100000],[userConfigDelay = 0],[flags = 0x77]</pre> <p>Leave a positional parameter empty for it to take the default value.</p>
<p>To set the pulse period to 0.25 s and its length to 0.1 s:</p>
 <pre>$ ubxtool -p CFG-TP5,,,,250000,250000,100000,100000</pre> <p>To set the pulse period to 0.1 s and length to 0.1 s in the presence of lock:</p>
 <pre>$ ubxtool -p CFG-TP5,,,,,100000,,50000</pre> <h3>Version 27+ examples</h3>
<p>The following examples require a GPS supporting protocol 27 or greater. Be sure to set your protocol version first:</p>
 <pre>    export UBXOPTS=&quot;-P 32&quot;</pre> <p>To check the current dynamic model, change it to 6 (AIR1, Airborne with &lt;1g acceleration), revert to the default setting, and verify the faults was restored.</p>
 <pre>$ ubxtool -g CFG-NAVSPG-DYNMODEL
[...]
UBX-CFG-VALGET:
 version 1 layer 0 reserved 0,0
  layers (ram)
    item CFG-NAVSPG-DYNMODEL/0x20110021 val 2
[...]
$ ubxtool -z CFG-NAVSPG-DYNMODEL,6
[...]
UBX-ACK-ACK:
 ACK to Class x6 (CFG) ID x8a (VALSET)
[...]
$ ubxtool -g CFG-NAVSPG-DYNMODEL
[...]
UBX-CFG-VALGET:
 version 1 layer 0 reserved 0,0
  layers (ram)
    item CFG-NAVSPG-DYNMODEL/0x20110021 val 6
[...]
$ ubxtool -x CFG-NAVSPG-DYNMODEL
[...]
UBX-ACK-ACK:
 ACK to Class x6 (CFG) ID x8c (VALDEL)
[...]
$ ubxtool -g CFG-NAVSPG-DYNMODEL
[...]
UBX-CFG-VALGET:
 version 1 layer 0 reserved 0,0
  layers (ram)
    item CFG-NAVSPG-DYNMODEL/0x20110021 val 6</pre> <p>Notice that the current DYNMODEL stayed at 6 (AIR1). The &quot;-x&quot; only affects the saved setting, not the current setting. To change the current setting you must set it with &quot;-z&quot;.</p>
<p>Getting all the Configuration Items in a group one by one could be very tedious. VAL-GET allows you to wild card the item number and dump all the items in a group. To get all the CFG-TP items in ram, the currently active ones, you can do this:</p>
 <pre>$ ubxtool -g CFG-TP,0
[...]
UBX-CFG-VALGET:
 version 1 layer 0 position 0
  layers (ram)
    item CFG-TP-TP1_ENA/0x10050007 val 1
    item CFG-TP-SYNC_GNSS_TP1/0x10050008 val 1
    item CFG-TP-USE_LOCKED_TP1/0x10050009 val 1
[...]</pre> <p>The truly masochistic can dump all the Configuration Items by wildcarding the group. Dumping all 1,000+ of them, 64 at a time, could still be tedious. The -g parameter optionally allows you to specify the starting position to get from, as well as the ending position. To get all the known, and unknown, items supported by the receiver that are currently in ram:</p>
 <pre>$ ubxtool -g CFG,0,0,1200 | fgrep &quot;item CFG-&quot;
    item CFG-1-1/0x10010001 val 0
    item CFG-1-1/0x10010101 val 0
    item CFG-4-1/0x10040001 val 1
    item CFG-4-2/0x10040002 val 0
    item CFG-4-3/0x10040003 val 0
    item CFG-4-4/0x10040004 val 0
    item CFG-4-9/0x10040009 val 0
    item CFG-TP-TP1_ENA/0x10050007 val 1
    item CFG-TP-SYNC_GNSS_TP1/0x10050008 val 1
[...]</pre> <p>Changing CFG,0,0,1200 to CFG,7,0,1200 would instead dump all the configuration defaults, from the Default layer (7).</p> <h2>ENVIRONMENT</h2>
<p>Options can be placed in the UBXOPTS environment variable. UBXOPTS is processed before the CLI options.</p> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b>ubxtool</b> is written to conform to the official u-blox documentation for the u-blox binary protocol. <i></i> &lt;https://www.u-blox.com/en/product-resources&gt;</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/1-gpsctl/">gpsctl</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>This file is Copyright 2013 by the GPSD project <br/> SPDX-License-Identifier: BSD-2-clause</p> <h2>AUTHOR</h2>
<p>Gary E. Miller</p>
