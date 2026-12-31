---

title: "snmptranslate(1)"
name: "snmptranslate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-snmptranslate/"
description: "snmptranslate – translate MIB OID names between numeric and textual forms"
---

<p>snmptranslate – translate MIB OID names between numeric and textual forms</p> <h2>SYNOPSIS</h2>
<pre><code>snmptranslate [OPTIONS] OID [OID]...
snmptranslate [OPTIONS] -</code></pre><h2>DESCRIPTION</h2>
<p><b>snmptranslate</b> is an application that translates one or more SNMP object identifier values from their symbolic (textual) forms into their numerical forms (or vice versa).</p>
<p>OID is either a numeric or textual object identifier.</p>
<p>The special <b>-</b> argument is used to translate multiple object IDs in one run. Input is taken from stdin, and output is written to stdout. The input format can be a single object ID per line, or can be the output of <b>snmpwalk</b> or <b>snmpget .</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D<i>[TOKEN[,...]]</i></b></dt> 
<dd>Turn on debugging output for the given <i>TOKEN</i>(s). Try <i>ALL</i> for extremely verbose output.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a brief usage message and then exit.</dd> 
<dt><b>-m</b><i> MIBLIST</i></dt> 
<dd>Specifies a colon separated list of MIB modules to load for this application. This overrides the environment variable MIBS.</dd>
<dd>The special keyword <i>ALL</i> is used to specify all modules in all directories when searching for MIB files. Every file whose name does not begin with &quot;.&quot; will be parsed as if it were a MIB file.</dd></dl>
<dl> 
<dt><b>-M</b><i> DIRLIST</i></dt> 
<dd>Specifies a colon separated list of directories to search for MIBs. This overrides the environment variable MIBDIRS.</dd> 
<dt><b>-T</b><i> TRANSOPTS</i></dt> 
<dd>Provides control over the translation of the OID values. The following <i>TRANSOPTS</i> are available:</dd>
</dl> <dl> 
<dt><b>-TB</b></dt> 
<dd>Print all matching objects for a regex search.</dd> 
<dt><b>-Td</b></dt> 
<dd>Print full details of the specified OID.</dd> 
<dt><b>-Tp</b></dt> 
<dd>Print a graphical tree, rooted at the specified OID.</dd> 
<dt><b>-Ta</b></dt> 
<dd>Dump the loaded MIB in a trivial form.</dd> 
<dt><b>-Tl</b></dt> 
<dd>Dump a labeled form of all objects.</dd> 
<dt><b>-To</b></dt> 
<dd>Dump a numeric form of all objects.</dd> 
<dt><b>-Ts</b></dt> 
<dd>Dump a symbolic form of all objects.</dd> 
<dt><b>-Tt</b></dt> 
<dd>Dump a tree form of the loaded MIBs (mostly useful for debugging).</dd> 
<dt><b>-Tz</b></dt> 
<dd>Dump a numeric and labeled form of all objects (compatible with MIB2SCHEMA format).</dd>
</dl> <dl> 
<dt><b>-V</b></dt> 
<dd>Display version information for the application and then exit.</dd> 
<dt><b>-w</b><i> WIDTH</i></dt> 
<dd>Specifies the width of <b>-Tp</b> and <b>-Td</b> output. The default is very large.</dd>
</dl>
<p>In addition to the above options, <b>snmptranslate</b> takes the OID input (<b>-I</b>), MIB parsing (<b>-M</b>) and OID output (<b>-O</b>) options described in the <b>INPUT OPTIONS</b>, <b>MIB PARSING OPTIONS</b> and <b>OUTPUT OPTIONS</b> sections of the <i><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1)</i> manual page.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -On -IR sysDescr <br/> will translate &quot;sysDescr&quot; to a more qualified form:</dd>
<dd>system.sysDescr</dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Onf -IR sysDescr <br/> will translate &quot;sysDecr&quot; to:</dd>
<dd>.iso.org.dod.internet.mgmt.mib-2.system.sysDescr</dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Td -OS system.sysDescr <br/> will translate &quot;sysDecr&quot; into:</dd>
<dd> <pre>SNMPv2-MIB::sysDescr
sysDescr OBJECT-TYPE
  -- FROM SNMPv2-MIB
  -- TEXTUAL CONVENTION DisplayString
  SYNTAX OCTET STRING (0..255)
  DISPLAY-HINT &quot;255a&quot;
  MAX-ACCESS read-only
  STATUS current
  DESCRIPTION &quot;A textual description of the entity. This
               value should include the full name and
               version identification of the system's
               hardware type, software operating-system,
               and networking software.&quot;
::= { iso(1) org(3) dod(6) internet(1) mgmt(2) mib-2(1) system(1) 1 }</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Tp -OS system <br/> will print the following tree:</dd>
<dd> <pre>+--system(1)
   |
   +-- -R-- String    sysDescr(1)
   |        Textual Convention: DisplayString
   |        Size: 0..255
   +-- -R-- ObjID     sysObjectID(2)
   +-- -R-- TimeTicks sysUpTime(3)
   +-- -RW- String    sysContact(4)
   |        Textual Convention: DisplayString
   |        Size: 0..255
   +-- -RW- String    sysName(5)
   |        Textual Convention: DisplayString
   |        Size: 0..255
   +-- -RW- String    sysLocation(6)
   |        Textual Convention: DisplayString
   |        Size: 0..255
   +-- -R-- Integer   sysServices(7)
   +-- -R-- TimeTicks sysORLastChange(8)
   |        Textual Convention: TimeStamp
   |
   +--sysORTable(9)
      |
      +--sysOREntry(1)
         |
         +-- ---- Integer   sysORIndex(1)
         +-- -R-- ObjID     sysORID(2)
         +-- -R-- String    sysORDescr(3)
         |        Textual Convention: DisplayString
         |        Size: 0..255
         +-- -R-- TimeTicks sysORUpTime(4)
                  Textual Convention: TimeStamp
    </pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Ta | head <br/> will produce the following dump:</dd>
<dd> <pre>dump DEFINITIONS ::= BEGIN
org ::= { iso 3 }
dod ::= { org 6 }
internet ::= { dod 1 }
directory ::= { internet 1 }
mgmt ::= { internet 2 }
experimental ::= { internet 3 }
private ::= { internet 4 }
security ::= { internet 5 }
snmpV2 ::= { internet 6 }</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Tl | head <br/> will produce the following dump:</dd>
<dd> <pre>.iso(1).org(3)
.iso(1).org(3).dod(6)
.iso(1).org(3).dod(6).internet(1)
.iso(1).org(3).dod(6).internet(1).directory(1)
.iso(1).org(3).dod(6).internet(1).mgmt(2)
.iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1)
.iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1).system(1)
.iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1).system(1).sysDescr(1)
.iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1).system(1).sysObjectID(2)
.iso(1).org(3).dod(6).internet(1).mgmt(2).mib-2(1).system(1).sysUpTime(3)</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -To | head <br/> will produce the following dump</dd>
<dd> <pre>.1.3
.1.3.6
.1.3.6.1
.1.3.6.1.1
.1.3.6.1.2
.1.3.6.1.2.1
.1.3.6.1.2.1.1
.1.3.6.1.2.1.1.1
.1.3.6.1.2.1.1.2
.1.3.6.1.2.1.1.3</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Ts | head <br/> will produce the following dump</dd>
<dd> <pre>.iso.org
.iso.org.dod
.iso.org.dod.internet
.iso.org.dod.internet.directory
.iso.org.dod.internet.mgmt
.iso.org.dod.internet.mgmt.mib-2
.iso.org.dod.internet.mgmt.mib-2.system
.iso.org.dod.internet.mgmt.mib-2.system.sysDescr
.iso.org.dod.internet.mgmt.mib-2.system.sysObjectID
.iso.org.dod.internet.mgmt.mib-2.system.sysUpTime</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -Tt | head <br/> will produce the following dump</dd>
<dd> <pre>  org(3) type=0
    dod(6) type=0
      internet(1) type=0
        directory(1) type=0
        mgmt(2) type=0
          mib-2(1) type=0
            system(1) type=0
              sysDescr(1) type=2 tc=4 hint=255a
              sysObjectID(2) type=1
              sysUpTime(3) type=8</pre> </dd></dl>
<dl> 
<dt>•</dt> 
<dd>snmptranslate -OX - <br/> with the following input:</dd>
<dd> <pre>SNMPv2-SMI::mib-2.14.1.1.0 = IpAddress: 192.0.2.1
SNMPv2-SMI::mib-2.14.1.2.0 = INTEGER: 1
SNMPv2-SMI::mib-2.14.1.3.0 = INTEGER: 2</pre> </dd> 
 
<dd>will produce the following output:</dd> 
 
<dd> <pre>OSPF-MIB::ospfRouterId.0 = IpAddress: 192.0.2.1
OSPF-MIB::ospfAdminStat.0 = INTEGER: 1
OSPF-MIB::ospfVersionNumber.0 = INTEGER: 2</pre>  </dd></dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a>(1), <a href="/docs/linux/man/5-variables/">variables</a>(5), RFC 2578-2580.</p>
