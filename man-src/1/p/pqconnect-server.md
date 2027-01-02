---
title: "pqconnect-server(1)"
name: "pqconnect-server"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pqconnect-server/"
description: "pqconnect-server – Post-Quantum Internet security layer"
---

<p>pqconnect-server – Post-Quantum Internet security layer</p> <h2>SYNOPSIS</h2>
<pre><code>pqconnect-server [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Display version</dd> 
<dt><b>-d</b>, <b>--keydir</b> DIRECTORY</dt> 
<dd>Directory containing long-term keys</dd> 
<dt><b>-k</b>, <b>--keyport</b> INTEGER RANGE</dt> 
<dd>UDP listening port for key server [0&lt;=x&lt;=65535]</dd> 
<dt><b>-p</b>, <b>--port</b> INTEGER RANGE</dt> 
<dd>UDP listening port [0&lt;=x&lt;=65535]</dd> 
<dt><b>-a</b>, <b>--addr</b> TEXT</dt> 
<dd>local IPv4 address</dd> 
<dt><b>-m</b>, <b>--mask</b> INTEGER RANGE</dt> 
<dd>netmask for private network [8&lt;=x&lt;=24]</dd> 
<dt><b>-i</b>, <b>--interface-name</b> TEXT</dt> 
<dd>PQConnect network interface name</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>enable verbose logging</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>enable even more verbose logging</dd> 
<dt><b>-H</b>, <b>--host-ip</b> TEXT</dt> 
<dd>IP address where decrypted traffic should arrive (required if PQConnect is running on a VM, for example)</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pqconnect(1), pqconnect-keygen(1), pqconnect-dns-query(1)</p>
