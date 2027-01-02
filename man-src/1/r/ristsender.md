---
title: "ristsender(1)"
name: "ristsender"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ristsender/"
description: "ristsender – send a stream via RIST"
---

<p>ristsender – send a stream via RIST</p> <h2>SYNOPSIS</h2>
<pre><code>ristsender [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Reliable Internet Stream Transport (RIST) is a transport protocol designed for reliable transmission of video over lossy networks (including the Internet) with low latency and high quality.</p>
<p>ristsender relays an incoming UDP or RTP stream by sending it as a RIST stream.</p> <h3>Where OPTIONS are:</h3>
<dl> 
<dt><b>-i</b> | <b>--inputurl</b> udp://... or rtp://...</dt> 
<dd><b>Mandatory Option:</b> Comma separated list of input udp or rtp URLs. Use tun://@ to read udp data from a tun device defined using the <b>-t</b> option.</dd> 
<dt><b>-o</b> | <b>--outputurl</b> rist://...</dt> 
<dd><b>Mandatory Option:</b> Comma separated list of output rist URLs</dd> 
<dt><b>-b</b> | <b>--buffer</b> value</dt> 
<dd>Default buffer size for packet retransmissions</dd> 
<dt><b>-s</b> | <b>--secret</b> PWD</dt> 
<dd>Default pre-shared encryption secret</dd> 
<dt><b>-e</b> | <b>--encryption-type</b> TYPE</dt> 
<dd>Default Encryption type (0, 128 = AES-128, 256 = AES-256)</dd> 
<dt><b>-p</b> | <b>--profile</b> number</dt> 
<dd>Rist profile (0 = simple, 1 = main, 2 = advanced)</dd> 
<dt><b>-n</b> | <b>--null-packet-deletion</b></dt> 
<dd>Enable NPD, receiver needs to support this!</dd> 
<dt><b>-S</b> | <b>--statsinterval</b> value (ms)</dt> 
<dd>Interval at which stats get printed, 0 to disable</dd> 
<dt><b>-v</b> | <b>--verbose-level</b> value</dt> 
<dd>To disable logging: <b>-1</b>, log levels match syslog levels</dd> 
<dt><b>-r</b> | <b>--remote-logging</b> IP:PORT</dt> 
<dd>Send logs and stats to this IP:PORT using udp messages</dd> 
<dt><b>-F</b> | <b>--srpfile</b> filepath</dt> 
<dd>When in listening mode, use this file to hold the list of usernames and passwords to validate against. Use the <b>ristsrppasswd</b> tool to create the line entries.</dd> 
<dt><b>-t</b> | <b>--tun</b> name</dt> 
<dd>Create a tun device and use it for data communications</dd> 
<dt><b>-m</b> | <b>--tun-mode</b> number</dt> 
<dd>Data management on the tun interface: 0 = all data is accepted into and out of oob channel, 1 = only non udp data is accepted (default), 2 = no data goes into or out of oob channel.</dd> 
<dt><b>-f</b> | <b>--fast-start</b> value</dt> 
<dd>Controls data output flow before handshake is completed: <br/> 0 = hold data out, <br/> 1 = start to send data immediately</dd> 
<dt><b>-c</b> | <b>--config</b> name.yaml</dt> 
<dd>YAML config file</dd> 
<dt><b>-M</b> | <b>--enable-metrics</b></dt> 
<dd>Enable OpenMetrics/Prometheus compatible metrics</dd> 
<dt><b>--metrics-tags</b></dt> 
<dd>Additional tags to add to the metrics</dd> 
<dt><b>--metrics-multipoint</b></dt> 
<dd>Metrics return multiple timestamped data points</dd> 
<dt><b>--metrics-nocreated</b></dt> 
<dd>Metrics skip the created metric for Prometheus compat</dd> 
<dt><b>--metrics-http</b></dt> 
<dd>Start HTTP Server to expose metrics on defaults to http://0.0.0.0:9100/metrics</dd> 
<dt><b>--metrics-port</b></dt> 
<dd>Port for metrics HTTP server to listen on</dd> 
<dt><b>--metrics-ip</b></dt> 
<dd>IP for metrics HTTP server to listen on</dd> 
<dt><b>--metrics-unix</b></dt> 
<dd>Unix socket to expose metrics on</dd> 
<dt><b>--blind-send</b></dt> 
<dd>Stream regardless of peer state (fire-and-forget mode)</dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-u</b> | <b>--help-url</b></dt> 
<dd>Show all the possible url options</dd>
</dl>
<p>Default values:</p>
<dl> 
<dt><b>--profile</b> 1</dt> 
 
<dt><b>--statsinterval</b> 1000</dt> 

</dl>
<p><b>--verbose-level</b> 6</p> <h2>SEE ALSO</h2>
<p><b>ristreceiver</b>(1), <b>ristsrppasswd</b>(1), <b>https://code.videolan.org/rist/librist/-/wikis/LibRIST%20Documentation</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ernst &lt;florian@debian.org&gt;, for the Debian project (and may be used by others).</p>
