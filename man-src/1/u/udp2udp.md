---
title: "udp2udp(1)"
name: "udp2udp"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udp2udp/"
description: "udp2udp – tunnel a RIST stream between two URIs via UDP"
---

<p>udp2udp – tunnel a RIST stream between two URIs via UDP</p> <h2>SYNOPSIS</h2>
<pre><code>udp2udp [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Reliable Internet Stream Transport (RIST) is a transport protocol designed for reliable transmission of video over lossy networks (including the Internet) with low latency and high quality.</p>
<p>udp2udp allows one to tunnel a RIST stream between two URIs via UDP.</p> <h3>Where OPTIONS are:</h3>
<dl> 
<dt><b>-i</b> | <b>--inputurl</b> udp://...</dt> 
<dd><b>Mandatory Option:</b> Input udp URL</dd> 
<dt><b>-o</b> | <b>--outputurl</b> udp://...</dt> 
<dd><b>Mandatory Option:</b> Comma separated list of output udp URLs</dd> 
<dt><b>-v</b> | <b>--verbose-level</b> value</dt> 
<dd>To disable logging: <b>-1</b>, log levels match syslog levels</dd> 
<dt><b>-r</b> | <b>--remote-logging</b> IP:PORT</dt> 
<dd>Send logs and stats to this IP:PORT using udp messages</dd> 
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
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-u</b> | <b>--help-url</b></dt> 
<dd>Show all the possible url options</dd>
</dl>
<p>Default values:</p>
<p><b>--verbose-level</b> 6</p> <h2>SEE ALSO</h2>
<p><b>ristsender</b>(1), <b>ristreceiver</b>(1), <b>https://code.videolan.org/rist/librist/-/wikis/LibRIST%20Documentation</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ernst &lt;florian@debian.org&gt;, for the Debian project (and may be used by others).</p>
