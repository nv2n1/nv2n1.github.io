---
title: "srt-tunnel(1)"
name: "srt-tunnel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srt-tunnel/"
description: "srt-tunnel – tunnel an SRT connection between two URIs"
---

<p>srt-tunnel – tunnel an SRT connection between two URIs</p> <h2>SYNOPSIS</h2>
<pre><code>srt-tunnel &lt; listen-uri &gt; &lt; call-uri &gt;</code></pre><h2>DESCRIPTION</h2>
<p>SRT Tunnel is a typical tunnelling application, that is, it simply passes the transmission from a given endpoint to another endpoint in both directions.</p>
<p>Tunnels can be also “chained”, that is, there can be more than one tunnel on the way between the real peers.</p>
<p>This tunnel application can use both TCP and SRT as endpoint type and the typically predicted use case is to hand over the transmission for SRT for a longer distance, leaving TCP close to the caller and listener locations.</p>
<p>The srt-tunnel command line accepts two argument, beside the options:</p>
<p>Listener: the URI at which this tunnel should await connections</p>
<p>Caller: where this tunnel should connect when its Listener connected</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ll, -loglevel</b></dt> 
<dd>logging level, default:error</dd> 
<dt><b>-lf, -logfa</b></dt> 
<dd>logging Functional Area enabled</dd> 
<dt><b>-c, -chunk</b></dt> 
<dd>piece of data amount read at once, default=4096 bytes</dd> 
<dt><b>-v, -verbose</b></dt> 
<dd>display transmission details</dd> 
<dt><b>-s, -skipflush</b></dt> 
<dd>exit without waiting for data to complete</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>srt-live-transmit</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Florian Ernst &lt;florian@debian.org&gt;, for the Debian project (and may be used by others).</p>
