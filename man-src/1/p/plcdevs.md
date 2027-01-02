---
title: "plcdevs(1)"
name: "plcdevs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcdevs/"
description: "plcdevs – Qualcomm Atheros Powerline Device Enumerator"
---

<p>plcdevs – Qualcomm Atheros Powerline Device Enumerator</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcdevs [options]</code></pre><h2>DESCRIPTION</h2>
<p>Search host Ethernet interfaces for local Atheros powerline devices. This program is useful on host computers having multiple interface cards and powerline device are connected to only one or two of them.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Intellon Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p>
 <h2>EXAMPLES</h2>
<p>The following example searches host Ethernet interfaces for powerline devices. We can see that there are three network interfaces present but interface <b>eth3</b> is the only one having a local powerline device connected.</p>

<p> <br/> # plcdevs <br/> eth2 00:0f:EA:4b:98:CA 010.234.095.003 <br/> eth3 00:0F:EA:4B:98:CB 010.234.094.099 AR7400 INT7400-MAC-Test mac-release 2011/02/09 14:59:43 OCAFAE01494 <br/> eth4 00:50:04:A5:D8:98 192.168.099.001</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>ifs</b>(<b>1</b>), <b>plcnets</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
