---
title: "risttunnel(1)"
name: "risttunnel"
section: "1"
letter: "r"
url: "/docs/linux/man/1-risttunnel/"
description: "risttunnel – IP tunnel over RIST with ARQ packet recovery"
---

<p>risttunnel – IP tunnel over RIST with ARQ packet recovery</p> <h2>SYNOPSIS</h2>
<pre><code>risttunnel [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Reliable Internet Stream Transport (RIST) is a transport protocol designed for reliable transmission of video over lossy networks (including the Internet) with low latency and high quality.</p>
<p>risttunnel allows one to tunnel over RIST with ARQ packet recovery</p> <h3>Where OPTIONS are:</h3>
<dl> 
<dt><b>-l</b>, <b>--local-ip</b> IP/PREFIX</dt> 
<dd><b>Mandatory Option:</b> Local tunnel IP (e.g. 10.0.0.1/24 or fd00::1/64)</dd> 
<dt><b>-o</b>, <b>--output-url</b> URL</dt> 
<dd><b>Mandatory Option:</b> RIST URL for sending</dd> 
<dt><b>-b</b>, <b>--input-url</b> URL</dt> 
<dd><b>Mandatory Option:</b> RIST URL for receiving</dd> 
<dt><b>-i</b>, <b>--interface</b> NAME</dt> 
<dd>TUN interface name (default: auto)</dd> 
<dt><b>-m</b>, <b>--mtu</b> INT</dt> 
<dd>TUN MTU (default: 1400)</dd> 
<dt><b>-M</b>, <b>--rtt-multiplier</b> INT</dt> 
<dd>RIST buffer RTT multiplier (default: 3)</dd> 
<dt><b>-s</b>, <b>--secret</b> STRING</dt> 
<dd>PSK shared secret</dd> 
<dt><b>-e</b>, <b>--encryption-type</b> INT</dt> 
<dd>AES type: 128 or 256 (default: 128)</dd> 
<dt><b>-S</b>, <b>--statsinterval</b> INT</dt> 
<dd>Stats interval in ms (default: 1000, 0=off)</dd> 
<dt><b>-v</b>, <b>--verbose-level</b> INT</dt> 
<dd>Log level 0-6 (default: 3)</dd> 
<dt><b>-1</b>, <b>--single-port</b></dt> 
<dd>One UDP port (forward=RTP/ARQ, reverse=OOB). Give exactly one of -o (caller) or -b (listener).</dd> 
<dt><b>-p</b>, <b>--profile</b> INT</dt> 
<dd>RIST profile: 0=simple, 1=main, 2=advanced (default: 2)</dd> 
<dt><b>-F</b>, <b>--srpfile</b> PATH</dt> 
<dd>EAP-SRP verifier file (server side)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help</dd>
</dl> <h3>Example (server / listener side):</h3>
<dl> 
 
<dd>sudo <i>/usr/bin/risttunnel</i> <b>-l</b> 10.0.0.1/24 <b>-b</b> rist://@:5000 <b>-o</b> rist://@:5001</dd>
</dl> <h3>Example (client / caller side):</h3>
<dl> 
 
<dd>sudo <i>/usr/bin/risttunnel</i> <b>-l</b> 10.0.0.2/24 <b>-b</b> rist://server:5001 <b>-o</b> rist://server:5000</dd>
</dl>
<p>Usage: append to end of individual rist:// url(s) as ?param1=value1&amp;param2=value2...</p>
<dl> 
 
<dd>Simple, Main and Advanced Profiles</dd>
</dl>
<dl> 
<dt>param buffer=###</dt> 
<dd>buffer size in milliseconds</dd>
<dd>param buffer-min=### min buffer size in milliseconds param buffer-max=### max buffer size in milliseconds param bandwidth=### max bandwidth in Kbps param return-bandwidth=### max bandwidth for messaging return in Kbps param reorder-buffer=### reordering buffer size in ms param cname=abcde arbitrary name for stream for display in logging param rtt-min=### minimum expected rtt param rtt-max=### maximum expected rtt param timing-mode=# 0 = RTP Timestamp (default); 1 = Arrival Time, 2 = RTP/RTCP Timestamp+NTP</dd> 
 
<dd>Main and Advanced Profiles</dd></dl>
<dl> 
<dt>param aes-type=#</dt> 
<dd>128 = AES-128, 256 = AES-256 must have passphrase too</dd> 
<dt>param secret=abcde</dt> 
<dd>encryption passphrase</dd>
<dd>param virt-dst-port destination port inside the GRE header param session-timeout=### timeout in ms for closing of connection where keep-alive fails param keepalive-interval=### interval in ms param key-rotation=## number of IP packets before a key rotation is triggered param congestion-control=# mitigation mode: (0=disabled, 1=normal, 2=aggressive) param min-retries=## min retries count before congestion control kicks in param max-retries=## max retries count param weight=# default weight for multi-path load balancing. Use 0 for duplicate paths. param username=abcde Username to identify this peer during authentication param password=abcde Password corresponding to this peer's Username</dd> 
 
<dd>Advanced Profile</dd></dl>
<dl> 
<dt>param compression=1|0</dt> 
<dd>enable lz4 levels</dd>
</dl>
<p>Usage: append to end of individual udp:// or rtp:// url(s) as ?param1=value1&amp;param2=value2...</p>
<dl> 
<dt>param miface=(device)</dt> 
<dd>device name (e.g. eth0) for multicast</dd> 
<dt>param stream-id=#</dt> 
<dd>ID number (arbitrary) for multiplex/demultiplexing steam in peer connector</dd> 
<dt>param multiplex-mode=#</dt> 
<dd>Controls how rist payload is muxed/demuxed</dd>
<dd>(-1=auto-detect, 0=rist/raw, 1=vrt_src_port, 2=ipv4)</dd></dl> <h2>SEE ALSO</h2>
<p><b>ristsender</b>(1), <b>ristreceiver</b>(1), <b>https://code.videolan.org/rist/librist/-/wikis/LibRIST%20Documentation</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ernst &lt;florian@debian.org&gt;, for the Debian project (and may be used by others).</p>
