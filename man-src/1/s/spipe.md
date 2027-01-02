---
title: "spipe(1)"
name: "spipe"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spipe/"
description: "spipe – spiped client utility"
---

<p>spipe – spiped client utility</p> <h2>SYNOPSIS</h2>
<pre><code>spipe -t &lt;target socket&gt; -k &lt;key file&gt; [-b &lt;bind address&gt;] [-f | -g] [-j] [-o &lt;connection timeout&gt;]
spiped -v</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-t &lt;target socket&gt;</b></dt> 
<dd>Address to which <b>spipe</b> should connect. Must be in one of the following formats:</dd>
</dl>
<ul> <li>/absolute/path/to/unix/socket</li> <li>host.name:port</li> <li>[ip.v4.ad.dr]:port</li> <li>[ipv6::addr]:port</li>
</ul>
<dl> 
<dt><b>-k &lt;key file&gt;</b></dt> 
<dd>Use the provided key file to authenticate and encrypt. Pass &quot;-&quot; to read from standard input. Note that reading the key via standard input will make it impossible to read anything else via standard input, thereby limiting <b>spipe</b> to receiving data but not sending any.</dd> 
<dt><b>-b &lt;bind address&gt;</b></dt> 
<dd>Bind the outgoing address. If this is a network address, the port number may either be specified or left to the operating system. If you specify the port number, the operating system will not permit you to open a second connection until the first one has completely expired (i.e. the TCP state is no longer in the TIME-WAIT state).</dd> 
<dt><b>-f</b></dt> 
<dd>Use fast/weak handshaking: This reduces the CPU time spent in the initial connection setup by disabling the Diffie-Hellman handshake, at the expense of losing perfect forward secrecy.</dd> 
<dt><b>-g</b></dt> 
<dd>Require perfect forward secrecy by dropping connections if the other host is using the -f option.</dd> 
<dt><b>-j</b></dt> 
<dd>Disable transport layer keep-alives. (By default they are enabled.)</dd> 
<dt><b>-o &lt;connection timeout&gt;</b></dt> 
<dd>Timeout, in seconds, after which an attempt to connect to the target or a protocol handshake will be aborted (and the connection dropped) if not completed. Defaults to 5s.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version number.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>spiped</b>(1).</p>
