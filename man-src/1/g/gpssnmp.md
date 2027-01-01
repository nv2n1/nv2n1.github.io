---
title: "gpssnmp(1)"
name: "gpssnmp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpssnmp/"
description: "gpssnmp – SNMP helper client for gpsd"
---

<p>gpssnmp – SNMP helper client for gpsd</p> <h2>SYNOPSIS</h2>
<p>gpssnmp [OPTIONS] [server[:port[:device]]]</p><p>gpssnmp -h</p><p>gpssnmp -g OID</p><p>gpssnmp -n OID</p><p>gpssnmp -p</p><p>gpssnmp -V</p><h2>DESCRIPTION</h2>
<p><b>gpssnmp</b> is a <b>gpsd</b> client that works as an SNMP helper for <b>MRTG</b>.</p>
<p><b>gpssnmp</b> does not require root privileges. It will also run fine as root.</p>
<p><b>gpssnmp</b> can act as an agent to <b>snmpd</b> in <i>pass</i> mode or in <i>pass_persist</i> mode. So it can be used to extend <b>snmpd</b> with the <b>GPSD-MIB</b>. Given the nature of the <b>SNMP</b> protocol, do not expect good latency. Data from different epochs may be mixed up together.</p>

<p><br/>
<b>Note</b></p><p>this program is new in version 3.24.1 and will be subject to <br/> change for a few revisions. Consider it a Work In Progress (WIP).</p>
 <h2>OPTIONS</h2>
<p><b>-?</b>, <b>-h</b>, <b>--help</b></p>
<p>Print a summary of options and then exit. Use with &quot;-D 1&quot; to see valid OID values. Use with &quot;-D 2&quot; to see valid OID values with scale values and descriptions.</p>
<p><b>-g OID</b></p>
<p>Get the specified OID.</p>
<p><b>-n OID</b></p>
<p>Get the next OID starting at OID.</p>
<p><b>-p</b>, <b>--persist</b></p>
<p>Enter <i>pass_persist</i> mode. This allows better performance when used as an agent for the <b>snmpd</b> daemon. See the snmpd.conf man page for details.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print the package version and exit.</p> <h2>EXAMPLES:</h2>
<p>To get the number of saltellits seen with the OID</p>
 <pre>   $ gpssnmp -g .1.3.6.1.4.1.59054.11.2.1.3.1
   .1.3.6.1.4.1.59054.11.2.1.3.1
   INTEGER
   15</pre> <p>To get the number of saltellits seen with the MIB name</p>
 <pre>   $ gpssnmp -g skynSat.1
   .1.3.6.1.4.1.59054.11.2.1.3.1
   INTEGER
   15</pre> <h3>Connecting to snmpd</h3>
<p><b>gpssnmp</b> can work as a &quot;pass-through script&quot; with <b>snmpd</b>. To enable this functionality on an already working snmpd installation, add this to your <b>snmpd.conf</b> file, and then restart <b>snmpd</b>:</p>
 <pre># be sure SNMPv2 community &quot;public&quot; can access all MIBs:
rocommunity public  localhost
# configure pass-through of GPSD-MIB to gpssnmp
pass .1.3.6.1.4.1.59054  /usr/local/bin/gpssnmp</pre> <p>You can then query the number of satlettites in use this way:</p>
 <pre>$ snmpget -c public -v 2c localhost skynSat.1
GPSD-MIB::skynSat.1 = INTEGER: 16</pre> <p>Dump the entire &quot;sky&quot; OID this way:</p>
 <pre>$ snmpwalk -c public -v 2c localhost GPSD-MIB::sky
GPSD-MIB::skynSat.1 = INTEGER: 17
GPSD-MIB::skyuSat.1 = INTEGER: 8
GPSD-MIB::skySNRavg.1 = INTEGER: 2000</pre> <p>Dump the entire GPSD-MIB this way:</p>
 <pre>$ snmpwalk -c public -v 2c localhost gpsd
GPSD-MIB::tpvLeapSeconds = INTEGER: 18
GPSD-MIB::tpvNumber = INTEGER: 1
GPSD-MIB::tpvIndex.1 = INTEGER: 1
[...]</pre> <p><b>gpssnmp</b> supports the <i>pass_persist</i> mode of snmpd. To have <b>snmpd</b> use <b>gpssnmp</b> in this mode put this in your <i>snmpd.conf</i> file:</p>
 <pre>pass_persist .1.3.6.1.4.1.59054  /usr/local/bin/gpssnmp --persist</pre> <h2>RETURN VALUES</h2>
<p><b>0</b></p>
<p>on success.</p>
<p><b>1</b></p>
<p>on failure</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cgps/">cgps</a></b>(1), <b><a href="/docs/linux/man/1-gps/">gps</a></b>(1), <b><a href="/docs/linux/man/1-gpspipe/">gpspipe</a></b>(1), <b><a href="/docs/linux/man/1-snmpget/">snmpget</a></b>(1), <b><a href="/docs/linux/man/1-snmpwalk/">snmpwalk</a></b>(1), <b><a href="/docs/linux/man/1-xgps/">xgps</a></b>(1)</p>
<p><b><a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a></b>(5)</p>
<p><b><a href="/docs/linux/man/8-gpsd/">gpsd</a></b>(8), <b><a href="/docs/linux/man/8-snmpd/">snmpd</a></b>(8)</p> <h2>RESOURCES</h2>
<p><b>Project web site:</b> <i></i> &lt;https://gpsd.io/&gt;</p> <h2>COPYING</h2>
<p>SPDX-FileCopyrightText: The GPSD project <br/> SPDX-FileType: DOCUMENTATION <br/> SPDX-License-Identifier: BSD-2-clause</p>
