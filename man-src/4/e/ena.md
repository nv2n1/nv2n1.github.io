---
title: "ena(4)"
name: "ena"
section: "4"
letter: "e"
url: "/docs/linux/man/4-ena/"
description: "ena – FreeBSD kernel driver for Elastic Network Adapter (ENA) family"
---

<p><code>ena</code> – FreeBSD kernel driver for Elastic Network Adapter (ENA) family</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in the kernel configuration file:</p><p>device ena</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ena_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The ENA is a networking interface designed to make good use of modern CPU features and system architectures.</p>
<p>The ENA device exposes a lightweight management interface with a minimal set of memory mapped registers and extendable command set through an Admin Queue.</p>
<p>The driver supports a range of ENA devices, is link-speed independent (i.e., the same driver is used for 10GbE, 25GbE, 40GbE, etc.), and has a negotiated and extendable feature set.</p>
<p>Some ENA devices support SR-IOV. This driver is used for both the SR-IOV Physical Function (PF) and Virtual Function (VF) devices.</p>
<p>The ENA devices enable high speed and low overhead network traffic processing by providing multiple Tx/Rx queue pairs (the maximum number is advertised by the device via the Admin Queue), a dedicated MSI-X interrupt vector per Tx/Rx queue pair, and CPU cacheline optimized data placement.</p>
<p>The <code>ena</code> driver supports industry standard TCP/IP offload features such as checksum offload and TCP transmit segmentation offload (TSO). Receive-side scaling (RSS) is supported for multi-core scaling.</p>
<p>The <code>ena</code> driver and its corresponding devices implement health monitoring mechanisms such as watchdog, enabling the device and driver to recover in a manner transparent to the application, as well as debug logs.</p>
<p>Some of the ENA devices support a working mode called Low-latency Queue (LLQ), which saves several more microseconds. This feature will be implemented for driver in future releases.</p> <h2>HARDWARE</h2>
<p>Supported PCI vendor ID/device IDs:</p>

<ul> <li>1d0f:0ec2 - ENA PF</li> <li>1d0f:1ec2 - ENA PF with LLQ support</li> <li>1d0f:ec20 - ENA VF</li> <li>1d0f:ec21 - ENA VF with LLQ support</li>
</ul> <h2>DIAGNOSTICS</h2> <h3>Device initialization phase:</h3>
<dl> 
<dt>ena%d: failed to init mmio read less</dt> 
<dd> <p>Error occurred during initialization of the mmio register read request.</p> </dd> 
<dt>ena%d: Can not reset device</dt> 
<dd> <p>Device could not be reset. <br/> Device may not be responding or is already during reset.</p> </dd> 
<dt>ena%d: device version is too low</dt> 
<dd> <p>Version of the controller is too old and it is not supported by the driver.</p> </dd> 
<dt>ena%d: Invalid dma width value %d</dt> 
<dd> <p>The controller is able to request dma transaction width. <br/> Device stopped responding or it demanded invalid value.</p> </dd> 
<dt>ena%d: Can not initialize ena admin queue with device</dt> 
<dd> <p>Initialization of the Admin Queue failed. <br/> Device may not be responding or there was a problem with initialization of the resources.</p> </dd> 
<dt>ena%d: Cannot get attribute for ena device rc: %d</dt> 
<dd> <p>Failed to get attributes of the device from the controller.</p> </dd> 
<dt>ena%d: Cannot configure aenq groups rc: %d</dt> 
<dd> <p>Errors occurred when trying to configure AENQ groups.</p> </dd>
</dl> <h3>Driver initialisation/shutdown phase:</h3>
<dl> 
<dt>ena%d: PCI resource allocation failed!</dt> 
 
<dt>ena%d: allocating ena_dev failed</dt> 
 
<dt>ena%d: failed to pmap registers bar</dt> 
 
<dt>ena%d: Error while setting up bufring</dt> 
 
<dt>ena%d: Error with initialization of IO rings</dt> 
 
<dt>ena%d: can not allocate ifnet structure</dt> 
 
<dt>ena%d: Error with network interface setup</dt> 
 
<dt>ena%d: Failed to enable and set the admin interrupts</dt> 
 
<dt>ena%d: Failed to allocate %d, vectors %d</dt> 
 
<dt>ena%d: Failed to enable MSIX, vectors %d rc %d</dt> 
 
<dt>ena%d: Error with MSI-X enablement</dt> 
 
<dt>ena%d: could not allocate irq vector: %d</dt> 
 
<dt>ena%d: Unable to allocate bus resource: registers</dt> 
<dd> <p>Resource allocation failed when initializing the device. <br/> Driver will not be attached.</p> </dd> 
<dt>ena%d: ENA device init failed (err: %d)</dt> 
<dd> <p>Device initialization failed. <br/> Driver will not be attached.</p> </dd> 
<dt>ena%d: could not activate irq vector: %d</dt> 
<dd> <p>Error occurred when trying to activate interrupt vectors for Admin Queue.</p> </dd> 
<dt>ena%d: failed to register interrupt handler for irq %ju: %d</dt> 
<dd> <p>Error occurred when trying to register Admin Queue interrupt handler.</p> </dd> 
<dt>ena%d: Cannot setup mgmnt queue intr</dt> 
<dd> <p>Error occurred during configuration of the Admin Queue interrupts.</p> </dd> 
<dt>ena%d: Enable MSI-X failed</dt> 
<dd> <p>Configuration of the MSI-X for Admin Queue failed. <br/> There could be lack of resources or interrupts could not have been configured. <br/> Driver will not be attached.</p> </dd> 
<dt>ena%d: VLAN is in use, detach first</dt> 
<dd> <p>VLANs are being used when trying to detach the driver. <br/> VLANs must be detached first and then detach routine have to be called again.</p> </dd> 
<dt>ena%d: Unmapped RX DMA tag associations</dt> 
 
<dt>ena%d: Unmapped TX DMA tag associations</dt> 
<dd> <p>Error occurred when trying to destroy RX/TX DMA tag.</p> </dd> 
<dt>ena%d: Cannot init RSS</dt> 
 
<dt>ena%d: Cannot fill indirect table</dt> 
 
<dt>ena%d: Cannot fill indirect table</dt> 
 
<dt>ena%d: Cannot fill hash function</dt> 
 
<dt>ena%d: Cannot fill hash control</dt> 
 
<dt>ena%d: WARNING: RSS was not properly initialized, it will affect bandwidth</dt> 
<dd> <p>Error occurred during initialization of one of RSS resources. <br/> The device will work with reduced performance because all RX packets will be passed to queue 0 and there will be no hash information.</p> </dd> 
<dt>ena%d: failed to tear down irq: %d</dt> 
 
<dt>ena%d: dev has no parent while releasing res for irq: %d</dt> 
<dd>Release of the interrupts failed.</dd>
</dl> <h3>Additional diagnostic:</h3>
<dl> 
<dt>ena%d: Cannot get attribute for ena device</dt> 
<dd> <p>This message appears when trying to change MTU and driver is unable to get attributes from the device.</p> </dd> 
<dt>ena%d: Invalid MTU setting. new_mtu: %d</dt> 
<dd> <p>Requested MTU value is not supported and will not be set.</p> </dd> 
<dt>ena%d: keep alive watchdog timeout</dt> 
<dd> <p>Device stopped responding and will be reset.</p> </dd> 
<dt>ena%d: Found a Tx that wasn't completed on time, qid %d, index %d.</dt> 
<dd> <p>Packet was pushed to the NIC but not sent within given time limit. <br/> It may be caused by hang of the IO queue.</p> </dd> 
<dt>ena%d: The number of lost tx completion is aboce the threshold (%d &gt; %d). Reset the device</dt> 
<dd> <p>If too many Tx wasn't completed on time the device is going to be reset. <br/> It may be caused by hanged queue or device.</p> </dd> 
<dt>ena%d: trigger reset is on</dt> 
<dd> <p>Device will be reset. <br/> Reset is triggered either by watchdog or if too many TX packets were not completed on time.</p> </dd> 
<dt>ena%d: invalid value recvd</dt> 
<dd> <p>Link status received from the device in the AENQ handler is invalid.</p> </dd> 
<dt>ena%d: Allocation for Tx Queue %u failed</dt> 
 
<dt>ena%d: Allocation for Rx Queue %u failed</dt> 
 
<dt>ena%d: Unable to create Rx DMA map for buffer %d</dt> 
 
<dt>ena%d: Failed to create io TX queue #%d rc: %d</dt> 
 
<dt>ena%d: Failed to get TX queue handlers. TX queue num %d rc: %d</dt> 
 
<dt>ena%d: Failed to create io RX queue[%d] rc: %d</dt> 
 
<dt>ena%d: Failed to get RX queue handlers. RX queue num %d rc: %d</dt> 
 
<dt>ena%d: failed to request irq</dt> 
 
<dt>ena%d: could not allocate irq vector: %d</dt> 
 
<dt>ena%d: failed to register interrupt handler for irq %ju: %d</dt> 
<dd> <p>IO resources initialization failed. <br/> Interface will not be brought up.</p> </dd> 
<dt>ena%d: LRO[%d] Initialization failed!</dt> 
<dd> <p>Initialization of the LRO for the RX ring failed.</p> </dd> 
<dt>ena%d: failed to alloc buffer for rx queue</dt> 
 
<dt>ena%d: failed to add buffer for rx queue %d</dt> 
 
<dt>ena%d: refilled rx queue %d with %d pages only</dt> 
<dd> <p>Allocation of resources used on RX path failed. <br/> If happened during initialization of the IO queue, the interface will not be brought up.</p> </dd> 
<dt>ena%d: ioctl promisc/allmulti</dt> 
<dd> <p>IOCTL request for the device to work in promiscuous/allmulti mode. <br/> See <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) for more details.</p> </dd> 
<dt>ena%d: too many fragments. Last fragment: %d!</dt> 
<dd> <p>Packet with unsupported number of segments was queued for sending to the device. <br/> Packet will be dropped.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>If an issue is identified with the released source code with a supported adapter, please email the specific information related to the issue to &lt;<a href="mailto:mk@semihalf.com">mk@semihalf.com</a>&gt; and &lt;<a href="mailto:mw@semihalf.com">mw@semihalf.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>ena</code> driver was written by Semihalf.</p>
