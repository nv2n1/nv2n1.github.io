---
title: "ubertooth(7)"
name: "ubertooth"
section: "7"
letter: "u"
url: "/docs/linux/man/7-ubertooth/"
description: "ubertooth – Project Ubertooth"
---

<p>ubertooth – Project Ubertooth</p> <h2>OVERVIEW</h2>
<p>Ubertooth is a platform for Bluetooth experimentation. It is able to sniff Bluetooth Smart (BLE), discover undiscoverable classic Bluetooth devices, and perform rudimentary sniffing of classic Bluetooth devices.</p>
<p>Ubertooth is <b>not</b> a Bluetooth dongle and it will not show up as one when running <b>hciconfig</b>.</p> <h2>COMMAND LINE TOOLS</h2>
<p>The following command line tools included in this package are the primary means of using Ubertooth. Refer to their manual pages for example usage and comprehensive documentation.</p>
<p>Useful commands:</p> <ul> <li><b>ubertooth-btle</b>(1) : BLE sniffing and other fun</li> <li><b>ubertooth-rx</b>(1) : Classic Bluetooth device discovery and rudimentary sniffing</li> <li><b>ubertooth-scan</b>(1) : Active scanning of undiscoverable devices</li> <li><b>ubertooth-afh</b>(1) : Detecting the AFH map of a Classic Bluetooth piconet</li> <li><b>ubertooth-ego</b>(1) : Yuneec E-Go electric skateboard sniffing</li>
</ul> <p>Utility commands:</p> <ul> <li><b>ubertooth-dfu</b>(1) : Firmware update tool</li> <li><b>ubertooth-dump</b>(1) : Dumping raw RF symbols to disk</li> <li><b>ubertooth-util</b>(1) : &quot;Everything else&quot;</li>
</ul> <p>Less useful commands:</p> <ul> <li><b>ubertooth-debug</b>(1) : Peeking and poking registers on the CC2400</li> <li><b>ubertooth-specan</b>(1) : Raw RSSI values used by graphical specan</li>
</ul> <h2>SUPPORT</h2>
<p>Ubertooth is an open source project maintained primarily by volunteers. Please keep that in mind when seeking support.</p>
<p>If you are having issues with a tool or believe you have found a bug, please file an issue on the project GitHub: ⟨https://github.com/greatscottgadgets/ubertooth⟩</p>
<p>For interactive support, join the <b>#ubertooth</b> IRC channel on Freenode.</p> <h2>COPYRIGHT</h2>
<p>The code and documentation for Project Ubertooth are Copyright 2010-2017 and are available under the terms of the GPLv2. Refer to <b>COPYING</b> for details. Ubertooth is a registered trademark of Great Scott Gadgets.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p>
