---
title: "ttyrecv(1)"
name: "ttyrecv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttyrecv/"
description: "ttyrecv – Serial Line Rate Tester (Receive)"
---

<p>ttyrecv – Serial Line Rate Tester (Receive)</p>
 <h2>SYNOPSIS</h2>
<pre><code>ttyrecv [options] [&gt;stdout]</code></pre><h2>DESCRIPTION</h2>
<p>Receive data from a serial device. The primary purpose of this program is to receive data over a serial port for a specified time duration.</p>

<p>The ttyrecv program exits after the receive time (see <b>-t</b>) has elapsed.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>AMP</b> man page for an overview and installation instructions.</p>
 <h2>COMMENTS</h2>
<p>This program does not yet support Windows platforms.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>c</b></dt> 
<dd>Consume all data received (do not print to standard output).  </dd> 
<dt>-<b>l </b><i>file</i></dt> 
<dd>The serial port file to read data from. The default is <b>/dev/ttyS0</b>.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Print the receive rate to standard output after the receive time has elapsed.  </dd> 
<dt>-<b>s </b><i>speed</i></dt> 
<dd>The serial baud rate. Supported baud rates are <b>0</b>, <b>50</b>, <b>75</b>, <b>110</b>, <b>134</b>, <b>150</b>, <b>200</b>, <b>300</b>, <b>600</b>, <b>1200</b>, <b>1800</b>, <b>2400</b>, <b>4800</b>, <b>9600</b>, <b>19200</b>, <b>38400</b>, <b>57600</b>, <b>115200</b>, <b>230400</b>, <b>460800</b>, <b>500000</b> and <b>921600</b>.  </dd> 
<dt>-<b>t </b><i>time</i></dt> 
<dd>Receive for <b>time</b> seconds. The default is 10 seconds.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>?</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>int6kuart</b>(<b>1</b>), <b>ttysend</b>(<b>1</b>),</p>
 <h2>CREDITS</h2><p> Charles Maier <br/> Nathaniel Houghton</p>
