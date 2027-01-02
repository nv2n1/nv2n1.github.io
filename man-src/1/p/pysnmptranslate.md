---
title: "pysnmptranslate(1)"
name: "pysnmptranslate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pysnmptranslate/"
description: "pysnmpcmd – options and behaviour common to most of the PySNMP command-line tools"
---

<p>pysnmpcmd – options and behaviour common to most of the PySNMP command-line tools</p> <h2>SYNOPSIS</h2>
<pre><code>pysnmpcmd [OPTIONS] AGENT [PARAMETERS]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the common options for the PySNMP commands: <b>pysnmpbulkwalk</b>, <b>pysnmpget</b>, <b>pysnmpset</b>, <b>pysnmptranslate</b>, <b>pysnmpwalk</b>. The command line applications use the SNMP protocol to communicate with an SNMP capable network entity, an agent. Individual applications typically (but not necessarily) take additional parameters that are given after the agent specification. These parameters are documented in the manual pages for each application.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b><i> authProtocol</i></dt> 
<dd>Set the authentication protocol (MD5 or SHA) used for authenticated SNMPv3 messages.</dd> 
<dt><b>-A</b><i> authPassword</i></dt> 
<dd>Set the authentication pass phrase used for authenticated SNMPv3 messages.</dd> 
<dt><b>-c</b><i> community</i></dt> 
<dd>Set the community string for SNMPv1/v2c transactions.</dd> 
<dt><b>-d</b></dt> 
<dd>Dump (in hexadecimal) the raw SNMP packets sent and received.</dd> 
<dt><b>-D <i>TOKEN[,...]</i></b></dt> 
<dd>Turn on debugging output for the given <i>TOKEN</i>(s). Try <i>all</i> for extremely verbose output.</dd> 
<dt><b>-e</b><i> engineID</i></dt> 
<dd>Set the authoritative (security) engineID used for SNMPv3 REQUEST messages. It is typically not necessary to specify this, as it will usually be discovered automatically.</dd> 
<dt><b>-E</b><i> engineID</i></dt> 
<dd>Set the context engineID used for SNMPv3 REQUEST messages scopedPdu. If not specified, this will default to the authoritative engineID.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display a brief usage message and then exit.</dd> 
<dt><b>-H</b></dt> 
<dd>Display a list of configuration file directives understood by the command and then exit.</dd> 
<dt><b>-I</b><i> [hu]</i></dt> 
<dd>Specifies input parsing options. See <b>INPUT OPTIONS</b> below.</dd> 
<dt><b>-l</b><i> secLevel</i></dt> 
<dd>Set the securityLevel used for SNMPv3 messages (noAuthNoPriv|authNoPriv|authPriv). Appropriate pass phrase(s) must provided when using any level higher than noAuthNoPriv.</dd> 
<dt><b>-m</b><i> MIBLIST</i></dt> 
<dd>Specifies a colon separated list of MIB modules (not files) to load for this application.</dd>
<dd>The special keyword <i>ALL</i> is used to load all MIB modules in the MIB directory search list. Every file whose name does not begin with &quot;.&quot; will be parsed as if it were a MIB file.</dd></dl>
<dl> 
<dt><b>-M</b><i> DIRLIST</i></dt> 
<dd>Specifies a colon separated list of directories to search for MIBs. Note that MIBs specified using the -m option will be loaded from one of the directories listed by the -M option (or equivalents).</dd> 
<dt><b>-n</b><i> contextName</i></dt> 
<dd>Set the contextName used for SNMPv3 messages. The default contextName is the empty string &quot;&quot;.</dd> 
<dt><b>-O</b><i> [abeEfnqQsStTuUvxX]</i></dt> 
<dd>Specifies output printing options. See <b>OUTPUT OPTIONS</b> below.</dd> 
<dt><b>-r</b><i> retries</i></dt> 
<dd>Specifies the number of retries to be used in the requests. The default is 5.</dd> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Specifies the timeout in seconds between retries. The default is 1.</dd> 
<dt><b>-u</b><i> secName</i></dt> 
<dd>Set the securityName used for authenticated SNMPv3 messages.</dd> 
<dt><b>-v <i>1</i> | <i>2c</i> | <i>3</i></b></dt> 
<dd>Specifies the protocol version to use: 1 (RFCs 1155-1157), 2c (RFCs 1901-1908), or 3 (RFCs 2571-2574). The default is typically version 3.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information for the application and then exit.</dd> 
<dt><b>-x</b><i> privProtocol</i></dt> 
<dd>Set the privacy protocol (DES or AES) used for encrypted SNMPv3 messages.</dd> 
<dt><b>-X</b><i> privPassword</i></dt> 
<dd>Set the privacy pass phrase used for encrypted SNMPv3 messages.</dd> 
<dt><b>-Z</b><i> boots,time</i></dt> 
<dd>Set the engineBoots and engineTime used for authenticated SNMPv3 messages. This will initialize the local notion of the agents boots/time with an authenticated value stored in the LCD. It is typically not necessary to specify this option, as these values will usually be discovered automatically.  </dd>
</dl> <h2>AGENT SPECIFICATION</h2>
<p>The string <i>AGENT</i> in the <b>SYNOPSIS</b> above specifies the remote SNMP entity with which to communicate. This specification takes the form:</p>
<dl> 
 
<dd>[&lt;transport-specifier&gt;:]&lt;transport-address&gt;</dd>
</dl>
<p>At its simplest, the <i>AGENT</i> specification may consist of a hostname, or an IPv4 address in the standard &quot;dotted quad&quot; notation. In this case, communication will be attempted using UDP/IPv4 to port 161 of the given host. Otherwise, the &lt;transport-address&gt; part of the specification is parsed according to the following table:</p> <dl> 
<dt><b>&lt;transport-specifier&gt;</b></dt> 
<dd><b>&lt;transport-address&gt; format</b></dd>
</dl>
<dl> 
<dt>udp</dt> 
<dd>hostname[:port] <i>or</i> IPv4-address[:port]</dd>
</dl> <p>Note that &lt;transport-specifier&gt; strings are case-insensitive so that, for example, &quot;tcp&quot; and &quot;TCP&quot; are equivalent. Here are some examples, along with their interpretation:</p>
<dl> 
<dt><i>hostname:161</i></dt> 
<dd>perform query using UDP/IPv4 datagrams to <i>hostname</i> on port <i>161</i>. The &quot;:161&quot; is redundant here since that is the default SNMP port in any case.</dd> 
<dt><i>udp:hostname</i></dt> 
<dd>identical to the previous specification. The &quot;udp:&quot; is redundant here since UDP/IPv4 is the default transport.</dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<p>The format of the output from SNMP commands can be controlled using various parameters of the <b>-O</b> flag. The effects of these sub-options can be seen by comparison with the following default output (unless otherwise specified):</p> <pre>$ snmpget -c public -v 1 localhost sysUpTime.0
SNMPv2-MIB::sysUpTime.0 = Timeticks: (14096763) 1 day, 15:09:27.63</pre> 
<dl> 
<dt><b>-Oa</b></dt> 
<dd>Display string values as ASCII strings (unless there is a DISPLAY-HINT defined for the corresponding MIB object). By default, the library attempts to determine whether the value is a printable or binary string, and displays it accordingly. <p>This option does not affect objects that <i>do</i> have a Display Hint.</p> </dd> 
<dt><b>-Ob</b></dt> 
<dd>Display table indexes numerically, rather than trying to interpret the instance subidentifiers as string or OID values:</dd>
</dl> <pre>    $ snmpgetnext -c public -v 1 localhost vacmSecurityModel
    SNMP-VIEW-BASED-ACM-MIB::vacmSecurityModel.0.&quot;wes&quot; = xxx
    $ snmpgetnext -c public -v 1 <b>-Ob</b> localhost vacmSecurityModel
    SNMP-VIEW-BASED-ACM-MIB::vacmSecurityModel.0.3.119.101.115 = xxx</pre> <dl> 
<dt><b>-Oe</b></dt> 
<dd>Removes the symbolic labels from enumeration values:</dd>
</dl> <pre>    $ snmpget -c public -v 1 localhost ipForwarding.0
    IP-MIB::ipForwarding.0 = INTEGER: forwarding(1)
    $ snmpget -c public -v 1 <b>-Oe</b> localhost ipForwarding.0
    IP-MIB::ipForwarding.0 = INTEGER: 1</pre> <dl> 
<dt><b>-OE</b></dt> 
<dd>Modifies index strings to escape the quote characters:</dd>
</dl> <pre>    $ snmpgetnext -c public -v 1 localhost vacmSecurityModel
    SNMP-VIEW-BASED-ACM-MIB::vacmSecurityModel.0.&quot;wes&quot; = xxx
    $ snmpgetnext -c public -v 1 <b>-OE</b> localhost vacmSecurityModel
    SNMP-VIEW-BASED-ACM-MIB::vacmSecurityModel.0.\&quot;wes\&quot; = xxx</pre> <dl> 
 
<dd>This allows the output to be reused in shell commands.</dd>
</dl>
<dl> 
<dt><b>-Of</b></dt> 
<dd>Include the full list of MIB objects when displaying an OID:</dd>
</dl>
<p>.iso.org.dod.internet.mgmt.mib-2.system.sysUpTime.0 =</p><p>Timeticks: (14096763) 1 day, 15:09:27.63</p> <dl> 
<dt><b>-On</b></dt> 
<dd>Displays the OID numerically: <br/> .1.3.6.1.2.1.1.3.0 = Timeticks: (14096763) 1 day, 15:09:27.63</dd> 
<dt><b>-Oq</b></dt> 
<dd>Removes the equal sign and type information when displaying varbind values: <br/> SNMPv2-MIB::sysUpTime.0 1:15:09:27.63</dd> 
<dt><b>-OQ</b></dt> 
<dd>Removes the type information when displaying varbind values: <br/> SNMPv2-MIB::sysUpTime.0 = 1:15:09:27.63</dd> 
<dt><b>-Os</b></dt> 
<dd>Display the MIB object name (plus any instance or other subidentifiers): <br/> sysUpTime.0 = Timeticks: (14096763) 1 day, 15:09:27.63</dd> 
<dt><b>-OS</b></dt> 
<dd>Display the name of the MIB, as well as the object name: <br/> SNMPv2-MIB::sysUpTime.0 = Timeticks: (14096763) 1 day, 15:09:27.63</dd>
<dd>This is the default OID output format.</dd></dl>
<dl> 
<dt><b>-Ot</b></dt> 
<dd>Display TimeTicks values as raw numbers: <br/> SNMPv2-MIB::sysUpTime.0 = 14096763</dd> 
<dt><b>-OT</b></dt> 
<dd>If values are printed as Hex strings, display a printable version as well.</dd> 
<dt><b>-Ou</b></dt> 
<dd>Display the OID in the traditional UCD-style (inherited from the original CMU code). That means removing a series of &quot;standard&quot; prefixes from the OID, and displaying the remaining list of MIB object names (plus any other subidentifiers): <br/> system.sysUpTime.0 = Timeticks: (14096763) 1 day, 15:09:27.63</dd> 
<dt><b>-OU</b></dt> 
<dd>Do not print the UNITS suffix at the end of the value.</dd> 
<dt><b>-Ov</b></dt> 
<dd>Display the varbind value only, not the OID:</dd>
</dl> <pre>    $ snmpget -c public -v 1 <b>-Oe</b> localhost ipForwarding.0
    INTEGER: forwarding(1)</pre> <dl> 
<dt><b>-Ox</b></dt> 
<dd>Display string values as Hex strings (unless there is a DISPLAY-HINT defined for the corresponding MIB object). By default, the library attempts to determine whether the value is a printable or binary string, and displays it accordingly. <p>This option does not affect objects that <i>do</i> have a Display Hint.</p> </dd> 
<dt><b>-OX</b></dt> 
<dd>Display table indexes in a more &quot;program like&quot; output, imitating a traditional array-style index format:</dd>
</dl> <pre>    $ snmpgetnext -c public -v 1 localhost ipv6RouteTable
    IPv6-MIB::ipv6RouteIfIndex.63.254.1.0.255.0.0.0.0.0.0.0.0.0.0.0.64.1 = INTEGER: 2
    $ snmpgetnext -c public -v 1 <b>-OE</b> localhost ipv6RouteTable
    IPv6-MIB::ipv6RouteIfIndex[3ffe:100:ff00:0:0:0:0:0][64][1] = INTEGER: 2</pre> <p>Most of these options can also be configured via configuration tokens. See the <i><a href="/docs/linux/man/5-snmp-conf/">snmp.conf</a>(5)</i> manual page for details.</p>
 <h2>INPUT OPTIONS</h2>
<p>The interpretation of input object names and the values to be assigned can be controlled using various parameters of the <b>-I</b> flag. The default behaviour will be described at the end of this section.</p>
<dl> 
<dt><b>-Ib</b></dt> 
<dd>specifies that the given name should be regarded as a regular expression, to match (case-insensitively) against object names in the MIB tree. The &quot;best&quot; match will be used - calculated as the one that matches the closest to the beginning of the node name and the highest in the tree. For example, the MIB object vacmSecurityModel could be matched by the expression vacmsecuritymodel (full name, but different case), or vacm.*model (regexp pattern). <p>Note that '.' is a special character in regular expression patterns, so the expression cannot specify instance subidentifiers or more than one object name. A &quot;best match&quot; expression will only be applied against single MIB object names. For example, the expression <i>sys*ontact.0</i> would not match the instance sysContact.0 (although <i>sys*ontact</i> would match sysContact). Similarly, specifying a MIB module name will not succeed (so <i>SNMPv2-MIB::sys.*ontact</i> would not match either).</p> </dd> 
<dt><b>-Ih</b></dt> 
<dd>disables the use of DISPLAY-HINT information when assigning values. This would then require providing the raw value: <br/> snmpset ... HOST-RESOURCES-MIB::hrSystemData.0 <br/> x &quot;07 D2 0C 0A 02 04 06 08&quot; <br/> instead of a formatted version: <br/> snmpset ... HOST-RESOURCES-MIB::hrSystemDate.0 <br/> = 2002-12-10,2:4:6.8</dd> 
<dt><b>-Ir</b></dt> 
<dd>disables checking table indexes and the value to be assigned against the relevant MIB definitions. This will (hopefully) result in the remote agent reporting an invalid request, rather than checking (and rejecting) this before it is sent to the remote agent. <p>Local checks are more efficient (and the diagnostics provided also tend to be more precise), but disabling this behaviour is particularly useful when testing the remote agent.</p> </dd> 
<dt><b>-IR</b></dt> 
<dd>enables &quot;random access&quot; lookup of MIB names. Rather than providing a full OID path to the desired MIB object (or qualifying this object with an explicit MIB module name), the MIB tree will be searched for the matching object name. Thus .iso.org.dod.internet.mib-2.system.sysDescr.0 (or SNMPv2-MIB::sysDescr.0) can be specified simply as sysDescr.0.</dd>
</dl> <dl> 
<dt>Warning:</dt> 
<dd>Since MIB object names are not globally unique, this approach may return a different MIB object depending on which MIB files have been loaded.</dd>
<dd>The <i>MIB-MODULE::objectName</i> syntax has the advantage of uniquely identifying a particular MIB object, as well as being slightly more efficient (and automatically loading the necessary MIB file if necessary).</dd></dl>
<dl> 
<dt><b>-Is SUFFIX</b></dt> 
<dd>adds the specified suffix to each textual OID given on the command line. This can be used to retrieve multiple objects from the same row of a table, by specifying a common index value.</dd> 
<dt><b>-IS PREFIX</b></dt> 
<dd>adds the specified prefix to each textual OID given on the command line. This can be used to specify an explicit MIB module name for all objects being retrieved (or for incurably lazy typists).</dd> 
<dt><b>-Iu</b></dt> 
<dd>enables the traditional UCD-style approach to interpreting input OIDs. This assumes that OIDs are rooted at the 'mib-2' point in the tree (unless they start with an explicit '.' or include a MIB module name). So the sysDescr instance above would be referenced as system.sysDescr.0.  </dd>
</dl>
<p>Object names specified with a leading '.' are always interpreted as &quot;fully qualified&quot; OIDs, listing the sequence of MIB objects from the root of the MIB tree. Such objects and those qualified by an explicit MIB module name are unaffected by the <b>-Ib</b>, <b>-IR</b> and <b>-Iu</b> flags.</p>
<p>Otherwise, if none of the above input options are specified, the default behaviour for a &quot;relative&quot; OID is to try and interpret it as an (implicitly) fully qualified OID, then apply &quot;random access&quot; lookup (<b>-IR</b>), followed by &quot;best match&quot; pattern matching (<b>-Ib</b>).</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>PREFIX</dt> 
<dd>The standard prefix for object identifiers (when using UCD-style output). Defaults to .iso.org.dod.internet.mgmt.mib-2</dd> 
<dt>MIBS</dt> 
<dd>The list of MIBs to load. Defaults to SNMPv2-TC:SNMPv2-MIB:IF-MIB:IP-MIB:TCP-MIB:UDP-MIB:SNMP-VACM-MIB. Overridden by the <b>-m</b> option.</dd> 
<dt>MIBDIRS</dt> 
<dd>The list of directories to search for MIBs. Defaults to DATADIR/snmp/mibs. Overridden by the <b>-M</b> option.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>SYSCONFDIR/snmp/snmpd.conf</dt> 
<dd>Agent configuration file. See <i><a href="/docs/linux/man/5-snmpd-conf/">snmpd.conf</a>(5)</i>.</dd> 
<dt>SYSCONFDIR/snmp/snmp.conf</dt> 
 
<dt>~/.snmp/snmp.conf</dt> 
<dd>Application configuration files. See <i><a href="/docs/linux/man/5-snmp-conf/">snmp.conf</a>(5)</i>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>pysnmpbulkwalk(1), pysnmpget(1), pysnmpset(1), pysnmpbulktranslate(1), pysnmpwalk(1).</p>
