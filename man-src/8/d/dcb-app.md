---
title: "dcb-app(8)"
name: "dcb-app"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-app/"
description: "dcb-app – show / manipulate application priority table of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-app – show / manipulate application priority table of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] app { COMMAND | help }</p><p>dcb app { show | flush } dev DEV [ default-prio ] [ ethtype-prio ] [ stream-port-prio ] [ dgram-port-prio ] [ port-prio ] [ dscp-prio ] [ pcp-prio ]</p><p>dcb app { add | del | replace } dev DEV [ default-prio PRIO-LIST ] [ ethtype-prio ET-MAP ] [ stream-port-prio PORT-MAP ] [ dgram-port-prio PORT-MAP ] [ port-prio PORT-MAP ] [ dscp-prio DSCP-MAP ] [ pcp-prio PCP-MAP ]</p><p>PRIO-LIST := [ PRIO-LIST ] PRIO</p><p>ET-MAP := [ ET-MAP ] ET-MAPPING</p><p>ET-MAPPING := ET:PRIO</p><p>PORT-MAP := [ PORT-MAP ] PORT-MAPPING</p><p>PORT-MAPPING := PORT:PRIO</p><p>DSCP-MAP := [ DSCP-MAP ] DSCP-MAPPING</p><p>DSCP-MAPPING := { DSCP | all }:PRIO</p><p>PCP-MAP := [ PCP-MAP ] PCP-MAPPING</p><p>PCP-MAPPING := PCP:PRIO</p><p>ET := { 0x600 .. 0xffff }</p><p>PORT := { 1 .. 65535 }</p><p>DSCP := { 0 .. 63 }</p><p>PCP := { 0(nd/de) .. 7(nd/de) }</p><p>PRIO := { 0 .. 7 }</p><h2>DESCRIPTION</h2>
<p><b>dcb app</b> is used to configure the APP table, or application priority table in the DCB (Data Center Bridging) subsystem. The APP table is used to assign priority to traffic based on values in one of several headers: EtherType, L4 destination port, or DSCP. It also allows configuration of port-default priority that is chosen if no other prioritization rule applies.</p>
<p>DCB APP entries are 3-tuples of selector, protocol ID, and priority. Selector is an enumeration that picks one of the prioritization namespaces. Currently it mostly corresponds to configurable parameters described below. Protocol ID is a value in the selector namespace. E.g. for EtherType selector, protocol IDs are the individual EtherTypes, for DSCP they are individual code points. The priority is the priority that should be assigned to traffic that matches the selector and protocol ID.</p>
<p>The APP table is a set of DCB APP entries. The only requirement is that duplicate entries are not added. Notably, it is valid to have conflicting priority assignment for the same selector and protocol ID. For example, the set of two APP entries (DSCP, 10, 1) and (DSCP, 10, 2), where packets with DSCP of 10 should get priorities 1 and 2, form a well-defined APP table. The <b>dcb app</b> tool allows low-level management of the app table by adding and deleting individual APP 3-tuples through <b>add</b> and <b>del</b> commands. On the other hand, the command <b>replace</b> does what one would typically want in this situation--first adds the new configuration, and then removes the obsolete one, so that only one prioritization is in effect for a given selector and protocol ID.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>show</b></dt> 
<dd>Displays all entries with a given selector. When no selector is given, shows all APP table entries categorized per selector.  </dd> 
<dt><b>flush</b></dt> 
<dd>Removes all entries with a given selector. When no selector is given, removes all APP table entries.  </dd> 
<dt><b>add</b></dt> 
 
<dt><b>del</b></dt> 
<dd>Add and, respectively, remove individual APP 3-tuples to and from the DCB APP table.  </dd> 
<dt><b>replace</b></dt> 
<dd>Takes the list of entries mentioned as parameter, and adds those that are not present in the APP table yet. Then removes those entries, whose selector and protocol ID have been mentioned as parameter, but not with the exact same priority. This has the effect of, for the given selector and protocol ID, ensuring that the table only contains the priority (or priorities) given as parameter.  </dd>
</dl> <h2>PARAMETERS</h2>
<p>The following table shows parameters in a way that they would be used with <b>add</b>, <b>del</b> and <b>replace</b> commands. For <b>show</b> and <b>flush</b>, the parameter name is to be used as a simple keyword without further arguments.</p>

<dl> 
<dt><b>default-prio <i>PRIO-LIST</i></b></dt> 
<dd>The priority to be used for traffic whose priority is otherwise unspecified. The argument is a list of individual priorities. Note that <b>default-prio</b> rules are configured as triplets (<b>EtherType</b>, <b>0</b>, <i>PRIO</i>). <b>dcb app</b> translates these rules to the symbolic name <b>default-prio</b> and back.  </dd> 
<dt><b>ethtype-prio <i>ET-MAP</i></b></dt> 
<dd><i>ET-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are EtherType values. Values are priorities to be assigned to traffic with the matching EtherType.  </dd> 
<dt><b>stream-port-prio <i>PORT-MAP</i></b></dt> 
 
<dt><b>dgram-port-prio <i>PORT-MAP</i></b></dt> 
 
<dt><b>port-prio <i>PORT-MAP</i></b></dt> 
<dd><i>PORT-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are L4 destination port numbers that match on, respectively, TCP and SCTP traffic, UDP and DCCP traffic, and either of those. Values are priorities that should be assigned to matching traffic.  </dd> 
<dt><b>dscp-prio <i>DSCP-MAP</i></b></dt> 
<dd><i>DSCP-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are DSCP points, values are priorities assigned to traffic with matching DSCP. DSCP points can be written either directly as numeric values, or using symbolic names specified in <b>/etc/iproute2/rt_dsfield</b> (however note that the file specifies full 8-bit dsfield values, whereas <b>dcb app</b> will only use the higher six bits). <b>dcb app show</b> will similarly format DSCP values as symbolic names if possible. The command line option <b>-N</b> turns the show translation off.  </dd> 
<dt><b>pcp-prio <i>PCP-MAP</i></b></dt> 
<dd><i>PCP-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are PCP/DEI. Values are priorities assigned to traffic with matching PCP/DEI. PCP/DEI values are written as a combination of numeric and symbolic values, to accommodate both. PCP is always in numerical form, e.g., 0 .. 7 and DEI in symbolic form, e.g., 'de' (drop-eligible), indicating that the DEI bit is 1 or 'nd' (not-drop-eligible), indicating that the DEI bit is 0. In combination 2de:1 translates to a mapping of PCP=2 and DEI=1 to priority 1.  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Prioritize traffic with DSCP 0 to priority 0, 24 to 3 and 48 to 6:</p>

<p># dcb app add dev eth0 dscp-prio 0:0 24:3 48:6</p>
<p>Add another rule to configure DSCP 24 to priority 2 and show the result:</p>

<p># dcb app add dev eth0 dscp-prio 24:2 <br/> # dcb app show dev eth0 dscp-prio <br/> dscp-prio 0:0 CS3:2 CS3:3 CS6:6 <br/> # dcb -N app show dev eth0 dscp-prio <br/> dscp-prio 0:0 24:2 24:3 48:6</p>
<p>Reconfigure the table so that the only rule for DSCP 24 is for assignment of priority 4:</p>

<p># dcb app replace dev eth0 dscp-prio 24:4 <br/> # dcb app -N show dev eth0 dscp-prio <br/> dscp-prio 0:0 24:4 48:6</p>
<p>Flush all DSCP rules:</p>

<p># dcb app flush dev eth0 dscp-prio <br/> # dcb app show dev eth0 dscp-prio <br/> (nothing)</p>
<p>Add a rule to map traffic with PCP 1 and DEI 0 to priority 1 and PCP 2 and DEI 1 to priority 2:</p>

<p># dcb app add dev eth0 pcp-prio 1nd:1 2de:2 <br/> # dcb app show dev eth0 pcp-prio <br/> pcp-prio 1nd:1 2de:2</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Petr Machata &lt;me@pmachata.org&gt;</p>
