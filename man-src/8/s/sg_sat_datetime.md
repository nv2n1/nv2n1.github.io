---
title: "sg_sat_datetime(8)"
name: "sg_sat_datetime"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_sat_datetime/"
description: "sg_sat_datetime – report or set date and time on a ATA device"
---

<p>sg_sat_datetime – report or set date and time on a ATA device</p> <h2>SYNOPSIS</h2>
<pre><code>sg_sat_datetime [--dma] [--elapsed] [--format] [--help] [--hex] [--milliseconds=MS] [--readonly] [--seconds=SECS] [--srep] [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SET DATE &amp; TIME EXT or READ LOG [DMA] EXT command to the ATA <i>DEVICE</i> to set the date and time or read it from the Device Statistics log address(04h), General Statistics page (01h). These commands are found in the ATA Command Set (ACS-5) standard. ATA commands are sent using ATA PASS-THROUGH SCSI commands.</p>
<p>If either the <i>--milliseconds=MS</i> or <i>--seconds=SECS</i> option is given (and both can't be given) then the SET DATE &amp; TIME command is sent. Otherwise, the READ LOG EXT command, or if the --dma option is used, the READ LOG DMA EXT command is sent to the device.</p>
<p>The date and time is sent and received from the <i>DEVICE</i> generally as the number of milliseconds since the epoch of 1970-01-01 00:00:00 UTC and is held in a 48 bit unsigned integer. That same epoch is used by Unix machines, but they usually hold the number of seconds since that epoch. The Unix date command and especially its &quot;+%s&quot; format is useful in converting to and from timestamps and more humanly readable forms. See the EXAMPLES section below. If the date and time is not set after power-on reset, the value is the same as the device power-on hours in milliseconds.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-d</b>, <b>--dma</b></dt> 
<dd>use READ LOG DMA EXT to read the date and time value from the device. Ignored if setting the date and time.</dd> 
<dt><b>-e</b>, <b>--elapsed</b></dt> 
<dd>assume the date and time from READ LOG [DMA] EXT is an elapsed time from an event such as a power cycle or hard reset and format the output as '&lt;n&gt; days hh:mm:ss.xxx' where hh is hours (00 to 23 inclusive); mm is minutes (00 to 59 inclusive); ss is seconds (00 to 59 inclusive) and xxx is milliseconds (000 to 999 inclusive). If the number of days is 0 then '0 days' is not output unless this option is given two or more times. <br/> This option is especially useful if the date and time has not been set. Per ACS-5, when not set, the date and time is initialized to the power-on hours of the device in milliseconds.</dd> 
<dt><b>-f</b>, <b>--format</b></dt> 
<dd>output the date and time formatted using the default locale.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the date and time in ASCII hexadecimal.</dd> 
<dt><b>-m</b>, <b>--milliseconds</b>=<i>MS</i></dt> 
<dd>where <i>MS</i> is the number of milliseconds since 1970-01-01 00:00:00 UTC to set in the <i>DEVICE</i> with the ATA SET DATE &amp; TIME EXT command.</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only. The default action is to open the <i>DEVICE</i> read-write.</dd> 
<dt><b>-s</b>, <b>--seconds</b>=<i>SECS</i></dt> 
<dd>where <i>SECS</i> is the number of seconds since 1970-01-01 00:00:00 UTC to set in the <i>DEVICE</i> with the ATA SET DATE &amp; TIME command. <i>SECS</i> is multiplied by 1000 before being used in the ATA SET DATE &amp; TIME command.</dd> 
<dt><b>-S</b>, <b>--srep</b></dt> 
<dd>report the number of seconds since 1970-01-01 00:00:00 UTC. This is done by dividing the value returned by the ATA READ LOG [DMA] EXT command by 1000.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_sat_datetime is 0 when it is successful. Otherwise, see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>NOTES</h2>
<p>The <i>DEVICE</i> should immediately start accumulating time after the date and time is set. ie. If you set and then retrieve the date and time, the returned values will likely have increased.</p>
<p>The ACS-5 standard makes no provision for a power-safe date and time storage. Unless the device has vendor-specific power-safe capability, after a power-on reset, per ACS-5, the date and time should be the power-on hours of the device returned in milliseconds (or seconds if --srep option is used).</p> <h2>EXAMPLES</h2>
<p>On Unix machines (e.g. Linux, FreeBSD, and Solaris) the date command is useful when working with timestamps.</p>
<p>To fetch the timestamp from a <i>DEVICE</i> and display it in a humanly readable form the following could be used:</p>
<p> <br/> # sg_sat_datetime -S /dev/sg2 <br/> 1681156506</p>
<p> <br/> # date --date=@1681156506 <br/> Mon Apr 10 02:55:06 PM CDT 2023</p>
<p> <br/> # date -R --date=&quot;@1681156506&quot; <br/> Mon, 10 Apr 2023 14:55:06 -0500</p>
<p>The latter two date commands show different forms of the same date (i.e. 1681156506 seconds since 1970-01-01 00:00:00 UTC). The sg_sat_datetime and date commands can be combined using backquotes:</p>
<p> <br/> # date -R --date=@`sg_sat_datetime -S /dev/sg2` <br/> Mon, 10 Apr 2023 14:55:06 -0500</p>
<p>Alternatively, the --format option can be used to format the date and time using the default locale. <br/> # sg_sat_datetime --format /dev/sg2 <br/> Mon Apr 10 15:02:54 2023</p>
<p>To set the date and time on the <i>DEVICE</i> to now (approximately) the following could be used:</p>
<p> <br/> # date +%s <br/> 1681157099</p>
<p> <br/> # sg_sat_datetime --seconds=1681157099 /dev/sg0</p>
<p>Those two command lines could be combined into one by using backquotes:</p>
<p> <br/> # sg_sat_datetime --seconds=`date +%s` /dev/sg0</p> <h2>AUTHORS</h2>
<p>Written by Jeremy Bauer and Daniel Woeste with extensive use of sg_timestamp and sg_sat_read_gplog by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Jeremy Bauer and Daniel Woeste of Western Digital Corporation <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sdparm(sdparm), sg_logs(sg3_utils), sg_timestamp(sg3_utils),</b> <b>sg_sat_read_gplog(sg3_utils)</b></p>
