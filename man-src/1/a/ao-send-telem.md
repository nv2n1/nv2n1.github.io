---
title: "ao-send-telem(1)"
name: "ao-send-telem"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ao-send-telem/"
description: "ao-send-telem – Re-transmit stored telemetry file"
---

<p>ao-send-telem – Re-transmit stored telemetry file</p> <h2>SYNOPSIS</h2>
<pre><code>ao-send-telem [-T tty-device] [--tty tty-device] [-D altos-device] [--device altos-device] [-F frequency (kHz)] [--frequency frequency (kHz)] [-R] [--realtime] &lt;flight.telem&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-T tty-device | --tty tty-device</dt> 
<dd>This selects which tty device ao-dumplog uses to communicate with the target device.</dd> 
<dt>-D AltOS-device | --device AltOS-device</dt> 
<dd>Search for a connected device. This requires an argument of one of the following forms:</dd>
<dd>TeleDongle:2 <br/> TeleDongle <br/> 2</dd> 
 
<dd>Leaving out the product name will cause the tool to select a suitable product, leaving out the serial number will cause the tool to match one of the available devices.</dd></dl>
<dl> 
<dt>-F kHz | --frequency kHz</dt> 
<dd>This selects which frequency to send the specified packets on.</dd> 
<dt>-R | --realtime</dt> 
<dd>This makes the program delay between packets in pad mode. Normally, pad mode packets are sent as quickly as possible.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>ao-send-telem</i> reads the specified flight telemetry log and re-transmits it via the specified ground station device</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
