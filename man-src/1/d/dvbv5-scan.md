---
title: "dvbv5-scan(1)"
name: "dvbv5-scan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvbv5-scan/"
description: "dvbv5-scan – DVBv5 tool for frequency scanning"
---

<p>dvbv5-scan – DVBv5 tool for frequency scanning</p> <h2>SYNOPSIS</h2>
<pre><code>dvbv5-scan [OPTION]... initial-file</code></pre><h2>DESCRIPTION</h2>
<p>dvbv5-scan is a command line frequency scanning tool for digital TV services that is compliant with version 5 of the DVB API, and backward compatible with the older v3 DVB API.</p>
<p>dvbv5-scan uses by default the new channel/service file format that it is capable of supporting all types of Digital TV standards. It can also support the legacy format used by the legacy dvb-apps.</p>
<p>A single physical channel (also called as transponder) may have several virtual channels inside it, encapsulated via a MPEG Transport stream.</p>
<p>Those virtual channels are called as 'service' at the MPEG-TS terminology, and may have one or more audio, video and other types of elements inside it.</p>
<p>The dvbv5-scan goal is to scan for a list of physical channels/transponders and identify there the MPEG-TS services available.</p>
<p>The dvbv5-scan tool is smart enough to retrieve the information at the MPEG-TS Network Information Table (NIT) about other channels available on the stream.</p> <h2>OPTIONS</h2>
<dl> 
<dt>The following options are valid:</dt> 
 
<dt><b>-3</b>, <b>--dvbv3</b></dt> 
<dd>Force dvbv5-scan to use DVBv3 only.</dd> 
<dt><b>-a</b>, <b>--adapter</b>=<i>adapter#</i></dt> 
<dd>Use the given adapter. Default value: 0.</dd> 
<dt><b>-C</b>, <b>--cc</b>=<i>country_code</i></dt> 
<dd>Set the default country to be used by the MPEG-TS parsers, in ISO 3166-1 two letter code. If not specified, the default charset is guessed from the locale environment variables.</dd> 
<dt><b>-d</b>, <b>--demux</b>=<i>demux#</i></dt> 
<dd>Use the given demux. Default value: 0.</dd> 
<dt><b>-f</b>, <b>--frontend</b>=<i>frontend#</i></dt> 
<dd>Use the given frontend. Default value: 0.</dd> 
<dt><b>-F</b>, <b>--file-freqs-only</b></dt> 
<dd>Don't use the other frequencies discovered during scan. By default, dvbv5-scan will find new transponder/physical channels and add them at the internal frequency table it uses for scan. This option disables such feature.</dd> 
<dt><b>-G</b>, <b>--get_frontend</b></dt> 
<dd>Use data from get_frontend on the output file. By default, dvbv5-scan will repeat the same network parameters as found at the scan file. This should work fine if the output file will be used by the same frontend. However, if you intend to use the generated file on another frontend, or wants a faster tuner, this option can be used to store the actual detected parameters, instead of the ones that came from the source channel file.</dd> 
<dt><b>-I</b>, <b>--input-format</b>=<i>format</i></dt> 
<dd>Format of the input file. Please notice that caps is ignored. It can be:</dd>
</dl> <dl> 
<dt><i>channel</i> - for dvb-apps compatible channel file;</dt> 

</dl>
<p><i>zap</i> - for dvb-apps compatible zap file;</p>
<p><i>dvbv5</i> (default) - for the dvbv5 apps format.</p> <dl> 
<dt><b>-l</b>, <b>--lnbf</b>=<i>LNBf_type</i></dt> 
<dd>Type of LNBf to use 'help' lists the available ones.</dd> 
<dt><b>-N</b>, <b>--nit</b></dt> 
<dd>Use data from NIT table on the output file. By default, dvbv5-scan will repeat the same network parameters as found at the scan file. This should work fine if the output file will be used by the same frontend. However, if you intend to use the generated file on another frontend, or wants a faster tuner, this option can be used to store the parameters that are announced by the broadcaster via the MPEG-TS Network Information Table (NIT), instead of the ones that came from the source channel file.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>file</i></dt> 
<dd>output filename (default: <b>dvb_channel.conf</b>)</dd> 
<dt><b>-O</b>, <b>--output-format</b>=<i>format</i></dt> 
<dd>Output format:</dd>
</dl> <dl> 
<dt><i>channel</i> - for dvb-apps compatible channel file;</dt> 

</dl>
<p><i>zap</i> - for dvb-apps compatible zap file;</p>
<p><i>vdr</i> - for vdr compatible zap file;</p>
<p><i>dvbv5</i> (default) - for the dvbv5 apps format.</p> <dl> 
<dt><b>-p</b>, <b>--parse-other-nit</b></dt> 
<dd>Parse the other NIT/SDT tables that could be found mainly on some DVB-C carriers.</dd> 
<dt><b>-S</b>, <b>--sat_number</b>=<i>satellite_number</i></dt> 
<dd>Satellite number. Used only on satellite delivery systems. If not specified, disable DISEqC satellite switch.</dd> 
<dt><b>-T</b>, <b>--timeout-multiply</b>=<i>factor</i></dt> 
<dd>Multiply the scan lock wait time and MPEG-TS table parsing by this factor.</dd> 
<dt><b>-U</b>, <b>--freq_bpf</b>=<i>frequency</i></dt> 
<dd>SCR/Unicable band-pass filter frequency to use, in kHz. Used only on satellite delivery systems.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be (very) verbose. Useful to check if the MPEG-TS is happenning fine. This option can be used multiple times to increase verbosity.</dd> 
<dt><b>-w</b>, <b>--lna</b>=<i>LNA</i></dt> 
<dd>Enable, disable or put LNA power in auto mode. Not all frontends support it. Valid values are:</dd>
</dl> <dl> 
<dt> <br/> 0 - disable</dt> 
 
<dt> <br/> 1 - enable</dt> 
 
<dt>-1 - auto</dt> 

</dl> <dl> 
<dt><b>-W</b>, <b>--wait</b>=<i>time</i></dt> 
<dd>Adds additional wait time for DISEqC command completion.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Outputs the usage help.</dd> 
<dt><b>--usage</b></dt> 
<dd>Gives a short usage message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Prints the program version.</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
 <h3>NOTE</h3>
<p>If both <b>--nit</b> and <b>--get_frontend</b> options are used at the same time, the <b>--nit</b> parameters will be applied after the ones that the frontend detected.</p> <h2>EXIT STATUS</h2>
<p>On success, it returns 0.</p> <h2>EXAMPLE</h2>
<pre>$ <b>dvbv5-scan /usr/share/dvbv5/dvb-c/the-brownfox</b>
Scanning frequency #1 573000000
Lock   (0x1f) Quality= Good Signal= 100.00% C/N= -13.80dB UCB= 0 postBER= 3.14x10^-3 PER= 0
Service The, provider (null): digital television
Service Quick, provider BrownFox: digital television
Service Brown, provider (null): digital television
Service Jumps, provider (null): digital television
…
Service Dog, provider (null): digital television
New transponder/channel found: #2: 579000000
…
New transponder/channel found: #39: 507000000</pre>
<p>The scan process will then scan the other 38 discovered new transponders, and generate a dvb_channel.conf with several entries with will have not only the physical channel/transponder info, but also the Service ID, and the corresponding audio/video/other program IDs (PID), like:</p>

<pre>[Quick]
        SERVICE_ID = 5
        VIDEO_PID = 288
        AUDIO_PID = 289
        FREQUENCY = 573000000
        MODULATION = QAM/256
        INVERSION = OFF
        SYMBOL_RATE = 5247500
        INNER_FEC = NONE
        DELIVERY_SYSTEM = DVBC/ANNEX_A</pre> <h2>BUGS</h2>
<p>Report bugs to <b>Linux Media Mailing List &lt;linux-media@vger.kernel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2014 by Mauro Carvalho Chehab.</p>
<p>License GPLv2: GNU GPL version 2 &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
