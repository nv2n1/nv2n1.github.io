---
title: "srt-live-transmit(1)"
name: "srt-live-transmit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-live-transmit/"
description: "srt-live-transmit – SRT sample application to transmit live streaming"
---

<p>srt-live-transmit – SRT sample application to transmit live streaming</p> <h2>SYNOPSIS</h2>
<pre><code>srt-live-transmit [options] &lt;input-uri&gt; &lt;output-uri&gt;</code></pre><h2>DESCRIPTION</h2>
<p>SRT sample application to transmit live streaming. Built with SRT Library version: 1.5.6 SRT Library version: 1.5.6, clock type: GETTIME_MONOTONIC</p>
<p><b>-t</b>, <b>-timeout</b>, <b>-to</b>:&lt;timeout=0&gt; - exit timer in seconds</p>
<p><b>-timeout-mode</b>, <b>-tm</b>:&lt;mode=0&gt; - timeout mode (0 - since app start; 1 - like 0, but cancel on connect</p>
<p><b>-a</b>, <b>-auto</b>, <b>-autoreconnect</b>:&lt;enabled=yes&gt; - auto-reconnect mode {yes, no}</p>
<p><b>-c</b>, <b>-chunk</b>:&lt;chunk=1456&gt; - max size of data read in one step, that can fit one SRT packet</p>
<p><b>-bandwidth-report</b>, <b>-bitrate-report</b>, <b>-bwreport</b>, <b>-r</b>, <b>-report</b>:&lt;every_n_packets=0&gt; - bandwidth report frequency</p>
<p><b>-sourcetime</b>, <b>-srctime</b>, <b>-st</b>:&lt;enabled=yes&gt; - Pass packet time from source to SRT output {yes, no}</p>
<p><b>-buffering</b>:&lt;packets=n&gt; - Buffer up to n incoming packets</p>
<p><b>-s</b>, <b>-stats</b>, <b>-stats-report-frequency</b>:&lt;every_n_packets=0&gt; - frequency of status report</p>
<p><b>-statsout</b>:&lt;filename&gt; - output stats to file</p>
<p><b>-pf</b>, <b>-statspf</b>:&lt;format=default&gt; - stats printing format {json, csv, default}</p>
<p><b>-f</b>, <b>-fullstats</b> - full counters in stats-report (prints total statistics)</p>
<p><b>-ll</b>, <b>-loglevel</b>:&lt;level=warn&gt; - log level {fatal,error,warn,note,info,debug}</p>
<p><b>-lfa</b>, <b>-logfa</b>:&lt;fas&gt; - log functional area (see '-h logging' for more info)</p>
<p><b>-logfile</b>:&lt;filename=&gt; - write logs to file</p>
<p><b>-q</b>, <b>-quiet</b> - quiet mode (default off)</p>
<p><b>-v</b>, <b>-verbose</b> - verbose mode (default off)</p>
<p><b>-h</b>,-help - show this help (use '-h logging' for logging system)</p>
<p><b>-version</b> - print SRT library version</p>
<dl> 
<dt>&lt;input-uri&gt;</dt> 
<dd>- URI specifying a medium to read from</dd>
<dd>&lt;output-uri&gt; - URI specifying a medium to write to</dd></dl>
<p>URI syntax: SCHEME://HOST:PORT/PATH?PARAM1=VALUE&amp;PARAM2=VALUE... Supported schemes:</p>
<dl> 
 
<dd>srt: use HOST, PORT, and PARAM for setting socket options udp: use HOST, PORT and PARAM for some UDP specific settings file: only as file://con for using stdin or stdout</dd>
</dl>
