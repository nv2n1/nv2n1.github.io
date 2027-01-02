---
title: "hcitop(1)"
name: "hcitop"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcitop/"
description: "hcitop – a simple dynamic view of HCI activity"
---

<p>hcitop - a simple dynamic view of HCI activity</p> <h2>SYNOPSIS</h2>
<pre><code>hcitop [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>hcitop</b> provides a dynamic real-time view of activity statistics for each HCI interface. The view is refreshed at regular intervals, and also on demand by pressing a key. To quit the program press the 'q' key, or use Ctrl-C.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Output a usage message and exit.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Output the version number and exit.</dd> 
<dt><b>-d</b><i> SEC,<b></b></i><b><b> --delay</b><b>=</b></b><i><b>SEC</b></i></dt> 
<dd>Set the interval at which the statistics are refreshed. SEC is a number of seconds and may include a decimal point or exponent.</dd>
</dl><h2>COLUMNS</h2> <dl> 
<dt><b>HCI</b></dt> 
<dd>The HCI name (&quot;hci0&quot;, etc.).</dd> 
<dt><b>BUS</b></dt> 
<dd>The bus name (&quot;UART&quot;, &quot;USB&quot;, etc.).</dd> 
<dt><b>ADDR</b></dt> 
<dd>The Bluetooth device address.</dd> 
<dt><b>FLAGS</b></dt> 
<dd>Status flags of the HCI. See <b>FLAGS</b> below.</dd> 
<dt><b>RX</b></dt> 
<dd>Total amount of data received since the HCI was last brought up.</dd> 
<dt><b>TX</b></dt> 
<dd>Total amount of data transmitted since the HCI was last brought up.</dd> 
<dt><b>RX/s</b></dt> 
<dd>Average rate of reception during the last refresh interval.</dd> 
<dt><b>TX/s</b></dt> 
<dd>Average rate of transmission during the last refresh interval.</dd>
</dl><h2>FLAGS</h2>
<p>An array of flag characters indicating the current status of the HCI. The flags are shown in the following order. The indicated letter appears when that flag is &quot;TRUE&quot;, a blank is shown when the flag is &quot;FALSE&quot;.</p> <dl> 
<dt><b>U</b></dt> 
<dd>The interface is &quot;Up&quot;.</dd> 
<dt><b>N</b></dt> 
<dd>The interface is initializing.</dd> 
<dt><b>R</b></dt> 
<dd>The interface is running.</dd> 
<dt><b>P</b></dt> 
<dd>Page scan is enabled.</dd> 
<dt><b>I</b></dt> 
<dd>Inquiry scan is enabled.</dd> 
<dt><b>A</b></dt> 
<dd>Authentication is enabled.</dd> 
<dt><b>E</b></dt> 
<dd>Encryption is enabled.</dd> 
<dt><b>Q</b></dt> 
<dd>The interface is currently inquiring (scanning) remote devices.</dd> 
<dt><b>X</b></dt> 
<dd>Raw mode is enabled.</dd>
</dl><h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-btmon/">btmon</a>(1)</b>, <b><a href="/docs/linux/man/1-hciconfig/">hciconfig</a>(1)</b>, <b><a href="/docs/linux/man/1-hcitool/">hcitool</a>(1)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
