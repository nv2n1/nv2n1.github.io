---
title: "dvb-fe-tool(1)"
name: "dvb-fe-tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvb-fe-tool/"
description: "dvb-fe-tool – DVBv5 tool for frontend settings inspect/change"
---

<p>dvb-fe-tool – DVBv5 tool for frontend settings inspect/change</p> <h2>SYNOPSIS</h2>
<pre><code>dvb-fe-tool [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>dvbv5-fe-tool is a command line tool for digital TV services that is compliant with version 5 of the DVB API, and backward compatible with the older v3 DVB API.</p>
<p>dvb-fe-tool is a tool to inspect and change the tuning parameters directly at the Digital TV frontend. If called without any parameter, it will show the device capabilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The following options are valid:</dt> 
 
<dt><b>-3</b>, <b>--dvbv3</b></dt> 
<dd>Use DVBv3 only</dd> 
<dt><b>-a</b>, <b>--adapter</b>=<i>ADAPTER</i></dt> 
<dd>Digital TV adapter to use. Default: 0.</dd> 
<dt><b>-A</b>, <b>--acoustical</b></dt> 
<dd>beeps if signal quality is good. Also enables femon mode. Please notice that console beep should be enabled on your wm.</dd> 
<dt><b>-d</b>, <b>--set-delsys</b>=<i>PARAMS</i></dt> 
<dd>Sets delivery system to the one specified at <i>PARAMS</i>. use <i>help</i> to show all supported delivery systems.</dd> 
<dt><b>-f</b>, <b>--frontend</b>=<i>FRONTEND</i></dt> 
<dd>Digital TV frontend to use. Default: 0.</dd> 
<dt><b>-g</b>, <b>--get</b></dt> 
<dd>Gets frontend parameters.</dd> 
<dt><b>-m</b>, <b>--femon</b></dt> 
<dd>Monitors the frontend locking status and the available statistics for a frontend that it is already being streaming via some other application. This opens the frontend on read-only mode.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enables debug messages.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Outputs the usage help.</dd> 
<dt><b>--usage</b></dt> 
<dd>Gives a short usage message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0.</p> <h2>EXAMPLES</h2>
 <h3>Showing device capabilities</h3>
<p>This is the default behavior. It will open the frontend and show what capabilities it supports and what's the version of the DVB API.</p>

<pre>$ <b>dvb-fe-tool</b>
Device DRXK DVB-C DVB-T (/dev/dvb/adapter0/frontend0) capabilities:
     CAN_FEC_1_2
     CAN_FEC_2_3
     CAN_FEC_3_4
     CAN_FEC_5_6
     CAN_FEC_7_8
     CAN_FEC_AUTO
     CAN_GUARD_INTERVAL_AUTO
     CAN_HIERARCHY_AUTO
     CAN_INVERSION_AUTO
     CAN_MUTE_TS
     CAN_QAM_16
     CAN_QAM_32
     CAN_QAM_64
     CAN_QAM_128
     CAN_QAM_256
     CAN_RECOVER
     CAN_TRANSMISSION_MODE_AUTO
DVB API Version 5.10, Current v5 delivery system: DVBC/ANNEX_A
Supported delivery systems:
    [DVBC/ANNEX_A]
     DVBC/ANNEX_C
     DVBT</pre> <h3>Setting the delivery system</h3>
<p>Some devices (like the above example) supports multiple delivery systems. Older DVB applications might not be able to switch from one delivery system to another one, as this feature were added only on DVB API version 5.5.</p>
<p>This feature allows one to use those legacy applications.</p>

<pre>$ <b>dvb-fe-tool -d dvbc/annex_c</b>
Changing delivery system to: DVBC/ANNEX_C</pre> <h3>Getting the current frontend settings</h3>
<p>The tool can also be used to get the current settings. In this case, it will open the frontend at read-only mode, allowing it to be called while some other digital TV application is running.</p>

<pre>$ <b>dvb-fe-tool -g</b>
FREQUENCY = 573000000
MODULATION = QAM/256
INVERSION = AUTO
SYMBOL_RATE = 5217000
INNER_FEC = NONE
DELIVERY_SYSTEM = DVBC/ANNEX_A</pre> <h3>Monitoring the frontend</h3>
<p>The dvb-fe-tool can also be used to monitor a DVB frontend statistics without touching on the device, using the --femon (or -m) parameter. The typical usage is to be able to read the statistics while some other DVB program or application is in use.</p>
<p>On this mode, it will keep printing the frontend statistics on every second, until the program is aborted with CTRL-C:</p>
<p>For example, while dvbv5-zap is tuning some channel, it will produce:</p>

<pre>$ <b>dvb-fe-tool --femon</b>
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.40dB UCB= 370 postBER= 28.0x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.80dB UCB= 370 postBER= 25.3x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.30dB UCB= 370 postBER= 25.7x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.30dB UCB= 370 postBER= 28.4x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.50dB UCB= 370 postBER= 26.5x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.50dB UCB= 370 postBER= 26.9x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.20dB UCB= 370 postBER= 28.6x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.70dB UCB= 370 postBER= 26.7x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.80dB UCB= 370 postBER= 23.3x10^-6 PER= 0
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= 36.50dB UCB= 370 postBER= 26.7x10^-6 PER= 0</pre>
<p>If the standard error device is the console, the messages will be colored according with the signal quality.</p>
<p>The presented statistics types and unities will depend on the ones that the hardware you're using support. So, it may vary from hardware to hardware.</p>
<p>On this mode, it also supports to output an audible signal if the quality is good, using the '-A' parameter.</p>
<p>Please notice that, on modern Linux systems, the system audio should be enabled at your window manager and the audio theme should be set to produce an audio when BELL (<i>character</i>) is sent to the terminal.</p> <h3>NOTE:</h3>
<p>C/N on the above stats means Carrier to Noise ratio. This is the Signal to Noise ratio measured at the pilot carrier or just the Signal to Noise ratio for modulation types where just one carrier is used, like DVB-C or DVB-S.</p> <h2>BUGS</h2>
<p>Report bugs to <b>Linux Media Mailing List &lt;linux-media@vger.kernel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2014 by Mauro Carvalho Chehab.</p>
<p>License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
