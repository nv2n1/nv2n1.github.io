---
title: "irpipe(1)"
name: "irpipe"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irpipe/"
description: "irpipe – tool to send data to lircd over /dev/irpipe kernel device."
---

<p><b>irpipe</b> - tool to send data to lircd over /dev/irpipe kernel device.</p> <h2>SYNOPSIS</h2>
<p>irpipe [options] &lt;file</p><p>irpipe --read [options] &gt;file</p><p>irpipe --filter [options] &lt;infile &gt;outfile</p><h2>DESCRIPTION</h2>
<p>irpipe is designed to feed data to <a href="/docs/linux/man/8-lircd/">lircd</a>(8) over a /dev/irpipe device. It's a tool to enter test data to lircd in a way which is identical to real data from /dev/lirc devices.</p>
<p>irpipe uses two formats: text and binary. The binary format is documented in the <a href="/docs/linux/man/4-lirc/">lirc</a>(4) manual page. The text format is as defined in <a href="/docs/linux/man/1-mode2/">mode2</a>(1).</p>
<p>The irpipe driver allows user to set the features returned by the <b>LIRC_GET_FEATURES</b> ioctl. These are documented in <a href="/docs/linux/man/4-lirc/">lirc</a>(4).</p>
<p>The irpipe kernel device is often not built in packaged lirc versions. See [KERNEL DRIVER] below.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <b>--device=driver</b></dt> 
<dd>Set kernel device, default is /dev/irpipe0.</dd> 
<dt><b>-b</b> <b>--bin2text</b></dt> 
<dd>Convert binary data to text.</dd> 
<dt><b>-t</b> <b>--text2bin</b></dt> 
<dd>Convert text data to binary.</dd> 
<dt><b>-s</b> <b>--add-sync</b></dt> 
<dd>Add long initial sync on converted output. This is often required for lircd to be able to decode data, in particular if keys are not repeated.</dd> 
<dt><b>-f</b> <b>--filter</b></dt> 
<dd>Send data from stdin to stdout</dd> 
<dt><b>-r</b> <b>--read</b></dt> 
<dd>Send data from kernel device to stdout. This option is experimental and not tested.</dd> 
<dt><b>-l</b><b>--length</b>=<i>bits</i></dt> 
<dd>Set kernel device signal length. This is only meaningful on LIRCCODE device emulation.</dd> 
<dt><b>-F</b><b>--features</b>=<i>bitmask</i></dt> 
<dd>Set the features bitmask, as returned by the <b>LIRC_GET_FEATURES</b> ioctl. See <a href="/docs/linux/man/4-lirc/">lirc</a>(4) for more.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Display usage summary.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>Display version.   </dd>
</dl> <h2>KERNEL DRIVER</h2>
<p>The irpipe tool is designed to work with the irpipe kernel driver, although the --filter option works without it. This driver is often not built in packaged versions. If this is the case, the driver can be built from sources in the drivers/irpipe directory. This requires kernel sources installed. The drivers/irpipe/README provides information on building and installing the driver.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lircd/">lircd</a>(8)</b> <br/> <b><a href="/docs/linux/man/4-lirc/">lirc</a>(4)</b></p>
