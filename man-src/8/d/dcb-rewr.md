---
title: "dcb-rewr(8)"
name: "dcb-rewr"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dcb-rewr/"
description: "dcb-rewr – show / manipulate the rewrite table of the DCB (Data Center Bridging) subsystem"
---

<p>dcb-rewr – show / manipulate the rewrite table of the DCB (Data Center Bridging) subsystem</p> <h2>SYNOPSIS</h2>
<p>dcb [ OPTIONS ] rewr { COMMAND | help }</p><p>dcb rewr { show | flush } dev DEV [ prio-dscp ] [ prio-pcp ]</p><p>dcb rewr { add | del | replace } dev DEV [ prio-dscp DSCP-MAP ] [ prio-pcp PCP-MAP ]</p><p>DSCP-MAP := [ DSCP-MAP ] DSCP-MAPPING</p><p>DSCP-MAPPING := PRIO:{ DSCP | all }</p><p>PCP-MAP := [ PCP-MAP ] PCP-MAPPING</p><p>PCP-MAPPING := PRIO:PCP</p><p>DSCP := { 0 .. 63 }</p><p>PCP := { 0(nd/de) .. 7(nd/de) }</p><p>PRIO := { 0 .. 7 }</p><h2>DESCRIPTION</h2>
<p><b>dcb rewr</b> is used to configure the rewrite table, in the DCB (Data Center Bridging) subsystem. The rewrite table is used to rewrite certain values in the packet headers, based on packet priority.</p>
<p>DCB rewrite entries are, like DCB APP entries, 3-tuples of selector, protocol ID, and priority. Selector is an enumeration that picks one of the prioritization namespaces. Currently, only the DSCP and PCP selector namespaces are supported by dcb rewr.</p>
<p>The rewrite table is a list of DCB rewrite rules that applies to packets with matching priority. Notably, it is valid to have conflicting rewrite assignments for the same selector and priority. For example, the set of two rewrite entries (DSCP, 10, 1) and (DSCP, 11, 1), where packets with priority 1 should have their DSCP values rewritten to both 10 and 11, form a well-defined rewrite table. <b>dcb rewr</b> tool allows low-level management of the rewrite table by adding and deleting individual rewrite 3-tuples through <b>add</b> and <b>del</b> commands. On the other hand, the command <b>replace</b> does what one would typically want in this situation--first adds the new configuration, and then removes the obsolete one, so that only one rewrite rule is in effect for a given selector and priority.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>show</b></dt> 
<dd>Displays all entries with a given selector. When no selector is given, shows all rewrite table entries categorized per selector.  </dd> 
<dt><b>flush</b></dt> 
<dd>Removes all entries with a given selector. When no selector is given, removes all rewrite table entries.  </dd> 
<dt><b>add</b></dt> 
 
<dt><b>del</b></dt> 
<dd>Add and, respectively, remove individual rewrite 3-tuples to and from the DCB rewrite table.  </dd> 
<dt><b>replace</b></dt> 
<dd>Takes the list of entries mentioned as parameter, and adds those that are not present in the rewrite table yet. Then removes those entries, whose selector and priority have been mentioned as parameter, but not with the exact same protocol ID. This has the effect of, for the given selector and priority, ensuring that the table only contains the protocol ID (or IDs) given as parameter.  </dd>
</dl> <h2>PARAMETERS</h2>
<p>The following table shows parameters in a way that they would be used with <b>add</b>, <b>del</b> and <b>replace</b> commands. For <b>show</b> and <b>flush</b>, the parameter name is to be used as a simple keyword without further arguments.</p>

<dl> 
<dt><b>prio-dscp <i>DSCP-MAP</i></b></dt> 
<dd><i>DSCP-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are priorities, values are DSCP points for traffic with matching priority. DSCP points can be written either directly as numeric values, or using symbolic names specified in <b>/etc/iproute2/rt_dsfield</b> (however note that the file specifies full 8-bit dsfield values, whereas <b>dcb rewr</b> will only use the higher six bits). <b>dcb rewr show</b> will similarly format DSCP values as symbolic names if possible. The command line option <b>-N</b> turns the show translation off.  </dd> 
<dt><b>prio-pcp <i>PCP-MAP</i></b></dt> 
<dd><i>PCP-MAP</i> uses the array parameter syntax, see <b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8) for details. Keys are priorities. Values are PCP/DEI for traffic with matching priority. PCP/DEI values are written as a combination of numeric and symbolic values, to accommodate both. PCP is always in numeric form, e.g., 0 .. 7 and DEI in symbolic form, e.g., 'de' (drop-eligible), indicating that the DEI bit is 1 or 'nd' (not-drop-eligible), indicating that the DEI bit is 0. In combination 1:2de translates to a mapping of priority 1 to PCP=2 and DEI=1.  </dd>
</dl> <h2>EXAMPLE &amp; USAGE</h2>
<p>Add a rule to rewrite DSCP to 0, 24 and 48 for traffic with priority 0, 3 and 6, respectively:</p>
<p># dcb rewr add dev eth0 prio-dscp 0:0 3:24 6:48</p>
<p>Add a rule to rewrite DSCP to 25 for traffic with priority 3:</p>
<p># dcb rewr add dev eth0 prio-dscp 3:25 <br/> # dcb rewr show dev eth0 prio-dscp <br/> prio-dscp 0:0 3:CS3 3:25 6:CS6 <br/> # dcb -N rewr show dev eth0 prio-dscp <br/> prio-dscp 0:0 3:24 3:25 6:48</p>
<p>Reconfigure the table so that only one rule exists for rewriting traffic with priority 3.</p>

<p># dcb rewr replace dev eth0 prio-dscp 3:26 <br/> # dcb rewr -N show dev eth0 prio-dscp <br/> prio-dscp 0:0 3:26 6:48</p>
<p>Flush all DSCP rules:</p>

<p># dcb rewr flush dev eth0 prio-dscp <br/> # dcb rewr show dev eth0 prio-dscp <br/> (nothing)</p>
<p>Add a rule to rewrite PCP to 1 and DEI to 0 for traffic with priority 1 and a rule to rewrite PCP to 2 and DEI to 1 for traffic with priority 2:</p>

<p># dcb rewr add dev eth0 prio-pcp 1:1nd 2:2de <br/> # dcb rewr show dev eth0 prio-pcp <br/> prio-pcp 1:1nd 2:2de</p>
 <h2>EXIT STATUS</h2>
<p>Exit status is 0 if command was successful or a positive integer upon failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dcb/">dcb</a></b>(8), <b><a href="/docs/linux/man/8-dcb-app/">dcb-app</a></b>(8), <b>dcb-apptrust</b>(8)</p>
 <h2>REPORTING BUGS</h2>
<p>Report any bugs to the Network Developers mailing list <b>&lt;netdev@vger.kernel.org&gt;</b> where the development and maintenance is primarily done. You do not have to be subscribed to the list to send a message there.</p>
 <h2>AUTHOR</h2>
<p>Daniel Machon &lt;daniel.machon@microchip.com&gt;</p>
