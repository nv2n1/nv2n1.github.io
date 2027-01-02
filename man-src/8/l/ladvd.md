---
title: "ladvd(8)"
name: "ladvd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ladvd/"
description: "ladvd – send link layer advertisements"
---

<p>ladvd – send link layer advertisements</p> <h2>SYNOPSIS</h2>
<pre><code>ladvd [ -a ] [ INTERFACE ] [ INTERFACE ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>ladvd</b> sends LLDP (Link Layer Discovery Protocol) advertisements on all available interfaces. This makes connected hosts visible on managed switches. By default it will run as a privilege-separated daemon. Additional protocols can be enabled using the -C, -E, -F and -N options. Optionally a list of interfaces which <b>ladvd</b> should utilize can be supplied. Please note that only physical or bond/bridge interfaces can be specified, vlan interfaces can only be auto-detected.</p> <h2>INTERFACES</h2>
<p><b>ladvd</b> detects and uses all configured (UP) physical Ethernet interfaces by default, wireless interfaces can be enabled via the -w option. Additionally <b>ladvd</b> will recognize bundled interfaces (bridges, bonding) and use these to transmit additional information. The result is that normally it should not be necessary to specify interfaces on the <b>ladvd</b> command-line. The only reason for specifying interfaces is to explicitly exclude a particular interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd>Auto-enable protocols based on received packets (also enables receive mode).</dd> 
<dt>-d</dt> 
<dd>Dump pcap-compatible packets to stdout which can be piped to tcpdump (via &quot;| tcpdump -r -&quot;) or redirected to a file for further analysis.</dd> 
<dt>-e interface</dt> 
<dd>Exclude a particular interface, no packets will be transmitted on this interface.</dd> 
<dt>-f</dt> 
<dd>Run in the foreground and send logging to stderr.</dd> 
<dt>-h</dt> 
<dd>Print usage instructions.</dd> 
<dt>-m interface</dt> 
<dd>The management interface for this host. Addresses on this interface are auto-detected (IPv4 and IPv6).</dd> 
<dt>-n</dt> 
<dd>Use addresses of the management interface specified via -m for all interfaces.</dd> 
<dt>-o</dt> 
<dd>Run only once, useful for quick troubleshooting.</dd> 
<dt>-r</dt> 
<dd>Receive packets, and use them for various features.</dd> 
<dt>-s</dt> 
<dd>Be silent, don't transmit any packets.</dd> 
<dt>-q</dt> 
<dd>Use each interface's hwaddr the generate the chassis-id TLV. Not recommended because the chassis-id should be the same for all interfaces.</dd> 
<dt>-t</dt> 
<dd>Use Tun/Tap interfaces.</dd> 
<dt>-u user</dt> 
<dd>Switch to this user (defaults to ladvd)</dd> 
<dt>-v</dt> 
<dd>Increase logging verbosity.</dd> 
<dt>-w</dt> 
<dd>Use wireless interfaces.</dd> 
<dt>-y</dt> 
<dd>Save received peer hostname and port description in interface descriptions (requires SIOCSIFDESCR support) or Linux ifAliases. This also enables receive mode.</dd> 
<dt>-z</dt> 
<dd>Save received peer hostname and port name in interface descriptions (requires SIOCSIFDESCR support) or Linux ifAliases. This also enables receive mode.</dd> 
<dt>-c &lt;CC&gt;</dt> 
<dd>Specify a two-letter ISO 3166 country code (required for LLDP location support).</dd> 
<dt>-l &lt;location&gt;</dt> 
<dd>Specify the physical location of the host.</dd> 
<dt>-L</dt> 
<dd>Enable LLDP (Link Layer Discovery Protocol).</dd> 
<dt>-C</dt> 
<dd>Enable CDP (Cisco Discovery Protocol).</dd> 
<dt>-E</dt> 
<dd>Enable EDP (Extreme Discovery Protocol).</dd> 
<dt>-F</dt> 
<dd>Enable FDP (Foundry Discovery Protocol).</dd> 
<dt>-N</dt> 
<dd>Enable NDP (Nortel Discovery Protocol) formerly called SynOptics Network Management Protocol (SONMP).</dd>
</dl> <h2>AUTHOR</h2>
<p>Sten Spans &lt;sten@blinkenlights.nl&gt;</p>
