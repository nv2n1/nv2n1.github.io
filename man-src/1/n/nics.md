---
title: "nics(1)"
name: "nics"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nics/"
description: "nics – Host Network Interface Enumerator"
---

<p>nics – Host Network Interface Enumerator</p>
 <h2>SYNOPSIS</h2>
<pre><code>nics</code></pre><h2>DESCRIPTION</h2>
<p>Search host for Ethernet interfaces and display the interface index, hardware address, IP address, interface name and interface description on stdout. This provides a simple, consistent, cross-platform format for presenting interface information to scripts and user applications.</p>
 <h2>COMMENTS</h2>
<p>This program illustrates use of basic Atheros Ethernet interface C functions. See program <b>ifs</b> for an alternative C++ implementation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Intellon Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p>
 <h2>EXAMPLES</h2>
<p>The following example searches a <b>Linux</b> host and displays information about available interfaces.</p>

<p> <br/> # nics <br/> 2 00:50:04:A5:D8:98 000.000.000.000 eth4 eth4 <br/> 3 00:0F:EA:4B:98:CB 192.168.172.239 eth3 eth3</p>

<p>The following example searches a <b>MacOSX</b> host and displays information about available interfaces. Observe that interface names are varied.</p>

<p> <br/> # nics <br/> 4 00:26:BB:52:DD:A8 192.168.172.149 en0 en0 <br/> 6 04:1E:64:F0:FB:EC 000.000.000.000 en1 en1</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>ifs</b>(<b>1</b>), <b>nics</b>(<b>1</b>), <b>pcapdevs</b>(<b>1</b>), <b>plcnets</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
