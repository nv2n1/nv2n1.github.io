---
title: "edsu(1)"
name: "edsu"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edsu/"
description: "edsu – Qualcomm Atheros Ethernet II Data Send Utility"
---

<p>edsu – Qualcomm Atheros Ethernet II Data Send Utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>edsu [options] file [file] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Send one or more files as a series of Ethernet II (IEEE 802.2) frames. Input files are sequentially read and sent over network as a continuous stream of standard Ethernet frames. All frames (except perhaps the last frame for each file) will contain 1500 bytes of file data. The receiving host may elect to concatenate frame data as frames arrive.</p>

<p>This program can be used to test remote Atheros UART-enabled powerline devices. The remote UART-enabled powerline device will remove frame headers and forward frame data to the local host as a serial data stream. No protocol is imposed on the serial data stream. For example, there is no indication of frame or file start or end within the stream. The retmote powerline device must be in <b>Transparent Mode</b> and configured to accept frames from the sending host. The remote host must also be ready to handle serial data as it arrives.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>d </b><i>xx:xx:xx:xx:xx:xx</i></dt> 
<dd>The Ethernet address of the destination device. If the destination device is a Linux, Mac OSX or Windows host then program <b>edru</b> can be used to receive and write frame data to <b>stdout</b> as a serial stream. If the destination device is an Atheros UART-enabled powerline device then received frame data will be converted to a serial data stream and forwared to the host connected to that device. In that case, the UART-enabled powerline device must be programmed with the address of the sending host.  </dd> 
<dt>-<b>e </b><i>ethertype</i></dt> 
<dd>The protocol (or ethertype) of interest expressed as a 16-bit hexadecimal integer. Prefix &quot;<b>0x</b>&quot; is optional. This filters out frames having any other ethertype. The default is <b>ETH_P_802_2</b> as defined in <b>if_ether.h</b>.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>The host interface used to send frames. The program default is &quot;<b>eth1</b>&quot; on Linux, &quot;<b>en0</b>&quot; on MacOSX or OpenBSD and &quot;<b>2</b>&quot; on Windows; however, if environment string &quot;<b>PLC</b>&quot; is defined, it supersedes the program default. Any interface specified on the command line supersedes all others.  </dd> 
<dt>-<b>p </b><i>seconds</i></dt> 
<dd>Pause time in seconds between sending each frame. Pauses may be necessary when the destination device is a UART-enabled powerline device because each frame must be converted and transmitted serially from the remote device to the remote host. Permitted pause times are <b>0</b> through <b>255</b> seconds. The default is <b>0</b>.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. This option has no effect at this time.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. This option displays outgoing frames on stdout in hexadecimal dump format as they are sent.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a text or binary file accessible from the local host.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example sends files <b>abc.txt</b> then <b>def.bin</b> to the remote Atheros UART-enabled powerline device <b>00:B0:52:BA:BE:55</b> over network interface <b>eth1</b>. There is a constant 1 second delay between each frame sent so that remote UART-enabled powerline devices have time to convert and forward each frame to their local host.</p>

<p> <br/> # edsu -ieth1 -d 00:b0:52:BA:BE:55 abc.txt def.bin</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>edru</b>(<b>1</b>) <b>efsu</b>(<b>1</b>),</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
