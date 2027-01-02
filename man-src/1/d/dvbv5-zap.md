---
title: "dvbv5-zap(1)"
name: "dvbv5-zap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvbv5-zap/"
description: "dvbv5-zap – DVBv5 tool for service tuning"
---

<p>dvbv5-zap – DVBv5 tool for service tuning</p> <h2>SYNOPSIS</h2>
<p>dvbv5-zap [OPTION]... channel-name</p><pre><code>dvbv5-zap [OPTION]... frequency-name (for monitor or all PIDs mode)</code></pre><h2>DESCRIPTION</h2>
<p>dvbv5-zap is a command line tuning tool for digital TV services that is compliant with version 5 of the DVB API, and backward compatible with the older v3 DVB API.</p>
<p>dvbv5-zap uses by default a new channel/service file format that it is capable of supporting all types of Digital TV standards. It can also support the legacy format used by the legacy dvb-apps.</p>
<p>The dvbv5-zap tool can be used on several different modes, depending on the parameters used.</p>
<p>Please note that, in order to be able to use it in record mode, where both the audio and video Packet IDs (PIDs) are output to a dvr record node, the input file should contain the PIDs, e. g. they should have been produced by a digital TV zap application like dvbv5-zap.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--channels</b>= <b>channel-name-file</b></dt> 
<dd>Read channels list from 'file'. Defaults to <b>~/.tzap/channels.conf</b>.</dd> 
<dt><b>-3</b>, <b>--dvbv3</b></dt> 
<dd>Force dvbv5-zap to use DVBv3 only. Useful to test if the legacy API support is working.</dd> 
<dt><b>-a</b>, <b>--adapter</b>=<i>adapter#</i></dt> 
<dd>Use the given adapter. Default value: 0.</dd> 
<dt><b>-A</b>, <b>--audio_pid</b>=<i>audio_pid#</i></dt> 
<dd>Select a different audio Packet ID (PID). The default is to use the first audio PID found at the <b>channel-name-file</b>.</dd> 
<dt><b>-C</b>, <b>--cc</b>=<i>country_code</i></dt> 
<dd>Set the default country to be used by the MPEG-TS parsers, in ISO 3166-1 two letter code. If not specified, the default charset is guessed from the locale environment variables.</dd> 
<dt><b>-d</b>, <b>--demux</b>=<i>demux#</i></dt> 
<dd>Use the given demux. Default value: 0.</dd> 
<dt><b>-f</b>, <b>--frontend</b>=<i>frontend#</i></dt> 
<dd>Use the given frontend. Default value: 0.</dd> 
<dt><b>-I</b>, <b>--input-format</b>=<i>format</i></dt> 
<dd>Format of the input file. Please notice that caps is ignored. It can be:</dd>
</dl> <dl> 
<dt><i>channel</i> - for dvb-apps compatible channel file;</dt> 

</dl>
<p><i>zap</i> - for dvb-apps compatible zap file;</p>
<p><i>dvbv5</i> (default) - for the dvbv5 apps format.</p> <dl> 
<dt><b>-l</b>, <b>--lnbf</b>=<i>LNBf_type</i></dt> 
<dd>Type of LNBf to use 'help' lists the available ones.</dd> 
<dt><b>-L</b>, <b>--search</b>=<i>string</i></dt> 
<dd>Search/look for a string inside the traffic. Used only on monitor mode.</dd> 
<dt><b>-m</b>, <b>--monitor</b></dt> 
<dd>Enable monitor mode. On this mode, it will monitor de DVB traffic for all Packet IDs (PIDs) received by the device, showing the Packet IDs (optionally filtered by a <i>string</i>), and presenting some traffic statistics: number of packets per second, number of Kbytes per second and total traffic. Those statistics are shown per PID and the total per MPEG-TS.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>file</i></dt> 
<dd>Output filename. If specified, it will output the content of the MPEG-TS into the file with the first video PID and the first audio PID (or the one specified by <i>audio_pid#</i>). Use <b>-o</b> - for directing the output to <b>stdout</b>.</dd> 
<dt><b>-p</b>, <b>--pat</b></dt> 
<dd>Add PAT and PMT MPEG-TS tables to TS recording (implies <b>-r)</b>.</dd> 
<dt><b>-P</b>, <b>--all-pids</b></dt> 
<dd>Don't filter any pids. Instead, outputs all of them.</dd> 
<dt><b>-r</b>, <b>--record</b></dt> 
<dd>Sets up the /dev/dvb/adapter<i>adapter#</i>/dvr0 for MPEG-TS record.</dd> 
<dt><b>-s</b>, <b>--silence</b></dt> 
<dd>Increases silence (can be used more than once).</dd> 
<dt><b>-S</b>, <b>--sat_number</b>=<i>satellite_number</i></dt> 
<dd>Satellite number. Used only on satellite delivery systems. If not specified, disable DISEqC satellite switch.</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>seconds</i></dt> 
<dd>Amount of seconds to keep the tool running for zapping and for recording. Useful if you want to record a program that you know its duration.</dd> 
<dt><b>-U</b>, <b>--freq_bpf</b>=<i>frequency</i></dt> 
<dd>SCR/Unicable band-pass filter frequency to use, in kHz. Used only on satellite delivery systems.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose. Useful to check if the MPEG-TS is happenning fine. This option can be used multiple times to increase verbosity.</dd> 
<dt><b>-V</b>, <b>--video_pid</b>=<i>video_pid#</i></dt> 
<dd>video pid program to use (default 0)</dd> 
<dt><b>-w</b>, <b>--lna</b>=<i>LNA</i></dt> 
<dd>Enable, disable or put LNA power in auto mode. Not all frontends support it. Valid values are:</dd>
</dl> <dl> 
<dt> <br/> 0 - disable</dt> 
 
<dt> <br/> 1 - enable</dt> 
 
<dt>-1 - auto</dt> 

</dl> <dl> 
<dt><b>-W</b>, <b>--wait</b>=<i>time</i></dt> 
<dd>Adds additional wait time for DISEqC command completion.</dd> 
<dt><b>-x</b>, <b>--exit</b></dt> 
<dd>Exit after tuning.</dd> 
<dt><b>-X</b>, <b>--low_traffic</b></dt> 
<dd>Also shows DVB traffic with less than 1 packet per second. Used only in monitor mode.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Outputs the usage help.</dd> 
<dt><b>--usage</b></dt> 
<dd>Gives a short usage message.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0.</p> <h2>EXAMPLES</h2>
 <h3>Recording a channel</h3>
<p>The typical use is to tune into a channel and put it into record mode:</p>

<pre>$ <b>dvbv5-zap -c dvb_channel.conf 'music' -r</b>
using demux '/dev/dvb/adapter0/demux0'
reading channels from file 'dvb_channel.conf'
service has pid type 05: 204
tuning to 573000000 Hz
audio pid 104
dvb_set_pesfilter 104
Lock (0x1f) Quality= Good Signal= 100.00% C/N= -13.80dB UCB= 70 postBER= 3.14x10^-3 PER= 0
DVR interface '/dev/dvb/adapter0/dvr0' can now be opened</pre>
<p>The channel can be watched by playing the contents of the DVR interface, with some player that recognizes the MPEG-TS format.</p>
<p>For example, this audio-only channel can be played with mplayer:</p>

<pre>$ <b>mplayer -cache 800 /dev/dvb/adapter0/dvr0</b>
MPlayer SVN-r37077-4.8.2 (C) 2000-2014 MPlayer Team
TS file format detected.
NO VIDEO! AUDIO MPA(pid=104) NO SUBS (yet)!  PROGRAM N. 0
==================================================================
Opening audio decoder: [mpg123] MPEG 1.0/2.0/2.5 layers I, II, III
AUDIO: 48000 Hz, 2 ch, s16le, 192.0 kbit/12.50% (ratio: 24000-&gt;192000)
Selected audio codec: [mpg123] afm: mpg123 (MPEG 1.0/2.0/2.5 layers I, II, III)
==================================================================
AO: [alsa] 48000Hz 2ch s16le (2 bytes per sample)
Video: no video
Starting playback...</pre> <h3>Monitoring a channel</h3>
<p>The dvbv5-zap tool can also be used to monitor a DVB channel:</p>

<pre>$ <b>dvbv5-zap -c dvb_channel.conf 573000000 -m</b>
using demux '/dev/dvb/adapter0/demux0'
reading channels from file 'dvb_channel.conf'
service has pid type 05:  204
tuning to 573000000 Hz
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= -13.90dB UCB= 384 postBER= 96.8x10^-6 PER= 0
  dvb_set_pesfilter to 0x2000
PID     FREQ    SPEED   TOTAL
0000    9.88 p/s        14.5 Kbps       1 KB
0001    1.98 p/s        2.9 Kbps        376 B
0010    18.77 p/s       27.6 Kbps       3 KB
0011    48.42 p/s       71.1 Kbps       8 KB
0012    1455.53 p/s     2137.8 Kbps     270 KB
…
1fff    1033.60 p/s     1518.1 Kbps     192 KB
TOT     25296.44 p/s    37154.2 Kbps    4700 KB
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= -13.90dB UCB= 384 postBER= 96.8x10^-6 PER= 0</pre> <h2>BUGS</h2>
<p>Report bugs to <b>Linux Media Mailing List &lt;linux-media@vger.kernel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2014 by Mauro Carvalho Chehab.</p>
<p>License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
