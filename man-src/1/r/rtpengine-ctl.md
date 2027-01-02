---
title: "rtpengine-ctl(1)"
name: "rtpengine-ctl"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtpengine-ctl/"
description: "rtpengine-ctl – utility for sending commands to ngcp-rtpengine-daemon service"
---

<p>rtpengine-ctl – utility for sending commands to ngcp-rtpengine-daemon service</p> <h2>SYNOPSIS</h2>
<pre><code>rtpengine-ctl [ -h -config-file &lt;file&gt; -ip &lt;ipaddress&gt;[:&lt;port&gt;] -port &lt;port&gt; ] &lt;command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>rtpengine-ctl will send commands to the specified ngcp-rtpengine-daemon</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Will print a full list of supported commands.</dd> 
<dt>-config-file</dt> 
<dd>Path to rtpengine.conf file. It will use ip:port defined there to connect to the ngcp-rtpengine-daemon service.</dd> 
<dt>-ip</dt> 
<dd>ipaddress or ipaddress:port to use to connect to the ngcp-rtpengine-daemon. Defaults to 127.0.0.1</dd> 
<dt>-port</dt> 
<dd>port to use to connect to the ngcp-rtpengine-daemon. Defaults to 9900</dd>
</dl> <h2>SEE ALSO</h2>
<p>rtpengine(8)</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Victor Seva (vseva@sipwise.com)</p>
