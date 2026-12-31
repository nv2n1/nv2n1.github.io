---
title: "fcoeadm(8)"
name: "fcoeadm"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcoeadm/"
description: "fcoeadm – The Open-FCoE Administration Tool"
---

<p>fcoeadm – The Open-FCoE Administration Tool</p> <h2>SYNOPSIS</h2>
<p>fcoeadm [-m|--mode fabric|vn2vn] -c|--create ethX</p><p>fcoeadm -d|--destroy ethX</p><p>fcoeadm -r|--reset ethX</p><p>fcoeadm -S|--Scan [ethX]</p><p>fcoeadm -i|--interface [ethX]</p><p>fcoeadm -f|--fcf [ethX]</p><p>fcoeadm -t|--target [ethX]</p><p>fcoeadm -l|--lun [ethX]</p><p>fcoeadm -s|--stats ethX [interval]</p><p>fcoeadm -b|--lesb ethX [interval]</p><p>fcoeadm -h|--help</p><p>fcoeadm -v|--version</p><h2>DESCRIPTION</h2>
<p>The <b>fcoeadm</b> utility is the Fibre Channel over Ethernet (FCoE) management tool for the <i>Open-FCoE</i> project. <b>fcoeadm</b> may be used to create, destroy, and reset an FCoE instance on a given network interface. For these operations <b>fcoeadm</b> sends a command to a running <b>fcoemon</b> process, via a socket interface. <b>fcoemon</b> will then perform the requested operation.</p>
<p><b>fcoeadm</b> also provides operations to query information about FCoE instances, including interface information, target information, LUN information, and port statistics. For much of this information, <b>fcoeadm</b> relies on the <i>libhbalinux</i> implementation of the <i>HBA API</i>. Only one operation may be given on a command.</p> <h2>OPTIONS</h2>
<p><b>-m</b>, <b>--mode</b> fabric|vn2vn</p>
<p>Used together with the create option to control the FCoE mode of operation. The mode defaults to fabric but this option allows the selection of vn2vn mode.</p> <h2>OPERATIONS</h2>
<p><b>-c</b>, <b>--create</b> <i>ethX</i></p>
<p>Creates an FCoE instance based on the specified network interface. Note that if there is not an fcoemon configuration file for the interface (/etc/fcoe/cfg-ethX, see <b>fcoemon</b>), then the created FCoE instance will not require DCB.</p>
<p><b>-d</b>, <b>--destroy</b> <i>ethX</i></p>
<p>Destroys the FCoE instance on the specified network interface. This will not destroy FCoE instances created by fipvlan.</p>
<p><b>-r</b>, <b>--reset</b> <i>ethX</i></p>
<p>Resets the FCoE instance on the specified network interface. This will not reset FCoE instances created by fipvlan.</p>
<p><b>-S</b>, <b>--Scan</b> <i>ethX</i></p>
<p>Rescan for new targets and LUNs on the provided instance. This command will not rescan any NPIV instances created on the same port. This will not rescan any FCoE instance created by fipvlan.</p>
<p><b>-i</b>, <b>--interface</b> [<i>ethX</i>]</p>
<p>Show information about the FCoE instance on the specified network interface, or all FCoE instances if no network interface is specified.</p>
<p><b>-f</b>, <b>--fcf</b> [<i>ethX</i>]</p>
<p>Show information about the discovered Fibre Channel Forwarders (FCFs) on the specified network interface, or all discovered FCFs if no network interface is specified.</p>
<p><b>-t</b>, <b>--target</b> [<i>ethX</i>]</p>
<p>Show information about the discovered targets associated with the FCoE instance on the specified network interface. If no network interface is specified, information about discovered targets from all FCoE instances will be shown.</p>
<p><b>-l</b>, <b>--lun</b> [<i>ethX</i>]</p>
<p>Show detailed information about the discovered SCSI LUNs associated with the FCoE instance on the specified network interface. If no network interface is specified, information about SCSI LUNs from all FCoE instances will be shown.</p>
<p><b>-s</b>, <b>--stats</b> <i>ethX</i> [<i>interval</i>]</p>
<p>Show the statistics (including FC4 statistics) of the FCoE connection on the specified network interface. The information will be displayed repeatedly until the user cancels the command. The statistics will be printed every specified <i>interval</i> (in seconds). <i>interval</i> should be specified as a whole number greater than 0. If <i>interval</i> is not specified, a default interval of one second is used.</p>
<p><b>-b</b>, <b>--lesb</b> <i>ethX</i> [<i>interval</i>]</p>
<p>Show the Link Error Statistics Block (LESB) of the FCoE connection on the specified network interface. The information will be displayed repeatedly until the user cancels the command. The LESB statistics will be printed every specified <i>interval</i> (in seconds). <i>interval</i> should be specified in whole integers greater than 0. If the <i>interval</i> is not specified, a default interval of one second is used.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Displays the usage message of the <b>fcoeadm</b> command.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Displays the version of the <b>fcoeadm</b> command.</p> <h2>INTERFACE NAMES</h2>
<p>The actual name for <i>ethX</i> depends on the <b>AUTO_VLAN</b> setting in the fcoemon interface configuration (/etc/fcoe/cfg-ethX, see <b>fcoemon</b>).</p>
<p>If <b>AUTO_VLAN</b> is set to <i>yes</i>, the interface name <i>ethX</i> references the network device itself. If <b>AUTO_VLAN</b> is set to <i>no</i>, the interface name <i>ethX</i> references the VLAN device.</p> <h2>EXAMPLES</h2>
<p>Creates an FCoE instance on eth2.101</p>
 <pre>fcoeadm -c eth2.101</pre> <p>Creates an FCoE VN2VN instance on eth2.101</p>
 <pre>fcoeadm -m vn2vn -c eth2.101</pre> <p>Destroys the FCoE instance on eth2.101</p>
 <pre>fcoeadm -d eth2.101</pre> <p>Resets the FCoE instance on eth2.101</p>
 <pre>fcoeadm -r eth2.101</pre> <p>Show the information of all the adapters and their ports having FCoE instances created</p>
 <pre>fcoeadm -i</pre> <p>Show the information of all FCoE instances on interface eth3.</p>
 <pre>fcoeadm -i eth3</pre> <p>Show the information of all the discovered targets from all the ports having FCoE instances created (they may be on different adapter cards). A brief listing of discovered LUNs are listed after the target they are associated with, if any</p>
 <pre>fcoeadm -t</pre> <p>Show the information of all the discovered targets from a given port (eth3) having FCoE instance created. A brief listing of discovered LUNs are listed after each target they are associated with, if any</p>
 <pre>fcoeadm -t eth3</pre> <p>Show the detailed information of all the LUNs discovered on all FCoE connections</p>
 <pre>fcoeadm -l</pre> <p>Show the detailed information of all the LUNs associated with a specific interface</p>
 <pre>fcoeadm -l eth3.101</pre> <p>Show the statistics information of a specific port eth3 having FCoE instances created. The statistics are displayed one line per time interval. The default interval is one second if an interval is not specified</p>
 <pre>fcoeadm -s eth3</pre>  <pre>fcoeadm -s eth3 3</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fcoemon/">fcoemon</a></b>(8)</p> <h2>SUPPORT</h2>
<p><b>fcoeadm</b> is part of the <i>fcoe-utils</i> package, maintained through the <i>Open-FCoE</i> project. Resources for both developers and users can be found at the <i>Open-FCoE</i> website http://open-fcoe.org/</p>
