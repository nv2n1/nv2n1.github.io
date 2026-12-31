---

title: "snmpinform(1)"
name: "snmpinform"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpinform/"
description: "snmptrap, snmpinform – sends an SNMP notification to a manager"
---

<p>snmptrap, snmpinform – sends an SNMP notification to a manager</p> <h2>SYNOPSIS</h2>
<p>snmptrap -v 1 [COMMON OPTIONS] AGENT enterprise-oid agent generic-trap specific-trap uptime [OID TYPE VALUE]...</p><p>snmptrap -v [2c|3] [COMMON OPTIONS] [-Ci] AGENT uptime trap-oid [OID TYPE VALUE]...</p><p>snmpinform -v [2c|3] [COMMON OPTIONS] AGENT uptime trap-oid [OID TYPE VALUE]...</p><h2>DESCRIPTION</h2>
<p><b>snmptrap</b> is an SNMP application that uses the SNMP TRAP operation to send information to a network manager. One or more object identifiers (OIDs) can be given as arguments on the command line. A type and a value must accompany each object identifier. Each variable name is given in the format specified in <i><a href="/docs/linux/man/5-variables/">variables</a>(5)</i>.</p>
<p>When invoked as <b>snmpinform,</b> or when <b>-Ci</b> is added to the command line flags of snmptrap, it sends an INFORM-PDU, expecting a response from the trap receiver, retransmitting if required. Otherwise it sends an TRAP-PDU or TRAP2-PDU.</p>
<p>If any of the required version 1 parameters, <i>enterprise-oid</i>, <i>agent</i>, and <i>uptime</i> are specified as empty, it defaults to <i>1.3.6.1.4.1.3.1.1 (enterprises.cmu.1.1)</i>, <i>hostname</i>, and <i>host-uptime</i> respectively.</p>
<p>The <i>TYPE</i> is a single character, one of:</p> <dl> 
<dt><b>i</b></dt> 
<dd>INTEGER</dd> 
<dt><b>u</b></dt> 
<dd>UNSIGNED</dd> 
<dt><b>c</b></dt> 
<dd>COUNTER32</dd> 
<dt><b>s</b></dt> 
<dd>STRING</dd> 
<dt><b>x</b></dt> 
<dd>HEX STRING</dd> 
<dt><b>d</b></dt> 
<dd>DECIMAL STRING</dd> 
<dt><b>n</b></dt> 
<dd>NULLOBJ</dd> 
<dt><b>o</b></dt> 
<dd>OBJID</dd> 
<dt><b>t</b></dt> 
<dd>TIMETICKS</dd> 
<dt><b>a</b></dt> 
<dd>IPADDRESS</dd> 
<dt><b>b</b></dt> 
<dd>BITS</dd>
</dl><p>which are handled in the same way as the <b>snmpset</b> command.</p><p>The <i>AGENT</i> argument is only embedded in SNMP TRAP PDUs but not in SNMP INFORM PDUs. If <i>AGENT</i> is not an empty string, it must be an IPv4 address. This limitation comes from RFC 1157, in which the agent address field is defined as follows:</p>
<dl> 
 
<dd>agent-addr NetworkAddress, -- address of object generating trap</dd>
</dl>
<p>From RFC 1155:</p>
<dl> 
 
<dd>NetworkAddress ::= <br/> CHOICE { <br/> internet IpAddress <br/> } <br/> [ ... ] <br/> IpAddress ::= <br/> [APPLICATION 0] -- in network-byte order <br/> IMPLICIT OCTET STRING (SIZE (4))</dd>
</dl>
<p>An example of how to use <b>snmptrap:</b></p>
<p>snmptrap -v 1 -c public manager enterprises.spider test-hub 3 0 '' interfaces.iftable.ifentry.ifindex.1 i 1</p>
<p>will send a generic linkUp trap to manager, for interface 1.</p> <h2>OPTIONS</h2>
<p><b>snmptrap</b> takes the common options described in the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page in addition to the <b>-Ci</b> option described above. Note that <b>snmptrap</b> REQUIRES an argument specifying the agent to query as described there.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/1-snmpset/">snmpset</a>(1), <a href="/docs/linux/man/5-variables/">variables</a>(5).</p>
