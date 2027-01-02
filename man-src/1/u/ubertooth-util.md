---
title: "ubertooth-util(1)"
name: "ubertooth-util"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-util/"
description: "ubertooth-util – general purpose Ubertooth utility"
---

<p>ubertooth-util – general purpose Ubertooth utility</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-util [-abcdefghijk-ellemenop-qrstuvwxyZ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ubertooth-util</b>(1) is a catch-all tool for doing generally useful things with, to, and about Ubertooth. To get firmware revision and compile information, run:</p>
 <pre>ubertooth-util -vV</pre> <p>To fully reset Ubertooth, run:</p>
 <pre>ubertooth-util -r</pre> <p>Other options are available for modifying LED states, setting channel, and performing miscellaneous radio-related actions. Refer to the [OPTIONS][] section for full details.</p>
<p>The utility also includes a simple range test tool for use with two Uberteeth. Refer to [RANGE TEST][] for full details.</p> <h2>OPTIONS</h2>
<p>Common options:</p> <ul> <li><b>-v</b> : get firmware revision number</li> <li><b>-V</b> : get compile info</li> <li><b>-I</b> : identify ubertooth device by flashing all LEDs</li> <li><b>-d[0-1]</b> : get/set all LEDs</li> <li><b>-l[0-1]</b> : get/set USR LED</li> <li><b>-S</b> : stop current operation</li> <li><b>-r</b> : full reset</li> <li><b>-U&lt;0-7&gt;</b> : set ubertooth device to use</li>
</ul> <p>Radio options:</p> <ul> <li><b>-a[0-7]</b> : get/set power amplifier level</li> <li><b>-c[2400-2483]</b> : get/set channel in MHz</li> <li><b>-C[0-78]</b> : get/set channel</li> <li><b>-q[1-225 (RSSI threshold)]</b> : start LED spectrum analyzer</li> <li><b>-t</b> : intitiate continuous transmit test</li> <li><b>-z</b> : set squelch level</li>
</ul> <p>Range test:</p> <ul> <li><b>-e</b> : start repeater mode</li> <li><b>-m</b> : display range test result</li> <li><b>-n</b> : initiate range test</li>
</ul> <p>Miscellaneous:</p> <ul> <li><b>-f</b> : activate flash programming (DFU) mode</li> <li><b>-i</b> : activate In-System Programming (ISP) mode</li> <li><b>-b</b> : get hardware board id number</li> <li><b>-p</b> : get microcontroller Part ID</li> <li><b>-s</b> : get microcontroller serial number</li>
</ul> <h2>RANGE TEST</h2>
<p>Using two Uberteeth it is possible to perform a range test. One Ubertooth acts as a repeated by running:</p>
 <pre>ubertooth-util -e</pre> <p>A second Ubertooth (the sender) initiates the range test by running:</p>
 <pre>ubertooth-util -n</pre> <p>During the range test the sender Ubertooth will transmit data packets at increasing power level, listening for repeats from the repeater Ubertooth. The receiving Ubertooth will validate that the received data was not corrupted in flight.</p>
<p>The range test results can be displayed on the sender Ubertooth's system by running:</p>
 <pre>ubertooth-util -m</pre> <p>Note that the range test transmits the Cortex M3 microcontroller's serial number. If you do not wish to broadcast that information wirelessly, do not use the range test functionality.</p> <h2>SEE ALSO</h2>
<p><b>ubertooth</b>(7): overview of Project Ubertooth</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-util</b>(1) is Copyright (c) 2010-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
