---
title: "srt-file-transmit(1)"
name: "srt-file-transmit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-file-transmit/"
description: "srt-file-transmit – SRT sample application to transmit files"
---

<p>srt-file-transmit – SRT sample application to transmit files</p> <h2>SYNOPSIS</h2>
<pre><code>srt-file-transmit [options] &lt;input-uri&gt; &lt;output-uri&gt;</code></pre><h2>DESCRIPTION</h2>
<p>SRT sample application to transmit files. Built with SRT Library version: 1.5.6 SRT Library version: 1.5.6, clock type: GETTIME_MONOTONIC</p>
<p><b>-c</b>, <b>-chunk</b>:&lt;chunk=1456&gt; - max size of data read in one step</p>
<p><b>-sf</b>, <b>-skipflush</b> - skip output file flushing</p>
<p><b>-bandwidth-report</b>, <b>-bitrate-report</b>, <b>-bwreport</b>, <b>-r</b>, <b>-report</b>:&lt;every_n_packets=0&gt; - bandwidth report frequency</p>
<p><b>-s</b>, <b>-stats</b>, <b>-stats-report-frequency</b>:&lt;every_n_packets=0&gt; - frequency of status report</p>
<p><b>-statsout</b>:&lt;filename&gt; - output stats to file</p>
<p><b>-pf</b>, <b>-statspf</b>:&lt;format=default&gt; - stats printing format [json|csv|default]</p>
<p><b>-f</b>, <b>-fullstats</b> - full counters in stats-report (prints total statistics)</p>
<p><b>-ll</b>, <b>-loglevel</b>:&lt;level=error&gt; - log level [fatal,error,info,note,warning]</p>
<p><b>-logfa</b>:&lt;fas=general,...&gt; - log functional area [all,general,bstats,control,data,tsbpd,rexmit]</p>
<p><b>-logfile</b>:&lt;filename=&gt; - write logs to file</p>
<p><b>-q</b>, <b>-quiet</b> - quiet mode (default off)</p>
<p><b>-v</b>, <b>-verbose</b> - verbose mode (default off)</p>
<p><b>-h</b>,-help - show this help</p>
<p><b>-version</b> - print SRT library version</p>
<dl> 
<dt>&lt;input-uri&gt;</dt> 
<dd>- URI specifying a medium to read from</dd>
<dd>&lt;output-uri&gt; - URI specifying a medium to write to</dd></dl>
<p>URI syntax: SCHEME://HOST:PORT/PATH?PARAM1=VALUE&amp;PARAM2=VALUE... Supported schemes:</p>
<dl> 
 
<dd>srt: use HOST, PORT, and PARAM for setting socket options udp: use HOST, PORT and PARAM for some UDP specific settings file: file URI or file://con to use stdin or stdout</dd>
</dl>
