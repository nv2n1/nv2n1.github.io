---
title: "hpav(1)"
name: "hpav"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpav/"
description: "hpav – HomePlug AV Packet Listener"
---

<p>hpav – HomePlug AV Packet Listener</p>
 <h2>SYNOPSIS</h2>
<pre><code>hpav [options]</code></pre><h2>DESCRIPTION</h2>
<p>Display HomePlug AV Ethernet messages sent by a local powerline device to the host or the broadcast address. Do not display HomePlug AV frames sent from the host to powerline devices or forwarded over powerline through the local powerline devices.</p>

<p>The program is an example of a simple packet listener and daemon. Engineers and software developers can extend it to build custom sniffers or servers. The framework is present but additional features must be added.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Names the host ethernet interface to watch. The named interface, such as eth0, eth1 and so on, must be connected to a HomePlug AV ethernet-to-powerline bridge adapter to receive any HomePlug AV traffic. The default interface is <b>eth1</b>.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. Suppress the printing of the normal message descriptions on <b>stdout</b>.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. Displays incoming frames in hexadecimal dump format on <b>stdout</b>. This option is independent of option <b>-a</b> which prints VS_ARPC message text on stderr.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using. See the HomePlug AV Specification for a description of all HomePlug AV message types. See the Qualcomm Atheros INT6000 Firmware Reference Manual for a description of Atheros Vendor Specific message types.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command monitors the default host interface <b>eth1</b> for HomePlug AV traffic and dumps detected frames on the console as they arrive. To terminate the process, type <b>^C</b> or <b>^Z</b> at the console. This program is usually run in a separate console window while performing powerline operations.</p>

<p> <br/> # hpav</p>

<p>The following command monitors host interface <b>eth4</b> for incoming HomePlug AV frames and dumps writes them to file <b>hpav.log</b>. Frames are printed in hexadecimal dump format because option <b>-v</b> is present. Terminate the foreground process by typing ^C or ^Z at the console.</p>

<p> <br/> # hpav -v -i eth4 &gt; hpav.log</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify management message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>efru</b>(<b>1</b>), <b>efsu</b>(<b>1</b>), <b>mme</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
