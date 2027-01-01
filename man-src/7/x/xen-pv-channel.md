---
title: "xen-pv-channel(7)"
name: "xen-pv-channel"
section: "7"
letter: "x"
url: "/docs/linux/man/7-xen-pv-channel/"
description: "xen-pv-channel – Xen PV Channels"
---

<p>xen-pv-channel – Xen PV Channels</p> <h2>DESCRIPTION</h2>
<p>A channel is a low-bandwidth private byte stream similar to a serial link. Typical uses of channels are</p>
<dl> 
<dt>1.</dt> 
<dd>to provide initial configuration information to a VM on boot (example use: CloudStack's cloud-early-config service)</dd> 
<dt>2.</dt> 
<dd>to signal/query an in-guest agent (example use: oVirt's guest agent)</dd>
</dl>
<p>Channels are similar to virtio-serial devices and emulated serial links. Channels are intended to be used in the implementation of libvirt s when running on Xen.</p>
<p>Note: if an application requires a high-bandwidth link then it should use vchan instead.</p> <h3>How to use channels: an example</h3>
<p>Consider a cloud deployment where VMs are cloned from pre-made templates, and customised on first boot by an in-guest agent which sets the IP address, hostname, ssh keys etc. To install the system the cloud administrator would first:</p>
<dl> 
<dt>1.</dt> 
<dd>Install a guest as normal (no channel configuration necessary)</dd> 
<dt>2.</dt> 
<dd>Install the in-guest agent specific to the cloud software. This will prepare the guest to communicate over the channel, and also prepare the guest to be cloned safely (sometimes known as &quot;sysprepping&quot;)</dd> 
<dt>3.</dt> 
<dd>Shutdown the guest</dd> 
<dt>4.</dt> 
<dd>Register the guest as a template with the cloud orchestration software</dd> 
<dt>5.</dt> 
<dd>Install the cloud orchestration agent in dom0</dd>
</dl>
<p>At runtime, when a cloud tenant requests that a VM is created from the template, the sequence of events would be: (assuming a Linux domU)</p>
<dl> 
<dt>1.</dt> 
<dd>A VM is &quot;cloned&quot; from the template</dd> 
<dt>2.</dt> 
<dd>A unique Unix domain socket path in dom0 is allocated (e.g. /my/cloud/software/talk/to/domain/)</dd> 
<dt>3.</dt> 
<dd>Domain configuration is created for the VM, listing the channel name expected by the in-guest agent. In xl syntax this would be: <p>channel = [ &quot;connection=socket, name=org.my.cloud.software.agent.version1, path = /my/cloud/software/talk/to/domain/&quot; ]</p> </dd> 
<dt>4.</dt> 
<dd>The VM is started</dd> 
<dt>5.</dt> 
<dd>In dom0 the cloud orchestration agent connects to the Unix domain socket, writes a handshake message and waits for a reply</dd> 
<dt>6.</dt> 
<dd>Assuming the guest kernel has CONFIG_HVC_XEN_FRONTEND set then the console driver will generate a hotplug event</dd> 
<dt>7.</dt> 
<dd>A udev rule is activated by the hotplug event. <p>The udev rule would look something like:</p> <p>SUBSYSTEM==&quot;xen&quot;, DEVPATH==&quot;/devices/console-[0-9]&quot;, RUN+=&quot;xen-console-setup&quot;</p> <p>where the &quot;xen-console-setup&quot; script would read the channel name and make a symlink in /dev/xen-channel/org.my.cloud.software.agent.version1 pointing to /dev/hvcN. N is the same number as the number in &quot;/devices/console-[0-9]&quot;. In other words, &quot;/devices/console-2&quot; maps to /dev/hvc2.</p> </dd> 
<dt>8.</dt> 
<dd>The in-guest agent uses inotify to see the creation of the /dev/xen-channel symlink and opens the device.</dd> 
<dt>9.</dt> 
<dd>The in-guest agent completes the handshake with the dom0 agent</dd> 
<dt>10.</dt> 
<dd>The dom0 agent transmits the unique VM configuration: hostname, IP address, ssh keys etc etc</dd> 
<dt>11.</dt> 
<dd>The in-guest agent receives the configuration and applies it.</dd>
</dl>
<p>Using channels avoids having to use a temporary disk device or network connection.</p> <h3>Design recommendations and pitfalls</h3>
<p>It's necessary to install channel-specific software (an &quot;agent&quot;) into the guest before you can use a channel. By default a channel will appear as a device which could be mistaken for a serial port or regular console. It is known that some software will proactively seek out serial ports and issue AT commands at them; make sure such software is disabled!</p>
<p>Since channels are identified by names, application authors must ensure their channel names are unique to avoid clashes. We recommend that channel names include parts unique to the application such as a domain names. To assist prevent clashes we recommend authors add their names to our global channel registry at the end of this document.</p> <h3>Limitations</h3>
<p>Hotplug and unplug of channels is not currently implemented.</p> <h3>Channel name registry</h3>
<p>It is important that channel names are globally unique. To help ensure that no-one's name clashes with yours, please add yours to this list.</p>

<pre>    Key:
    N: Name
    C: Contact
    D: Short description of use, possibly including a URL to your software or API
    N: org.xenproject.guest.clipboard.0.1
    C: David Scott &lt;dave.scott@citrix.com&gt;
    D: Share clipboard data via an in-guest agent. See:
       https://wiki.xenproject.org/wiki/Clipboard_sharing_protocol
</pre>
