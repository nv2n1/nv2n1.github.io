---
title: "fipvlan(8)"
name: "fipvlan"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fipvlan/"
description: "fipvlan – Fibre Channel over Ethernet VLAN Discovery"
---

<p>fipvlan – Fibre Channel over Ethernet VLAN Discovery</p> <h2>SYNOPSIS</h2>
<p>fipvlan [-c|--create] [-d|--debug] [-s|--start] [-m|--mode fabric|vn2vn] [-u|--link-up] interfaces</p><p>fipvlan -a|--auto [-c|--create] [-d|--debug] [-s|--start] [-m|--mode fabric|vn2vn] [-l|--link-retry count] [-u|--link-up]</p><p>fipvlan -h|--help</p><p>fipvlan -v|--version</p><h2>DESCRIPTION</h2>
<p>The <b>fipvlan</b> command performs Fibre Channel over Ethernet (FCoE) Initialization Protocol (FIP) VLAN Discovery over Ethernet interfaces. <b>fipvlan</b> can be used as a diagnostic tool to determine which VLANs have FCoE services available on a network, prior to configuring VLAN interfaces and the <i>Open-FCoE</i> initiator. <b>fipvlan</b> can also be used to create VLAN interfaces as they are discovered, and to start the <i>Open-FCoE</i> initiator. The <b>--create</b> and <b>--start</b> options are primarily intended to be used as part of an <i>Open-FCoE</i> boot solution. FCoE instances started in this way cannot be destroyed or reset by fcoeadm.</p>
<p><b>fipvlan</b> takes a list of network interface names to run the VLAN discovery protocol over, or the <b>--auto</b> option to use all available Ethernet interfaces.</p>
<p><b>fipvlan</b> will enable any interface which is found disabled. If no response is received on that interface it will be shutdown again when <b>fipvlan</b> terminates.</p> <h2>OPTIONS</h2>
<p><b>-a</b>, <b>--auto</b></p>
<p>Use all Ethernet interfaces currently available</p>
<p><b>-c</b>, <b>--create</b></p>
<p>Create network interfaces for discovered FCoE VLANs. If a VLAN device already exists for a discovered VLAN, a new VLAN device will not be created.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debugging output</p>
<p><b>-s</b>, <b>--start</b></p>
<p>Start the <i>Open-FCoE</i> initiator on discovered FCoE VLANs</p>
<p><b>-m</b>, <b>--mode</b></p>
<p>fabric|vn2vn Specify whether VLAN discovery is performed in the default fabric mode, or in VN2VN mode.</p>
<p><b>-f</b>, <b>--suffix</b> <i>suffix</i></p>
<p>Append the specified string <i>suffix</i> to VLAN interface names.</p>
<p><b>-l</b>, <b>--link-retry</b> <i>count</i></p>
<p>Retry check for link up to <i>count</i> times. The link state is checked every 1000 ms. The default number of retries is 20.</p>
<p><b>-u</b>, <b>--link-up</b></p>
<p>Leave link up if a FIP response has been received.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display a help message with basic usage instructions</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Display the <b>fipvlan</b> version string</p> <h2>VLAN NAMING CONVENTIONS</h2>
<p>If a new VLAN device is created, it will have the name <i>dev</i>.<i>vlan</i>; where <i>dev</i> is the name of the Ethernet parent device and <i>vlan</i> is the discovered VLAN ID number. An optional suffix may be appended to this with the the <b>-f</b> command line option.</p> <h2>EXAMPLES</h2>
<p>Display all discoverable VLANs with FCoE services</p>
 <pre>fipvlan --auto</pre> <p>Discover FCoE VLANs on interface eth2, create VLAN devices and start the <i>Open-FCoE</i> initiator</p>
 <pre>fipvlan --create --start eth2</pre> <p>In this example if FCoE services were available on VLAN 101 of network interface eth2, then a VLAN interface eth2.101 would be created and used as the parent device for the initiator.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fcoeadm/">fcoeadm</a></b>(8) <b><a href="/docs/linux/man/8-fcoemon/">fcoemon</a></b>(8)</p> <h2>SUPPORT</h2>
<p><b>fipvlan</b> is part of the <i>fcoe-utils</i> package, maintained through the <i>Open-FCoE</i> project. Resources for both developers and users can be found at the <i>Open-FCoE</i> website http://open-fcoe.org/</p>
