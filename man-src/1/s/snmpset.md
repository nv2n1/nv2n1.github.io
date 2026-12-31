---

title: "snmpset(1)"
name: "snmpset"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmpset/"
description: "snmpset – communicates with a network entity using SNMP SET requests"
---

<p>snmpset – communicates with a network entity using SNMP SET requests</p> <h2>SYNOPSIS</h2>
<pre><code>snmpset [COMMON OPTIONS] AGENT OID TYPE VALUE [OID TYPE VALUE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>snmpset</b> is an SNMP application that uses the SNMP SET request to set information on a network entity. One or more object identifiers (OIDs) must be given as arguments on the command line. A type and a value to be set must accompany each object identifier. Each variable name is given in the format specified in <i><a href="/docs/linux/man/5-variables/">variables</a>(5)</i>.</p>
<p>The <i>TYPE</i> is a single character, one of:</p> <dl> 
<dt><b>i</b></dt> 
<dd>INTEGER</dd> 
<dt><b>u</b></dt> 
<dd>UNSIGNED</dd> 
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
</dl><p>Most of these will use the obvious corresponding ASN.1 type. 's', 'x', 'd' and 'b' are all different ways of specifying an OCTET STRING value, and the 'u' unsigned type is also used for handling Gauge32 values.</p><p>If you have the proper MIB file loaded, you can, in most cases, replace the type with an '=' sign. For an object of type OCTET STRING this will assume a string like the 's' type notation. For other types it will do &quot;The Right Thing&quot;.</p>
<p>For example:</p>
<p>snmpset -c private -v 1 test-hub system.sysContact.0 s dpz@noc.rutgers.edu ip.ipforwarding.0 = 2</p>
<p>will set the variables sysContact.0 and ipForwarding.0:</p>
<p>system.sysContact.0 = STRING: &quot;dpz@noc.rutgers.edu&quot; <br/> ip.ipForwarding.0 = INTEGER: not-forwarding(2)</p>
<p>If the network entity has an error processing the request packet, an error packet will be returned and a message will be shown, helping to pinpoint in what way the request was malformed.</p> <h2>OPTIONS</h2>
<p><b>snmpset</b> takes the common options described in the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page. Note that <b>snmpset</b> REQUIRES an argument specifying the agent to query and at least one set of OID/type/value arguments, as described in there.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/5-variables/">variables</a>(5).</p>
