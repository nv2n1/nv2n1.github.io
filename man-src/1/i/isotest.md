---
title: "isotest(1)"
name: "isotest"
section: "1"
letter: "i"
url: "/docs/linux/man/1-isotest/"
description: "isotest – ISO testing"
---

<p>isotest - ISO testing</p> <h2>SYNOPSIS</h2>
<pre><code>isotest &lt;MODE&gt; [OPTIONS] [bdaddr] [bdaddr1]...</code></pre><h2>DESCRIPTION</h2>
<p><b>isotest(1)</b> is used to test Isochronous (CIS/BIS) communications on the BlueZ stack</p> <h2>MODES</h2> <dl> 
<dt><b>-d, --dump=[FILE] Listen and dump incoming data</b></dt> 
<dd>(CIS server/BIS broadcaster) and optionally save the contents to <i>FILE</i>.</dd>
</dl><dl> 
<dt><b>-c<i>,</i><b> --reconnect</b></b></dt> 
<dd>Reconnect (CIS client).</dd> 
<dt><b>-m<b>,</b><b> --multiple</b></b></dt> 
<dd>Multiple connects (CIS client).</dd>
</dl><dl> 
<dt><b>-r, --receive=[FILE] Receive (CIS server/BIS broadcast receiver) and</b></dt> 
<dd>optionally save the contents to <i>FILE</i>.</dd> 
<dt><b>-s, --send=[FILE] Connect and send (CIS client/BIS broadcaster), can</b></dt> 
<dd>optionally use contents from <i>FILE</i>.</dd>
</dl><dl> 
<dt><b>-n<i>,</i><b> --silent</b></b></dt> 
<dd>Connect and be silent (CIS client/BIS broadcaster).</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-b<b>,</b><b></b></b><i><b>--bytes</b><b>=</b></i><b><b>&lt;SIZE&gt;</b></b></dt> 
<dd>Send or Receive packet size</dd> 
<dt><b>-i<b>,</b><b></b></b><i><b>--index</b><b>=</b></i><b><b>&lt;NUM&gt;</b></b></dt> 
<dd>Select the specified HCI device index. <i>hciNUM</i> is also acceptable.</dd> 
<dt><b>-j<i>,</i><b></b></b><i><b>--jitter</b><b>=</b></i><b><b>&lt;JITTER&gt;</b></b></dt> 
<dd>Socket jitter buffer.</dd>
</dl><p>-h, --help</p> <dl> 
<dt><b>-q<b>,</b><b> --quiet</b></b></dt> 
<dd>Disables packet logging.</dd> 
<dt><b>-t<b>,</b><b></b></b><i><b>--timeout</b><b>=</b></i><b><b>&lt;USEC&gt;</b></b></dt> 
<dd>Socket send timeout.</dd> 
<dt><b>-C<b>,</b><b> --continue</b></b></dt> 
<dd>Continuously send packets starting over in case of a file.</dd> 
<dt><b>-W<b>,</b><b></b></b><i><b>--defer</b><b>=</b></i><b><b>&lt;SEC&gt;</b></b></dt> 
<dd>Enable deferred setup.</dd> 
<dt><b>-M<b>,</b><b></b></b><i><b>--mtu</b><b>=</b></i><b><b>&lt;SDU&gt;</b></b></dt> 
<dd>Socket QoS SDU.</dd>
</dl><dl> 
<dt><b>-S, --sca/adv-interval=&lt;SCA/INTERVAL&gt;</b></dt> 
<dd>Socket QoS CIS SCA/BIS advertising interval.</dd>
</dl><dl> 
<dt><b>-P<b>,</b><b></b></b><i><b>--packing</b><b>=</b></i><b><b>&lt;PACKING&gt;</b></b></dt> 
<dd>Socket QoS Packing.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>PACKING</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x00</b></td> <td>Sequential</td> </tr> <tr> <td style="border-right-style: solid;"><b>0x01</b></td> <td>Interleaved</td> </tr>
</table> <dl> 
<dt><b>-F,<b></b></b><i><b>--framing</b><b>=</b></i><b><b>&lt;FRAMING&gt;</b></b></dt> 
<dd>Socket QoS Framing.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>FRAMING</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x00</b></td> <td>Unframed</td> </tr> <tr> <td style="border-right-style: solid;"><b>0x01</b></td> <td>Framed</td> </tr>
</table> <dl> 
<dt><b>-I,<b></b></b><i><b>--interval</b><b>=</b></i><b><b>&lt;USEC&gt;</b></b></dt> 
<dd>Socket QoS Interval.</dd> 
<dt><b>-L<b>,</b><b></b></b><i><b>--latency</b><b>=</b></i><b><b>&lt;MSEC&gt;</b></b></dt> 
<dd>Socket QoS Latency.</dd> 
<dt><b>-Y<b>,</b><b></b></b><i><b>--phy</b><b>=</b></i><b><b>&lt;PHY&gt;</b></b></dt> 
<dd>Socket QoS PHY.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>PHY</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x01</b></td> <td>LE 1M</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x02</b></td> <td>LE 2M</td> </tr> <tr> <td style="border-right-style: solid;"><b>0x03</b></td> <td>LE Coded</td> </tr>
</table> <dl> 
<dt><b>-R,<b></b></b><i><b>--rtn</b><b>=</b></i><b><b>&lt;NUM&gt;</b></b></dt> 
<dd>Socket QoS retransmissions.</dd> 
<dt><b>-B<b>,</b><b></b></b><i><b>--preset</b><b>=</b></i><b><b>&lt;PRESET&gt;</b></b></dt> 
<dd>Socket QoS preset.</dd>
</dl><p>-G, --CIG/BIG=&lt;ID&gt; Socket QoS CIG/BIG ID.</p>
<p>-T, --CIS/BIS=&lt;ID&gt; Socket QoS CIS/BIS ID.</p> <dl> 
<dt><b>-V<b>,</b><b></b></b><i><b>--type</b><b>=</b></i><b><b>&lt;TYPE&gt;</b></b></dt> 
<dd>Socket destination address type:</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>TYPE</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>le_public</b></td> <td>LE Public Address</td> </tr> <tr> <td style="border-right-style: solid;"><b>le_random</b></td> <td>LE Random Address</td> </tr>
</table> <dl> 
<dt><b>-e,<b></b></b><i><b>--enc</b><b>=</b></i><b><b>&lt;ENCRYPTION&gt;</b></b></dt> 
<dd>Socket QoS BIG Encryption</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>ENCRYPTION</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>0x00</b></td> <td>BIG unencrypted</td> </tr> <tr> <td style="border-right-style: solid;"><b>0x01</b></td> <td>BIG encrypted</td> </tr>
</table> <dl> 
<dt><b>-k,<b></b></b><i><b>--bcode</b><b>=</b></i><b><b>&lt;BCODE&gt;</b></b></dt> 
<dd>Socket QoS Broadcast Code</dd> 
<dt><b>-N<b>,</b><b></b></b><i><b>--nbis</b><b>=</b></i><b><b>&lt;NBIS&gt;</b></b></dt> 
<dd>Number of BISes to create as part of a BIG (BIS broadcaster) or to synchronize to (BIS broadcast receiver)</dd>
</dl><h2>EXAMPLES</h2> <h3>Unicast Central</h3> 
<pre>$ tools/isotest -s XX:XX:XX:XX:XX:XX
</pre>
<h3>Unicast Central connecting to 2 peers using CIG 0x01</h3> 
<pre>$ tools/isotest -G 0x01 -s XX:XX:XX:XX:XX:XX YY:YY:YY:YY:YY:YY
</pre>
<h3>Unicast Peripheral</h3> 
<pre>$ tools/isotest -d
</pre>
<h3>Broadcaster</h3> 
<pre>$ tools/isotest -s 00:00:00:00:00:00
</pre>
<h3>Broadcast Receiver using hci1</h3> 
<pre>$ tools/isotest -i hci1 -d XX:XX:XX:XX:XX:XX
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Luiz Augusto Von Dentz &lt;luiz.von.dentz@intel.com&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
