---
title: "rpitalk-emulator(1)"
name: "rpitalk-emulator"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpitalk-emulator/"
description: "rpitalk-emulator – Raspberry Pi hardware speech synthesizer emulator"
---

<p>rpitalk-emulator – Raspberry Pi hardware speech synthesizer emulator</p>
 <h2>SYNOPSIS</h2>
<pre><code>rpitalk-emulator [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>rpitalk-emulator</b> provides software for turning a Raspberry Pi into a DECtalk-compatible hardware speech synthesizer.</p>
<p>It emulates legacy hardware speech synthesizers and uses Speech Dispatcher as a backend, allowing older software designed for DECtalk or LiteTalk devices to produce speech through modern text-to-speech engines.</p>
<p>The emulator listens on a serial device provided by the Raspberry Pi USB OTG (gadget) interface and processes incoming synth-style commands to generate speech output.</p>
<p>At startup, <b>rpitalk-emulator</b> reads a system configuration file to determine default settings. Any command-line options override the configuration file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b>, <b>--port</b> <b><i>device</i></b></dt> 
<dd>Serial port device name to use (for example, <b>ttyGS0</b> or <b>ttyUSB0</b>). Default is <b>ttyGS0</b>, which is typically created by the USB OTG (gadget) serial driver.  </dd> 
<dt><b>-e</b>, <b>--emulate</b> <b><i>dectlk|ltlk</i></b></dt> 
<dd>Select which hardware synthesizer to emulate.</dd>
</dl> <dl> 
<dt><b>dectlk</b></dt> 
<dd>Emulate a DECtalk-compatible device (default).</dd> 
<dt><b>ltlk</b></dt> 
<dd>Emulate a LiteTalk-compatible device.</dd>
</dl> 
<dl> 
<dt><b>-d</b>, <b>--debug</b> <b><i>level</i></b></dt> 
<dd>Set debug output level. A value of 0 disables debugging. Default is 0.  </dd> 
<dt><b>-t</b>, <b>--test</b> <b><i>speech|conn</i></b></dt> 
<dd>Run a built-in test instead of starting the emulator.</dd>
</dl> <dl> 
<dt><b>speech</b></dt> 
<dd>Perform a speech synthesis test using the selected emulation type.</dd> 
<dt><b>conn</b></dt> 
<dd>Perform a serial connection test on the selected serial device.</dd>
</dl>  <h2>CONFIGURATION FILE</h2>
<p>The file <i>/etc/rpitalk/emulator.conf</i> is read at startup if it exists.</p>
<p>It must contain a section named <b>[RPITalk]</b> and may define the following keys:</p>

<dl> 
<dt><b>port</b></dt> 
<dd>Serial port device name to use (for example, <b>ttyGS0</b>).  </dd> 
<dt><b>emulate</b></dt> 
<dd>Which synthesizer to emulate: <b>dectlk</b> or <b>ltlk</b>.  </dd> 
<dt><b>debug</b></dt> 
<dd>Debug level (integer, 0 disables debugging). <p>Command-line options override values from the configuration file.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Start the emulator using defaults:</p>

<pre>rpitalk-emulator</pre>
<p>Use a different serial device:</p>

<pre>rpitalk-emulator --port ttyUSB0</pre>
<p>Emulate a LiteTalk device:</p>

<pre>rpitalk-emulator --emulate ltlk</pre>
<p>Run the speech test:</p>

<pre>rpitalk-emulator --test speech</pre>
<p>Enable debugging output:</p>

<pre>rpitalk-emulator --debug 1</pre>
 <h2>FILES</h2>
<dl> 
<dt><i>/dev/ttyGS0</i></dt> 
<dd>Default USB OTG gadget serial device (accessed internally when port is set to <b>ttyGS0</b>).  </dd> 
<dt><i>/etc/rpitalk/emulator.conf</i></dt> 
<dd>System-wide configuration file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-speech-dispatcher/">speech-dispatcher</a></b>(1), <b><a href="/docs/linux/man/1-espeak-ng/">espeak-ng</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>John G Heim &lt;jheim@math.wisc.edu&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2026 John G Heim.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of the GNU General Public License version 3 or later.</p>
