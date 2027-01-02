---
title: "pinout(1)"
name: "pinout"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pinout/"
description: "pinout – GPIO Zero pinout tool"
---

<p>pinout – GPIO Zero pinout tool</p>
<p>A utility for querying GPIO pin-out information.</p> <h2>SYNOPSIS</h2>
<pre><code>pinout [-h] [-r REVISION] [-c] [-m] [-x]</code></pre><h2>DESCRIPTION</h2>
<p>A utility for querying Raspberry Pi GPIO pin-out information. Running <b>pinout</b> on its own will output a board diagram, and GPIO header diagram for the current Raspberry Pi. It is also possible to manually specify a revision of Pi, or (by Configuring Remote GPIO) to output information about a remote Pi.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a help message and exit</dd>
</dl><dl> 
<dt><b>-r REVISION, --revision REVISION</b></dt> 
<dd>Specifies a particular Raspberry Pi board revision code. The default is to autodetect revision of current device by reading <b>/proc/cpuinfo</b></dd>
</dl><dl> 
<dt><b>-c, --color</b></dt> 
<dd>Force colored output (by default, the output will include ANSI color codes if run in a color-capable terminal). See also <b>pinout --monochrome</b></dd>
</dl><dl> 
<dt><b>-m, --monochrome</b></dt> 
<dd>Force monochrome output. See also <b>pinout --color</b></dd>
</dl><dl> 
<dt><b>-x, --xyz</b></dt> 
<dd>Open pinout.xyz &lt;https://pinout.xyz/&gt; in the default web browser</dd>
</dl><h2>EXAMPLES</h2>
<p>To output information about the current Raspberry Pi:</p> 
<pre>$ pinout
</pre>
<p>For a Raspberry Pi model 3B, this will output something like the following:</p> 
<pre>Description        : Raspberry Pi 3B rev 1.2
Revision           : a02082
SoC                : BCM2837
RAM                : 1GB
Storage            : MicroSD
USB ports          : 4 (of which 0 USB3)
Ethernet ports     : 1 (100Mbps max. speed)
Wi-fi              : True
Bluetooth          : True
Camera ports (CSI) : 1
Display ports (DSI): 1
,--------------------------------.
| oooooooooooooooooooo J8     +====
| 1ooooooooooooooooooo        | USB
|                             +====
|      Pi Model 3B  V1.2         |
| |D      +---+               +====
| |S      |SoC|               | USB
| |I      +---+               +====
| |0               C|            |
|                  S|       +======
|                  I| |A|   |   Net
| pwr      |HDMI|  0| |u|   +======
`-| |------|    |-----|x|--------'
J8:
   3V3  (1) (2)  5V
 GPIO2  (3) (4)  5V
 GPIO3  (5) (6)  GND
 GPIO4  (7) (8)  GPIO14
   GND  (9) (10) GPIO15
GPIO17 (11) (12) GPIO18
GPIO27 (13) (14) GND
GPIO22 (15) (16) GPIO23
   3V3 (17) (18) GPIO24
GPIO10 (19) (20) GND
 GPIO9 (21) (22) GPIO25
GPIO11 (23) (24) GPIO8
   GND (25) (26) GPIO7
 GPIO0 (27) (28) GPIO1
 GPIO5 (29) (30) GND
 GPIO6 (31) (32) GPIO12
GPIO13 (33) (34) GND
GPIO19 (35) (36) GPIO16
GPIO26 (37) (38) GPIO20
   GND (39) (40) GPIO21
For further information, please refer to https://pinout.xyz/
</pre>
<p>By default, if stdout is a console that supports color, ANSI codes will be used to produce color output. Output can be forced to be <b>--monochrome</b>:</p> 
<pre>$ pinout --monochrome
</pre>
<p>Or forced to be <b>--color</b>, in case you are redirecting to something capable of supporting ANSI codes:</p> 
<pre>$ pinout --color | less -SR
</pre>
<p>To manually specify the revision of Pi you want to query, use <b>--revision</b>. The tool understands both old-style revision codes &lt;https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-revision-codes&gt; (such as for the model B):</p> 
<pre>$ pinout -r 000d
</pre>
<p>Or new-style revision codes &lt;https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#raspberry-pi-revision-codes&gt; (such as for the Pi Zero W):</p> 
<pre>$ pinout -r 9000c1
</pre>
<p><br/>
[image]</p><p>You can also use the tool with Configuring Remote GPIO to query remote Raspberry Pi's:</p> 
<pre>$ GPIOZERO_PIN_FACTORY=pigpio PIGPIO_ADDR=other_pi pinout
</pre>
<p>Or run the tool directly on a PC using the mock pin implementation (although in this case you'll almost certainly want to specify the Pi revision manually):</p> 
<pre>$ GPIOZERO_PIN_FACTORY=mock pinout -r a22042
</pre>
<h2>SEE ALSO</h2>
<p><b>pintest(1) &lt;https://manpages.debian.org/bookworm/pintest.1.en.html&gt;</b>, <b>remote-gpio(7) &lt;https://manpages.debian.org/bookworm/remote-gpio.7.en.html&gt;</b>, <b>gpiozero-env(7) &lt;https://manpages.debian.org/bookworm/gpiozero-env.7.en.html&gt;</b></p> <h2>Author</h2>
<p>Ben Nuttall</p> <h2>Copyright</h2>
<p>2015-2025 Ben Nuttall</p>
