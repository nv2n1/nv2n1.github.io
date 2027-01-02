---
title: "edru(1)"
name: "edru"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edru/"
description: "edru – Qualcomm Atheros Ethernet II Data Read Utility"
---

<p>edru – Qualcomm Atheros Ethernet II Data Read Utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>edru [options] [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Listen for incoming Ethernet II frames and write frame data, less header information, to stdout as a binary data stream. Since frame data can contain anything, users should direct output to a file or pipe it through some type of filter to prevent corruption of the terminal session. If all incoming data is known to be ASCII then directing stdout to the console should not cause any problems.</p>

<p>This program can be used to test remote Atheros UART-enabled powerline devices. Remote device package serial data from their local host as Ethernet II frames and forwared them over the powerline to a specific destination. The destination must be the Ethernet address of the receiving host. This program reads such frames, discards the frame headers and writes the frame dat on stdout. Data should appear exactly as sent by the remote hos.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e </b><i>ethertype</i></dt> 
<dd>The protocol (or ethertype) of interest expressed as a 16-bit hexadecimal integer. Prefix &quot;<b>0x</b>&quot; is optional. This filters out frames having any other ethertype. The default is <b>ETH_P_802_2</b> as defined in <b>if_ether.h</b>.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>The host interface used to read frames. The default is &quot;<b>eth1</b>&quot; because most people use &quot;eth0&quot; as their principle network connection; however, if the string &quot;<b>PLC</b>&quot; is defined in the environment then it will over-ride the program default. Any interface specified on the command line will over-ride the default.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Quiet mode. This option has no effect at this time.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is 50 milliseconds.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Verbose mode. This option has no effect at this time.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>None.</p>
 <h2>EXAMPLES</h2>
<p>The following example monitors host interface <b>eth1</b> for incoming 802.2 Ethernet frames and writes frame data to <b>stdout</b>. In this case, <b>stdout</b> is the console. Frame data is written, as it arrives, and forms a single output stream. Directing output to the console may corrupt your terminal session, forcing you to close the console window and open another one.</p>

<p> <br/> # edru -ieth1</p>

<p>The next example does the same thing but directs output to file <b>test.log</b>. The output file may be inspected using a binary hex editor. The programs continues to read and write until interrupted using <b>ctrl-c</b> or <b>ctrl-z</b>.</p>

<p> <br/> # edru -ieth1 &gt; test.log</p>

<p>The next example does the same thing but pipes output into program <b>hexdmp</b> which displays data in hexadecimal format. This prevents terminal session corruptions caused by binary data. Program<b>hexdmp</b> may not be provided with the toolkit.</p>

<p> <br/> # edru -ieth1 | hexdmp</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>efsu</b>(<b>1</b>), <b>hpav</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
