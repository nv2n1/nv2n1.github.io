---
title: "smc_pnet(8)"
name: "smc_pnet"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smc_pnet/"
description: "smc_pnet – create, destroy, and change the SMC PNET table"
---

<p>smc_pnet – create, destroy, and change the SMC PNET table</p>
 <h2>SYNOPSIS</h2>
<p>smc_pnet { -a | --add &lt;pnetid&gt; } { -I | --interface &lt;ethernet-interface&gt; }</p><p>smc_pnet { -a | --add &lt;pnetid&gt; } { -D | --ibdevice &lt;infiniband-or-ISM-device&gt; } [ -P | --ibport &lt;infiniband-port&gt; ]</p><p>smc_pnet { -a | --add &lt;pnetid&gt; } { -I | --interface &lt;ethernet-interface&gt; } { -D | --ibdevice &lt;infiniband-or-ISM-device&gt; } [ -P | --ibport &lt;infiniband-port&gt; ]</p><p>smc_pnet { -s | --show &lt;pnetid&gt; }</p><p>smc_pnet { -d | --delete &lt;pnetid&gt; }</p><p>smc_pnet { -f | --flush }</p><p>smc_pnet { -v | --version }</p><p>smc_pnet { -h | --help }</p><h2>DESCRIPTION</h2>
<p>The SMC protocol requires grouping of standard Ethernet and RoCE networks or ISM devices. Such groups are called <i>Physical Networks</i> (PNETs). The mapping is configured within a table called <i>pnet table</i>. Any Ethernet interface can be combined with the RDMA-capable network interface card (RNIC) or a DMA-capable ISM device, if they belong to the same Converged Ethernet fabric. To configure mapping of a RoCE Adapter port or an ISM device to a standard Ethernet interface, both devices need to have the same PNET ID; either hardware-defined or user-defined using the pnet table. Hardware-defined PNET IDs cannot be overwritten. The Ethernet interface or the RNIC or a DMA-capable ISM device may not be present while creating a pnet table entry. Such pnet table entries will be applied once the corresponding interface or device comes online. The entry will still remain in the pnet table when the interface or device is removed. The entire pnet table is not persistent across reboots.</p>

<p>The <b>smc_pnet</b> command configures the pnet table.</p>
 <h2>OPTIONS</h2>
<p>By default, <b>smc_pnet</b> shows all entries of the pnet table.</p>
<dl> 
<dt><i>&lt;pnetid&gt;</i></dt> 
<dd>defines a name for a grouping of Ethernet interface and RNICs or ISM devices. A PNET ID consists of up to 16 alphanumeric uppercase characters without blanks.</dd> 
<dt><b>-a, --add</b></dt> 
<dd>creates a new PNET ID definition to the pnet table (if it does not already exist). Only one PNET ID can be defined for a certain Ethernet interface, a certain InfiniBand device port or a certain ISM device. Adding more than one PNET ID fails. Hardware defined PNET IDs cannot be overwritten.</dd> 
<dt><b>-s, --show</b></dt> 
<dd>shows a certain PNET ID definition in the pnet table.</dd> 
<dt><b>-d, --delete</b></dt> 
<dd>deletes an existing PNET ID definition from the pnet table.</dd> 
<dt><b>-f, --flush</b></dt> 
<dd>removes all PNET ID definitions from the pnet table.</dd> 
<dt><b>-I, --interface &lt;ethernet-interface&gt;</b></dt> 
<dd>specifies the name of the Ethernet interface to be added for a certain PNET ID definition.</dd> 
<dt><b>-D, --ibdevice &lt;infiniband-or-ISM-device&gt;</b></dt> 
<dd>specifies the ID of the InfiniBand device or ISM device.</dd> 
<dt><b>-P, --ibport &lt;infiniband-port&gt;</b></dt> 
<dd>specifies the port number of the InfiniBand device port. Valid numbers are 1 or 2. The default value is 1.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>displays smc_pnet program version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>displays a brief smc_pnet usage information.  </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Define PNET ID ABC for the ethernet device names encf500 and bond0, and define</b> <b>PNET ID ABC for the InfiniBand device ID 0001:00:00.0 (port 2) and the ISM</b> <b>device ID 0004:00:00.0:</b></p> 
<pre>$ smc_pnet -a ABC -I encf500
$ smc_pnet -a ABC -I bond0
$ smc_pnet -a ABC -D 0001:00:00:00.0 -P 2
$ smc_pnet -a ABC -D 0004:00:00:00.0</pre> <pre><b>Show all pnet table entries:</b></pre> <pre>$ smc_pnet
ABC encf500 n/a 255
ABC bond0 n/a 255
ABC n/a 0001:00:00.0 2
ABC n/a 0004:00:00.0 1</pre> <pre><b>Define PNET ID XYZ for the ethernet interface name vlan0201 and the InfiniBand</b>
<b>device ID 0001:00:00.0 (port 1):</b></pre> <pre>$ smc_pnet -a XYZ -I vlan0201 -D 0001:00:00.0 -P 1</pre> <pre><b>Show all entries for PNET ID XYZ:</b></pre> <pre>$ smc_pnet -s XYZ
XYZ vlan0201 n/a 255
XYZ n/a 0001:00:00.0 1</pre> <pre><b>Delete all pnet table entries with PNET ID named ABC:</b></pre> <pre>$ smc_pnet -d ABC</pre> <pre><b>Delete all entries in the pnet table:</b></pre> <pre>$ smc_pnet -f</pre> <h2>RETURN CODES</h2>
<p>Successful <b>smc_pnet</b> commands return 0. If an error occurs, <b>smc_pnet</b> writes a message to stderr and completes with a return code other than 0.</p> <h2>SEE ALSO</h2>
<p><b>af_smc</b>(7), <b>smc_chk</b>(8) <b>smc_rnics</b>(8), <b>smc_run</b>(8), <b>smcd</b>(8), <b>smcr</b>(8), <b>smcss</b>(8)</p>
