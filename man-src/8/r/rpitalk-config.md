---
title: "rpitalk-config(8)"
name: "rpitalk-config"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpitalk-config/"
description: "rpitalk-config – interactive configuration tool for RPITalk emulator"
---

<p>rpitalk-config – interactive configuration tool for RPITalk emulator</p>
 <h2>SYNOPSIS</h2>
<pre><code>rpitalk-config</code></pre><h2>DESCRIPTION</h2>
<p><b>rpitalk-config</b> is an interactive configuration script for the RPITalk hardware speech synthesizer emulator.</p>
<p>It reads default values from <i>/etc/rpitalk/emulator.conf</i> and prompts the user to select:</p>
 <ul> <li>which synthesizer to emulate (DECtalk or LiteTalk)</li> <li>which serial port to use</li> <li>the debug verbosity level</li>
</ul> <p>After collecting user input, <b>rpitalk-config</b> updates the following configuration files while preserving comments:</p>
 <ul> <li><i>/etc/rpitalk/emulator.conf</i></li> <li><i>/etc/rpitalk/gadget.conf</i></li>
</ul> <p>If the selected port is <b>ttyGS0</b>, USB gadget mode is enabled automatically in <i>/etc/rpitalk/gadget.conf .</i> For other ports, gadget mode is disabled.</p>
 <h2>CONFIGURATION FILES</h2>
<dl> 
<dt><i>/etc/rpitalk/emulator.conf</i></dt> 
<dd>Main configuration file for the emulator. The following keys are updated:  </dd>
</dl> <dl> 
<dt><b>emulate</b></dt> 
<dd>Which synthesizer to emulate: <b>dectlk</b> or <b>ltlk</b>.</dd> 
<dt><b>port</b></dt> 
<dd>Serial port device name (for example, <b>ttyGS0</b> or <b>ttyUSB0</b>).</dd> 
<dt><b>debug</b></dt> 
<dd>Debug verbosity level (0 to 3).</dd>
</dl> 
<dl> 
<dt><i>/etc/rpitalk/gadget.conf</i></dt> 
<dd>USB gadget configuration file. The following keys are updated:  </dd>
</dl> <dl> 
<dt><b>ENABLE_GADGET</b></dt> 
<dd>Set to 1 if the selected port is <b>ttyGS0</b>, otherwise 0.</dd> 
<dt><b>PRODUCT_ID</b></dt> 
<dd>USB product ID corresponding to the selected emulation type.</dd> 
<dt><b>SERIAL</b></dt> 
<dd>USB serial number string.</dd> 
<dt><b>PRODUCT</b></dt> 
<dd>USB product description string.</dd>
</dl>  <h2>INTERACTIVE OPERATION</h2>
<p>When run, the program:</p>
 <dl> 
<dt>1.</dt> 
<dd>Reads defaults from <i>/etc/rpitalk/emulator.conf .</i></dd> 
<dt>2.</dt> 
<dd>Prompts for an emulation type (1 = DECtalk, 2 = LiteTalk).</dd> 
<dt>3.</dt> 
<dd>Prompts for a serial port name.</dd> 
<dt>4.</dt> 
<dd>Prompts for a debug level (0 to 3).</dd> 
<dt>5.</dt> 
<dd>Writes the updated values to the configuration files.</dd>
</dl>  <h2>EXAMPLES</h2>
<p>Run the configuration tool:</p>

<pre>rpitalk-config</pre>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/rpitalk/emulator.conf</i></dt> 
<dd>RPITalk emulator configuration file.  </dd> 
<dt><i>/etc/rpitalk/gadget.conf</i></dt> 
<dd>RPITalk USB gadget configuration file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rpitalk-emulator</b>(1), <b><a href="/docs/linux/man/1-speech-dispatcher/">speech-dispatcher</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>John G Heim &lt;jheim@math.wisc.edu&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2026 John G Heim.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of the GNU General Public License version 3 or later.</p>
