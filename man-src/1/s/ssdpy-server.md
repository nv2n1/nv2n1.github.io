---
title: "ssdpy-server(1)"
name: "ssdpy-server"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssdpy-server/"
description: "ssdpy-server – Start an SSDP server"
---

<p>ssdpy-server – Start an SSDP server</p> <h2>SYNOPSIS</h2>
<pre><code>ssdpy-server [options] usn</code></pre><h2>DESCRIPTION</h2>
<p><b>ssdpy-server</b> is an SSDP server that sends NOTIFY packets to notify SSDP clients about a service, and responds to relevant M-SEARCH packets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>usn</i></dt> 
<dd>Unique server name to broadcast</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the program's built-in help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the program's version number and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>-4</b>, <b>--ipv4</b></dt> 
<dd>Listen on IPv4 (default).</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Listen on IPv6 instead of IPv4.</dd> 
<dt><b>-t</b>, <b>--device-type</b> <b><i>device-type</i></b></dt> 
<dd>Specify the broadcasted device type; affects the NT field. Defaults to <b>ssdp:rootdevice.</b></dd> 
<dt><b>-i</b>, <b>--iface</b> <b><i>interface</i></b></dt> 
<dd>Listen on a specific network interface.</dd> 
<dt><b>-p</b>, <b>--port</b> <b><i>port</i></b></dt> 
<dd>Listen for M-SEARCH on a specific port; defaults to <b>1900</b>.</dd> 
<dt><b>--max-age</b> <i>max-age</i></dt> 
<dd>Specify the amount of seconds that the server info should be cached for (by default, it's not cached at all).</dd> 
<dt><b>-l</b>, <b>--location</b> <b><i>location</i></b></dt> 
<dd>Specify the location that notifications should point to; this sets both LOCATION and AL.</dd> 
<dt><b>-a</b>, <b>--address</b> <b><i>address</i></b></dt> 
<dd>Specify address of the interface to listen on (only valid for IPv4).</dd> 
<dt><b>-e</b>, <b>--extra-field</b> <i>name</i> <i>value</i></dt> 
<dd>Specify extra fields to pass in NOTIFY packets. This option can be passed multiple times for multiple extra headers.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2020 Moshi Binyamini.</p>
<p>This is free software; see the source for copying conditions. There is NO WARRANTY, to the extent permitted by law.</p>
