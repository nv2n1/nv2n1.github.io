---
title: "ssdpy-discover(1)"
name: "ssdpy-discover"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssdpy-discover/"
description: "ssdpy-discover – Run an SSDP M-SEARCH"
---

<p>ssdpy-discover – Run an SSDP M-SEARCH</p> <h2>SYNOPSIS</h2>
<pre><code>ssdpy-discover [options] ST</code></pre><h2>DESCRIPTION</h2>
<p><b>ssdpy-discover</b> discovers SSDP devices on the network by sending an M-SEARCH packet.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>ST</i></dt> 
<dd>The type of device to search for (example <b>ssdp:all</b>).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the program's built-in help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the program's version number and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Listen on IPv6 instead of IPv4.</dd> 
<dt><b>-t</b>, <b>--ttl</b> <b><i>TTL</i></b></dt> 
<dd>Specify TTL for the M-SEARCH; defaults to <b>2</b>.</dd> 
<dt><b>-o</b>, <b>--timeout</b> <b><i>timeout</i></b></dt> 
<dd>Specify maximum timeout for connections; defaults to <b>5</b>.</dd> 
<dt><b>-i</b>, <b>--iface</b> <b><i>interface</i></b></dt> 
<dd>Listen on a specific network interface.</dd> 
<dt><b>-a</b>, <b>--address</b> <b><i>address</i></b></dt> 
<dd>Bind to a specific address.</dd> 
<dt><b>-p</b>, <b>--port</b> <b><i>port</i></b></dt> 
<dd>Send M-SEARCH on a specific port; defaults to <b>1900</b>.</dd> 
<dt><b>-m</b>, <b>--mx</b> <b><i>time</i></b></dt> 
<dd>Specify maximum wait time for response; defaults to <b>1s</b>.</dd> 
<dt><b>-j</b>, <b>--json</b></dt> 
<dd>Format output as JSON.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2020 Moshi Binyamini.</p>
<p>This is free software; see the source for copying conditions. There is NO WARRANTY, to the extent permitted by law.</p>
