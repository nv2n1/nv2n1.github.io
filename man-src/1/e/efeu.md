---
title: "efeu(1)"
name: "efeu"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efeu/"
description: "efeu – HomePlug AV Packet Reflector"
---

<p>efeu – HomePlug AV Packet Reflector</p>
 <h2>SYNOPSIS</h2>
<pre><code>efeu [options]</code></pre><h2>DESCRIPTION</h2>
<p>Read and reflect 802.3 Ethernet messages addressed to this host or the broadcast address. Do not display reflected frames.</p>

<p>The program is one example of a simple packet listener. Engineers and software developers can extend it to build custom sniffers or servers. The framework is present but additional features must be added.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e </b><i>ethertype</i></dt> 
<dd>The protocol (or ethertype) of interest expressed as a 16-bit hexadecimal integer. Prefix &quot;<b>0x</b>&quot; is optional. This filters out frames having any other ethertype. The default is <b>ETH_P_802_2</b> as defined in <b>if_ether.h</b>.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Names the host ethernet interface to watch. The named interface, such as eth0, eth1 and so on, must be connected to a HomePlug AV ethernet-to-powerline bridge adapter to receive any HomePlug AV traffic. The default interface is <b>eth1</b>.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. Suppress the printing of the normal message descriptions on <b>stdout</b>.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is 50 milliseconds.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. Displays incoming frames in hexadecimal dump format on <b>stdout</b>. This option is independent of option <b>-a</b> which prints VS_ARPC message text on stderr.  </dd> 
<dt>-<b>?</b>, --<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>, --<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using. See the HomePlug AV Specification for a description of all HomePlug AV message types. See the Qualcomm Atheros INT6000 Firmware Reference Manual for a description of Atheros Vendor Specific message types.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command monitors the default interface <b>eth1</b> for HomePlug AV traffic and dumps detected frames on the console as they occur. Terminate the foreground process by typing <b>^C</b> or <b>^Z</b> at the console. This program is usually run in a separate console window when performing other toolkit operations.</p>

<p> <br/> # efeu</p>

<p>The following command monitors host interface <b>eth4</b> for incoming HomePlug AV frames and dumps writes them to file <b>efeu.log</b>. Frames are printed in hexadecimal dump format because option <b>-v</b> is present. Terminate the foreground process by typing ^C or ^Z at the console.</p>

<p> <br/> # efeu -v -i eth4 &gt; efeu.log</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify management message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>efru</b>(<b>1</b>), <b>efsu</b>(<b>1</b>), <b>hpav</b>(<b>1</b>), <b>mme</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
