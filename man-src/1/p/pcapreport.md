---
title: "pcapreport(1)"
name: "pcapreport"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcapreport/"
description: "pcapreport – Get info about a TS in a pcap"
---

<p><code>pcapreport</code> – Get info about a TS in a pcap</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pcapinfo</code></td> <td><code>-h</code> | <code>-help</code> [<code>detail</code>]</td> </tr>
</table><table> <tr> <td><code>pcapinfo</code></td> <td>[<code>-err stdout</code>] [<code>-err stderr</code>] [<code>-verbose</code> | <code>-v</code>] [<code>-name</code> <var>base_name</var> | <code>-n</code> <var>base_name</var>] [<code>-extract</code> | <code>-x</code>] [<code>-csvgen</code> | <code>-c</code>] [<code>-output</code> <var>udp_name</var> | <code>-o</code> <var>udp_name</var>] [<code>-max</code> <var>max_read</var> | <code>-m</code> <var>max_read</var>] [<code>-data</code>] [<code>-a</code>] [<code>-d</code> <var>dest_ip</var>[:<var>port</var>]] [<code>-g</code> | <code>-good-ts-only</code>] [<code>-keep-bad</code>] [<code>-tfmt</code> <var>time_format</var>] [<code>-dump-data</code> | <code>-D</code>] [<code>-extra-dump</code> | <code>-E</code>] [<code>-times</code> | <code>-t</code>] [<code>-skew-discontinuity-threshold</code> <var>threshold</var> | <code>-skew</code> <var>threshold</var>] <var>file</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Report and/or extract the Transport Streams in a .pcap. In analyse mode ( <code>-a</code> ) the timing info in the TS (PCRs) can be compared with the timing info in the pcap.</p>
<dl> 
<dt><code>-h</code>, <code>-help</code></dt> 
<dd>Produce usage summary</dd> 
<dt><code>-h</code> <code>detail</code>, <code>-help</code> <code>detail</code></dt> 
<dd>Produce usage + more detail on what the output actually means</dd> 
<dt><code>-a</code>, <code>-analyse</code></dt> 
<dd>Analyse. Produces summary info on every TS in the pcap</dd> 
<dt><code>-d</code> <var>dest_ip</var>[:<var>port</var>], <code>-destip</code> <var>dest_ip</var>[:<var>port</var>]</dt> 
<dd>Select data with the given destination IP and port. If the <var>port</var> is not specified, it defaults to 0 (see below).</dd> 
<dt><code>-g</code>, <code>-good-ts-only</code></dt> 
<dd>Only extract/analyse packets that seem entirely good. By default there is a bit of slack in determining if a packet is good and some dodgy packets are let through. This switch ensures that all packets pass simple testing</dd> 
<dt><code>-keep-bad</code></dt> 
<dd>Extract all packets including bad ones. Is implied if an ip &amp; port filter is set. Overridden by <code>--good-ts-only</code>.</dd> 
<dt><code>-tfmt</code> <var>time_format</var></dt> 
<dd>Sets the format for printed times <p><var>time_format</var> is one of</p> <dl> 
<dt><code>90</code></dt> 
<dd>[Default] show as 90KHz timestamps (suffix 't' on the values: e.g., 4362599t).</dd> 
<dt><code>27</code></dt> 
<dd>Show as 27MHz timestamps (similar, e.g., 25151:000t).</dd> 
<dt><code>32</code></dt> 
<dd>Show as 90KHz timestamps, but only the low 32 bits.</dd> 
<dt><code>ms</code></dt> 
<dd>Show as milliseconds.</dd> 
<dt><code>hms</code></dt> 
<dd>Show as hours/minutes/seconds (H:MM:SS.ssss, the H can be more than one digit if necessary)</dd> </dl> </dd> 
<dt><code>-dump-data</code>, <code>-D</code></dt> 
<dd>Dump any data in the input file to stdout.</dd> 
<dt><code>-extra-dump</code>, <code>-E</code></dt> 
<dd>Dump only data which isn't being sent to the Fl o file.</dd> 
<dt><code>-times</code>, <code>-t</code></dt> 
<dd>Report continuously on PCR vs PCAP timing for the destination specified in <code>-d</code>.</dd> 
<dt><code>-skew-discontinuity-threshold</code> <var>threshold</var>, <code>-skew</code> <var>threshold</var></dt> 
<dd>Gives the skew discontinuity threshold in 90kHz units. A value of 0 disables this. [default = 6*90000]</dd> 
<dt><code>-split-section</code></dt> 
<dd>Split extracted streams into multiple files on section (discontinutity) boundaries</dd> 
<dt><code>-err stdout</code></dt> 
<dd>Write error messages to standard output (the default)</dd> 
<dt><code>-err stderr</code></dt> 
<dd>Write error messages to standard error (Unix traditional)</dd> 
<dt><code>-v</code>, <code>-verbose</code></dt> 
<dd>Output extra information about packets</dd> 
<dt><var>file</var></dt> 
<dd>The pcap stream file to get info on</dd>
</dl>
<p>Specifying 0.0.0.0 for destination IP will capture all hosts, specifying 0 as a destination port will capture all ports on the destination host.</p>
<p>Network packet numbers start at 1 (like wireshark)</p>
<p>TS packet numbers start at 0.</p> <h3>Analyse output</h3>
<dl> 
<dt>Times</dt> 
<dd>(packet and PCR) The times associated with packets and PCR are held internally in 90kHz units and are displayed in those units by default</dd> 
<dt>Stream</dt> 
<dd>A set of packets to the same IP &amp; Port. TS streams are detected by looking for 0x47s at appropriate places in the packets</dd> 
<dt>Section</dt> 
<dd>A part of a stream which appears to have a continuous TS embedded in it. If the PCR jumps then a new section should be started (though this will not generate a separate .ts file if the extraction option is in effect unless <code>-split-section</code> is specified, nor will it generate a new .csv file.) <p>As it stands pcapreport will only report on a single PCR pid within a TS. If multiple pids with PCRs are detected then this will be reported but the other PCRs will be ignored</p> </dd> 
<dt>Skew</dt> 
<dd>This is the difference between the time in the pcap for a UDP packet and any PCR found in the TS contained within that packet. The accuracy of this figure obviously depends on how good the clock was in the capture process. Skew is arbitrarily set to zero at the start of a section. A skew of &gt;6s is assumed to be a discontinuity and will start a new section. <p>Positive skew means that we received too low a PCR for this timestamp.</p> </dd> 
<dt>Drift</dt> 
<dd>This is skew over time and (assuming that the playout process is good) represents the difference in speed between the transmitters clock and the receivers clock. The algorithm for determining this isn't very sophisticated so if you have a large maximum jitter or a short sample this should be taken with a pinch of salt. Beware also that PC clocks (like the one in the m/c doing the tcpdump) are not always amongst the most stable or accurate; however they should be good enough to detect gross errors</dd> 
<dt>Jitter</dt> 
<dd>This is measured as the difference between the maximum and minimum skews over a 10sec (max 1024 samples) period. This should be long enough to capture a good baseline but short enough that drift has a negligible effect</dd> 
<dt>Max Jitter</dt> 
<dd>The maximum value of jitter (see above) found in a section</dd>
</dl> <h2>SEE ALSO</h2>
<p>tsinfo(1), tsreport(1) rtp2264(1)</p> <h2>BUGS</h2>
<p>pcapreport can only deal with IPv4. IPv6 is beyond its current capabilities.</p>
