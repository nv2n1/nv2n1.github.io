---
title: "smcr-device(8)"
name: "smcr-device"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smcr-device/"
description: "smcd-device – Print information about SMC-D devices"
---

<p>smcd-device – Print information about SMC-D devices</p>
<p>smcr-device - Print information about SMC-R devices</p>
 <h2>SYNOPSIS</h2>
<p>smcd [ OPTIONS ] device { COMMAND | help }</p><p>smcd device [ show ] [ all ]</p><p>smcr [ OPTIONS ] device { COMMAND | help }</p><p>smcr device [ show ] [ all ] [ netdev NETDEV ] [ ibdev IBDEV ]</p><h2>DESCRIPTION</h2>
<p>The <b>smcd device</b> command displays SMC-D devices and their properties. The <b>smcr device</b> command displays SMC-R devices and their properties.</p>
 <h3>smcd,smcr device show</h3>
<p>inspect the device properties</p>

<dl> 
<dt><b>all (default)</b></dt> 
<dd>List all devices.  </dd> 
<dt><b>netdev</b><i> NETDEV</i></dt> 
<dd><b>SMC-R</b> only: limit the command output to the device with the specified network device name.  </dd> 
<dt><b>ibdev</b><i> IBDEV</i></dt> 
<dd><b>SMC-R</b> only: limit the command output to the device port with the specified RoCE device name.  </dd>
</dl> <h2>OUTPUT</h2> <h3>Net-Dev</h3>
<p>Network device name.</p> <h3>IB-Dev</h3>
<p>RoCE (InfiniBand) device name.</p> <h3>IB-P</h3>
<p>InfiniBand port of the RoCE device. According to the InfiniBand conventions, the port count starts at 1. Consequently, devices where each port is represented as a separate device will indicate the port as the first port for all ports.</p> <h3>IB-State</h3>
<p>State of the RoCE device port.</p>
<dl> 
<dt><i>INACTIVE</i></dt> 
<dd>The RoCE device port is inactive.</dd> 
<dt><i>ACTIVE</i></dt> 
<dd>The RoCE device port is active.</dd>
</dl> <h3>Type</h3>
<p>Type of the underlying PCI device.</p>
<dl> 
<dt><i>RoCE_Express</i></dt> 
<dd>Underlying used device is RoCE Express.</dd> 
<dt><i>RoCE_Express2</i></dt> 
<dd>Underlying used device is RoCE Express 2.</dd> 
<dt><i>ISM</i></dt> 
<dd>Underlying used device is ISM.</dd>
</dl> <h3>Crit / InUse</h3>
<p>Show whether the device is critical i.e. without failover possibility(SMC-R) or whether the device is in use.(SMC-D)</p>
<dl> 
<dt><i>Yes</i></dt> 
<dd>For SMC-R, there is at least one link group running on the device with state &quot;SINGLE&quot; or locally &quot;ASYMMETRIC&quot; which means one or more link groups without a failover device in case of a link failure. In case of SMC-D, there is at least one link group running on the ISM device.</dd> 
<dt><i>No</i></dt> 
<dd>For SMC-R, there is no link group running on the device with state &quot;SINGLE&quot; or locally &quot;ASYMMETRIC&quot; which means the link group(s) have a fallback device in case of a failure. In case of SMC-D, there is no link group running on the ISM device.</dd>
</dl> <h3>FID</h3>
<p>Function ID of the PCI device.</p> <h3>PCI-ID</h3>
<p>ID of the PCI device.</p> <h3>PCHID</h3>
<p>Physical channel ID of the PCI device.</p> <h3>#Links</h3>
<p>Number of links (SMC-R)/link groups (SMC-D) on the device.</p> <h3>PNET-ID</h3>
<p>PNET ID of the device. Leading asterisk &quot;*&quot; means PNET ID is set by the user. (e.g &quot;*PNET-ID&quot;)</p>
 <h2>EXAMPLES</h2>
<p>1. Show all SMC-D devices: <br/> <b># smcd device show all</b> <br/>
</p>
<p>2. Show all SMC-R devices: <br/> <b># smcr devices show all</b> <br/>
</p>
<p>3. Show all SMC-R devices with RoCE (InfiniBand) device name &quot;mlx4_0&quot;: <br/> <b># smcr device show ibdev mlx4_0</b> <br/>
</p>
<p>4. Show all SMC-R devices with network device name &quot;eth0&quot;: <br/> <b># smcr device show netdev eth0</b> <br/>
</p> <h2>SEE ALSO</h2>
<p><b>smcd</b>(8), <b>smcr</b>(8)</p>
