---
title: "wscat(1)"
name: "wscat"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wscat/"
description: "wscat – Communicate over websocket"
---

<p>wscat – Communicate over websocket</p> <h2>SYNOPSIS</h2>
<pre><code>wscat [options] (--listen &lt;port&gt; | --connect &lt;url&gt;)</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output the version number</dd> 
<dt><b>--auth</b> &lt;username:password&gt;</dt> 
<dd>add basic HTTP authentication header</dd> 
<dt><b>--ca</b> &lt;ca&gt;</dt> 
<dd>specify a Certificate Authority (<b>--connect</b> only)</dd> 
<dt><b>--cert</b> &lt;cert&gt;</dt> 
<dd>specify a Client SSL Certificate (<b>--connect</b> only)</dd> 
<dt><b>--host</b> &lt;host&gt;</dt> 
<dd>optional host</dd> 
<dt><b>--key</b> &lt;key&gt;</dt> 
<dd>specify a Client SSL Certificate's key (<b>--connect</b> only)</dd> 
<dt><b>--max-redirects</b> [num]</dt> 
<dd>maximum number of redirects allowed (default: 10)</dd> 
<dt><b>--no-color</b></dt> 
<dd>run without color</dd> 
<dt><b>--passphrase</b> [passphrase]</dt> 
<dd>specify a Client SSL Certificate Key's passphrase (<b>--connect</b> only). If you don't provide a value, it will be prompted for</dd> 
<dt><b>--proxy</b> &lt;[protocol://]host[:port]&gt;</dt> 
<dd>connect via a proxy. Proxy must support CONNECT method</dd> 
<dt><b>--slash</b></dt> 
<dd>enable slash commands for control frames (<i>/ping</i> [data], <i>/pong</i> [data], <i>/close</i> [code [, reason]]) (<b>--connect</b> only)</dd> 
<dt><b>-c</b>, <b>--connect</b> &lt;url&gt;</dt> 
<dd>connect to a WebSocket server</dd> 
<dt><b>-H</b>, <b>--header</b> &lt;header:value&gt;</dt> 
<dd>set an HTTP header. Repeat to set multiple (<b>--connect</b> only) (default: [])</dd> 
<dt><b>-l</b>, <b>--listen</b> &lt;port&gt;</dt> 
<dd>listen on port</dd> 
<dt><b>-L</b>, <b>--location</b></dt> 
<dd>follow redirects</dd> 
<dt><b>-n</b>, <b>--no-check</b></dt> 
<dd>do not check for unauthorized certificates (<b>--connect</b> only)</dd> 
<dt><b>-o</b>, <b>--origin</b> &lt;origin&gt;</dt> 
<dd>optional origin</dd> 
<dt><b>-p</b>, <b>--protocol</b> &lt;version&gt;</dt> 
<dd>optional protocol version</dd> 
<dt><b>-P</b>, <b>--show-ping-pong</b></dt> 
<dd>print a notification when a ping or pong is received (<b>--connect</b> only)</dd> 
<dt><b>-s</b>, <b>--subprotocol</b> &lt;protocol&gt;</dt> 
<dd>optional subprotocol. Repeat to specify more than one (default: [])</dd> 
<dt><b>-w</b>, <b>--wait</b> &lt;seconds&gt;</dt> 
<dd>wait given seconds after executing command (<b>-1</b> to hold open)</dd> 
<dt><b>-x</b>, <b>--execute</b> &lt;command&gt;</dt> 
<dd>execute command after connecting. Repeat to execute more than one (<b>--connect</b> only) (default: [])</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help for command</dd>
</dl>
