---
title: "rist2rist(1)"
name: "rist2rist"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rist2rist/"
description: "rist2rist – tunnel a RIST connection between two URIs"
---

<p>rist2rist – tunnel a RIST connection between two URIs</p> <h2>SYNOPSIS</h2>
<pre><code>rist2rist [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Reliable Internet Stream Transport (RIST) is a transport protocol designed for reliable transmission of video over lossy networks (including the Internet) with low latency and high quality.</p>
<p>rist2rist allows one to tunnel a RIST stream between two URIs.</p> <h3>Where OPTIONS are:</h3>
<dl> 
<dt><b>-i</b> | <b>--inurl</b> ADDRESS:PORT</dt> 
<dd><b>Mandatory Option:</b> Input IP address and port</dd> 
<dt><b>-o</b> | <b>--outurl</b> ADDRESS:PORT</dt> 
<dd><b>Mandatory Option:</b> Output IP address and port</dd> 
<dt><b>-s</b> | <b>--secret</b> PWD</dt> 
<dd>Pre-shared encryption secret</dd> 
<dt><b>-e</b> | <b>--encryption-type</b> TYPE</dt> 
<dd>Encryption type (0 = none, 1 = AES-128, 2 = AES-256)</dd> 
<dt><b>-S</b> | <b>--statsinterval</b> value (ms)</dt> 
<dd>Interval at which stats get printed, 0 to disable</dd> 
<dt><b>-N</b> | <b>--cname</b> identifier</dt> 
<dd>Manually configured identifier</dd> 
<dt><b>-v</b> | <b>--verbose-level</b> value</dt> 
<dd>To disable logging: <b>-1</b>, log levels match syslog levels</dd> 
<dt><b>-r</b> | <b>--remote-logging</b> IP:PORT</dt> 
<dd>Send logs and stats to this IP:PORT using udp messages</dd> 
<dt><b>-p</b> | <b>--profile</b> number</dt> 
<dd>Rist receive profile (0 = simple, 1 = main, 2 = advanced)</dd> 
<dt><b>-n</b> | <b>--npd</b></dt> 
<dd>Enable Null Packet Deletion on output</dd> 
<dt><b>-F</b> | <b>--srpfile</b> filepath</dt> 
<dd>When in listening mode, use this file to hold the list of usernames and passwords to validate against. Use the <b>ristsrppasswd</b> tool to create the line entries.</dd> 
<dt><b>-M</b> | <b>--enable-metrics</b></dt> 
<dd>Enable OpenMetrics/Prometheus compatible metrics</dd> 
<dt><b>--metrics-tags</b></dt> 
<dd>Additional tags to add to the metrics</dd> 
<dt><b>--metrics-http</b></dt> 
<dd>Start HTTP Server to expose metrics</dd> 
<dt><b>--metrics-port</b></dt> 
<dd>Port for metrics HTTP server (default: 9100)</dd> 
<dt><b>--metrics-ip</b></dt> 
<dd>IP for metrics HTTP server (default: 0.0.0.0)</dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Show this help</dd> 
<dt><b>-u</b> | <b>--help-url</b></dt> 
<dd>Show all the possible url options</dd>
</dl>
<p>Default values:</p>
<dl> 
<dt><b>--profile</b> 0</dt> 
 
<dt><b>--statsinterval</b> 1000</dt> 

</dl>
<p><b>--verbose-level</b> 6</p> <h2>SEE ALSO</h2>
<p><b>ristsender</b>(1), <b>ristreceiver</b>(1), <b>ristsrppasswd</b>(1), <b>https://code.videolan.org/rist/librist/-/wikis/LibRIST%20Documentation</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ernst &lt;florian@debian.org&gt;, for the Debian project (and may be used by others).</p>
