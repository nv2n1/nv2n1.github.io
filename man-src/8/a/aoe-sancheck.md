---
title: "aoe-sancheck(8)"
name: "aoe-sancheck"
section: "8"
letter: "a"
url: "/docs/linux/man/8-aoe-sancheck/"
description: "aoe-sancheck – verify storage network capabilities"
---

<p>aoe-sancheck – verify storage network capabilities</p> <h2>SYNOPSIS</h2>
<pre><code>aoe-sancheck [-v]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>aoe-sancheck</i> command collects information about the local interfaces and probes the network for ATA over Ethernet devices, validating the paths for each device. It does not use the aoe kernel module but rather the bpf interface to evaluate the network. As such, the aoe module does not need to be loaded to perform the test.</p>
<p>The output of the command is divided into two sections: information about the local interfaces followed by a list of detected AoE devices. The first section displays the local interfaces, if the interface is up or down, its configured MTU, and the PCI ID for the interface.</p>
<p>The second section lists detected AoE devices, one per line, with the following information:</p>
<dl> 
<dt><b>Device</b></dt> 
<dd>The device name of the form <i>eX.Y</i> where <i>X</i> is the AoE device shelf address, and <i>Y</i> is the AoE device slot address.</dd> 
<dt><b>Macs</b></dt> 
<dd>The number of mac addresses detected for this device.</dd> 
<dt><b>Payload</b></dt> 
<dd>The number of bytes of data the device can handle in a single AoE request. This number does not represent the total frame size as it does not include bytes from ethernet or AoE headers.</dd> 
<dt><b>Local Interfaces</b></dt> 
<dd>The list of local interfaces from which the device is visible.</dd>
</dl> <h3>Options</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>Prints out additional raw information.</dd>
</dl> <h2>DIAGNOSIS</h2>
<p>For each device, <i>aoe-sancheck</i> may print out additional lines of suggestions or warnings. The following checks are made:</p>
<dl> 
<dt><b>The MTU of the local interfaces is set high enough to handle the AoE device's reported payload. </b></dt> 
<dd>Depending on the host NIC's capabilities and storage network switch's capabilities, best performance may or may not be with local interface MTU set higher than a device's payload size.</dd> 
<dt><b>The number of local interfaces matches the number of interfaces on the device. </b></dt> 
<dd>Best performance comes from having a host and device with comparable bandwidth. <i>Aoe-sancheck</i> simply counts the number of interfaces involved and does not figure link bandwidth in its comparison.</dd> 
<dt><b>All local interfaces for an AoE device have the same MTU.</b></dt> 
<dd>If one interface for a device has a smaller MTU than the others, the AoE driver must use the smaller payload size for all interfaces.</dd> 
<dt><b>Each path to the device is capable of the configured payload size.</b></dt> 
<dd>This check detects the situation where a local interface is configured for jumbo frames and the AoE device is capable of jumbo frames, but some aspect of the network is incapable of passing frames that size, for example, a misconfigured switch. <i>Aoe-sancheck</i> reports the maximum payload size the path is capable of if less than the configured payload size.</dd>
</dl> <h2>BUGS</h2>
<p>The program may sometimes display inconsistent results between runs showing that a path is capable of a smaller frame size than it actually is. If you see this behavior, please email one of the authors with your verbose output.</p>
<p>The program probes only the first 32 ethernet interfaces found in the system.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-aoeping/">aoeping</a></i>(8), <i>aoetools</i>(8)</p> <h2>AUTHORS</h2>
<p>Justin Sanders (justin@coraid.com), Sam Hopkins (sah@coraid.com)</p>
