---
title: "aprx-stat(8)"
name: "aprx-stat"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aprx-stat/"
description: "aprx-stat – statistics utility for aprx(8)"
---

<p><b>aprx-stat</b> - statistics utility for <b>aprx</b>(8)</p> <h2>SYNOPSIS</h2>
<pre><code>aprx-stat [-t] [-f/var/run/aprx.state] {-S|-x|-X}</code></pre><h2>DESCRIPTION</h2>
<p><b>aprx-stat</b> is a statistics utility for <b>aprx</b>(8) program.</p>
 <h2>OPTIONS</h2>
<p>The <b>aprx-stat</b> has following runtime options:</p>
<dl> 
<dt><b>-f <i>/var/run/aprx.state</i></b></dt> 
<dd>Turn on verbose debugging, outputs data to STDOUT.</dd> 
<dt><b>-S</b></dt> 
<dd>SNMP data mode, current counter and gauge values.</dd> 
<dt><b>-t</b></dt> 
<dd>Use UNIX <i>time_t</i> for timestamps, instead of human readable text format.</dd> 
<dt><b>-x</b></dt> 
<dd>Lattest of extended historical gauge values. This gives for each input interface</dd>
</dl> <ul> <li>SNMP data</li> <li>last 90 of 1 minute values,</li> <li>10 of 10 minute values,</li> <li>3 of 60 minute values.</li>
</ul> <dl> 
<dt><b>-X</b></dt> 
<dd>Full extended historical gauge values. This gives all the contents of historical value data ring-buffers.</dd>
</dl> <ul> <li>SNMP data</li> <li>1 minute resolution: 24 hours</li> <li>10 minute resolution: 7 days</li> <li>60 minute resolution: 3 months</li>
</ul>  <h2>SNMP DATA OUTPUT</h2>
<p>For each interface feeding AX.25 packets and/or KISS frames to this program, there are following kind of</p>
<pre>SNMP  /dev/ttyUSB1   798282 11088   0  0     3
SNMP  ax0   798282 11088   0  0     7
SNMP  ax1   798282 11088   0  0     94</pre>
<p>where columns are:</p>
<ul> <li>&quot;SNMP&quot; - keyword</li> <li>Interface (AX.25 IF name, or serial port device name)</li> <li>Received byte counter</li> <li>Received frame (packet) counter</li> <li><i>Dropped</i> byte counter</li> <li><i>Dropped</i> frame counter</li> <li>Age in seconds of last update of this statistics.  </li>
</ul> <h2>EXTENDED DATA OUTPUT</h2>
<p>Extended data output gives formatted historical periodic accumulates of interface traffic counters, and Erlang value estimates based on that.</p>

<pre>SNMP  /dev/ttyUSB1   816675 11332   0  0     15
1min data
2007-12-24 14:10  /dev/ttyUSB1  1m    374    6      0    0   0.047  0.000
2007-12-24 14:09  /dev/ttyUSB1  1m    377    5      0    0   0.047  0.000
2007-12-24 14:08  /dev/ttyUSB1  1m    347    5      0    0   0.043  0.000
2007-12-24 14:07  /dev/ttyUSB1  1m    140    2      0    0   0.018  0.000
•••
10min data
2007-12-24 14:10  /dev/ttyUSB1 10m   3829   55      0    0   0.048  0.000
2007-12-24 14:00  /dev/ttyUSB1 10m   2182   28      0    0   0.027  0.000
2007-12-24 13:50  /dev/ttyUSB1 10m   3205   44      0    0   0.040  0.000
2007-12-24 13:40  /dev/ttyUSB1 10m   3811   50      0    0   0.048  0.000
•••
60min data
2007-12-24 14:00  /dev/ttyUSB1 60m  22510  295      0    0   0.047  0.000
2007-12-24 13:00  /dev/ttyUSB1 60m  24886  347      0    0   0.052  0.000
•••</pre>
<p>The output repeats for all interfaces.</p>
<p>The SNMP dataset is given in the beginning, and described above. Then each extended output line has following fields:</p>
<ul> <li>Timestamp is two fields, date and time (in minute resolution) is in UTC.</li> <li>Alternate timestamp format is UNIX <i>time_t</i> as an integer, counting seconds from epoch, and as single field.</li> <li>Interface name is same as in SNMP case.</li> <li>Data qualifier tells what integration period the data is valid for: <i>1m</i>, <i>10m</i>, <i>60m</i>.</li> <li>Counter of received bytes on interface (including KISS flags etc.)</li> <li>Counter of received frames.</li> <li>Counter of dropped bytes.</li> <li>Counter of dropped frames.</li> <li>Reception <i>Erlang</i> value estimate.</li> <li>Dropped bytes <i>Erlang</i> value estimate.</li>
</ul>   <h2>SEE ALSO</h2>
<p><b>aprx</b>(8)</p>
 <h2>CONFIGURATION FILE</h2>
<p>There is no configuration file.</p>
 <h2>NOTES: ERLANG</h2>
<p>The <i>Erlang</i> is telecom measurement of channel occupancy, and in this application sense it does tell how much traffic there is on the radio channel.</p>
<p>Most radio transmitters are not aware of all transmitters on channel, and thus there can happen a collision causing loss of both messages. The higher the channel activity, the more likely that collision is. For further details, refer to statistical mathematics books, or perhaps on Wikipedia.</p>
<p>In order to measure channel activity, the <b>aprx</b> program suite has these built-in statistics counter and summary estimators.</p>
<p>The <i>Erlag</i> value that the estimators present are likely somewhat <i>underestimating</i> the true channel occupancy simply because it calculates estimate of channel bit transmit rate, and thus a per-minute character capacity. It does not know true frequency of bit-stuffing events of the HDLC framing, nor each transmitter pre- and port frame PTT times. The transmitters need to stabilize their transmit oscillators in many cases, which may take up to around 500 ms! The counters are not aware of this preamble-, nor postamble-times.</p>
<p>The HDLC bit stuffing ratio is guessed to be 8.2 bits for each 8 bits of payload.</p>

 <h2>NOTES: SUID ROOT</h2>
<p>This program needs probably to be run as <i>suid-root</i> ! It is considered safe to do so, as this checks that the <b>-f</b> parameter file is of correct &quot;magic value&quot;, and will not try to create it if it does not exist, nor modify that file under any circumstances, nor reveal content of &quot;wrong magic kind&quot; of file.</p>
 <h2>AUTHOR</h2>
<p>This little piece was written by <i>Matti Aarnio, OH2MQK</i> during a dark and rainy fall and winter of 2007-2008 after a number of discussions grumbling about current breed of available software for APRS iGate use in Linux (or of any UNIX) platforms. Fall and winter 2009-2010 saw appearance of digipeater functionality.</p>
<p>Principal contributors and test users include: <i>Pentti Gronlund, OH3BK</i>, <i>Reijo Hakala, OH1GWK</i>. Debian packaging by <i>Kimmo Jukarinen, OH3GNU</i>.</p>
