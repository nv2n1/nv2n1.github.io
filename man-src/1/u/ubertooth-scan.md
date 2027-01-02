---
title: "ubertooth-scan(1)"
name: "ubertooth-scan"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-scan/"
description: "ubertooth-scan – Scan frequency band active(Bluez) device scan and inquiry supported by Ubertooth"
---

<p>ubertooth-scan – Scan frequency band <b>active</b>(Bluez) device scan and inquiry supported by Ubertooth</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-scan [-s] [-x]</code></pre><h2>DESCRIPTION</h2>
<p>This tool uses a normal Bluetooth dongle to perform Inquiry Scans and Extended Inquiry scans of Bluetooth devices. It uses Ubertooth to discover undiscoverable devices and can use BlueZ to scan for discoverable devices.</p> <h2>EXAMPLES</h2>
<p>Use Ubertooth to discover devices and perform Inquiry Scan with BlueZ:</p>
 <pre>ubertooth-scan</pre> <p>Use BlueZ and Ubertooth to discover devices and perform Inquiry Scan and Extended Inquiry Scan:</p>
 <pre>ubertooth-scan -s -x</pre> <h2>OPTIONS</h2> <ul> <li><b>-s</b> : hci Scan - use BlueZ to scan for discoverable devices</li> <li><b>-x</b> : eXtended scan - retrieve additional information about target devices</li> <li><b>-t &lt;seconds&gt;</b> : scan Time - length of time to sniff packets. [Default: 20s]</li> <li><b>-e &lt;0-4&gt;</b> : Maximum Access Code Errors (default: 2)</li> <li><b>-b hciN</b> : Bluetooth device (default: hci0)</li> <li><b>-U&lt;0-7&gt;</b> : which Ubertooth device to use</li>
</ul> <h2>SEE ALSO</h2>
<p><b>ubertooth-rx</b>(1): Discover devices passively with Ubertooth</p>
<p><b>ubertooth</b>(7): overview of Project Ubertooth</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-scan</b>(1) is Copyright (c) 2010-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
