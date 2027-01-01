---
title: "ipmi(4)"
name: "ipmi"
section: "4"
letter: "i"
url: "/docs/linux/man/4-ipmi/"
description: "ipmi – OpenIPMI compatible IPMI interface driver"
---

<p><code>ipmi</code> – OpenIPMI compatible IPMI interface driver</p> <h2>SYNOPSIS</h2>
<p>device ipmi</p><p>To manually specify I/O attachment in /boot/device.hints: hint.ipmi.0.at="isa" hint.ipmi.0.port="0xCA2" hint.ipmi.0.spacing="8" hint.ipmi.0.mode="KCS"</p><p>To manually specify memory attachment in /boot/device.hints: hint.ipmi.0.at="isa" hint.ipmi.0.maddr="0xf0000000" hint.ipmi.0.spacing="8" hint.ipmi.0.mode="SMIC"</p><p>Meaning of spacing:</p><dl> 
<dt>8</dt> 
<dd>8 bit alignment</dd> 
<dt>16</dt> 
<dd>16 bit alignment</dd> 
<dt>32</dt> 
<dd>32 bit alignment</dd>
</dl><p>If the port and spacing are not specified the interface type default will be used. Only specify either the port for I/O access or maddr for memory access.</p><h2>DESCRIPTION</h2>
<p>The IPMI (Intelligent Platform Management Interface) is a standard for monitoring system hardware by permitting generic code to detect and monitor the sensors in a system. The IPMI standard offers watchdog support, an FRU database, and other support extensions. It is currently being adopted by the makers of many single board and embedded system manufacturers.</p>
<p>The <code>ipmi</code> driver in FreeBSD is heavily adopted from the standard and Linux driver; however, not all features described in the standard are supported.</p>
<p>The <code>ipmi</code> driver implements the power cycling option to <a href="/docs/linux/man/8-shutdown/">shutdown</a>(8) to implement power cycling of the system. The motherboard's BMC must support the chassis device and the optional power cycle subcomand of the chassis control command as described in section 28.3 of the IPMI standard. The length of time the system is off will be at least one second, but may be longer if the power cycle interval has been set (see section 28.9).</p> <h2>IOCTLS</h2>
<p>Sending and receiving messages through the <code>ipmi</code> driver requires the use of <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2). The ioctls are used due to the complexity of data sent to and from the device. The <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) command codes below are defined in <code>&lt;sys/ipmi.h&gt;</code>. The third argument to <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) should be a pointer to the type indicated.</p>
<p>Currently the following ioctls are supported:</p>
<dl> 
<dt><code>IPMICTL_RECEIVE_MSG</code> (<var>struct ipmi_recv</var>)</dt> 
<dd>Receive a message. Possible error values: <dl> 
<dt>[<code>EAGAIN</code>]</dt> 
<dd>No messages are in the process queue.</dd> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An address supplied was invalid.</dd> 
<dt>[<code>EMSGSIZE</code>]</dt> 
<dd>The address could not fit in the message buffer and will remain in the buffer.</dd> </dl> </dd> 
<dt><code>IPMICTL_RECEIVE_MSG_TRUNC</code> (<var>struct ipmi_recv</var>)</dt> 
<dd>Like <code>IPMICTL_RECEIVE_MSG</code> but if the message cannot fit into the buffer, it will truncate the contents instead of leaving the data in the buffer.</dd> 
<dt><code>IPMICTL_SEND_COMMAND</code> (<var>struct ipmi_req</var>)</dt> 
<dd>Send a message to the interface. Possible error values: <dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An address supplied was invalid.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>Buffers could not be allowed for the command, out of memory.</dd> </dl> </dd> 
<dt><code>IPMICTL_SET_MY_ADDRESS_CMD</code> (<var>unsigned int</var>)</dt> 
<dd>Set the slave address for source messages.</dd> 
<dt><code>IPMICTL_GET_MY_ADDRESS_CMD</code> (<var>unsigned int</var>)</dt> 
<dd>Get the slave address for source messages.</dd> 
<dt><code>IPMICTL_SET_MY_LUN_CMD</code> (<var>unsigned int</var>)</dt> 
<dd>Set the slave LUN for source messages.</dd> 
<dt><code>IPMICTL_GET_MY_LUN_CMD</code> (<var>unsigned int</var>)</dt> 
<dd>Get the slave LUN for source messages.</dd>
</dl> <h3>Unimplemented Ioctls</h3>
<dl> 
<dt><code>IPMICTL_REGISTER_FOR_CMD</code> (<var>struct ipmi_cmdspec</var>)</dt> 
<dd>Register to receive a specific command. Possible error values: <dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An supplied address was invalid.</dd> 
<dt>[<code>EBUSY</code>]</dt> 
<dd>The network function/command is already in use.</dd> 
<dt>[<code>ENOMEM</code>]</dt> 
<dd>Could not allocate memory.</dd> </dl> </dd> 
<dt><code>IPMICTL_UNREGISTER_FOR_CMD</code> (<var>struct ipmi_cmdspec</var>)</dt> 
<dd>Unregister to receive a specific command. Possible error values: <dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An address supplied was invalid.</dd> 
<dt>[<code>ENOENT</code>]</dt> 
<dd>The network function/command was not found.</dd> </dl> </dd>
</dl> <h3>Stub Only Ioctl</h3>
<dl> 
<dt><code>IPMICTL_SET_GETS_EVENTS_CMD</code> (<var>int</var>)</dt> 
<dd>Set whether this interface receives events. Possible error values: <dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>An address supplied was invalid.</dd> </dl> </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2), watchdog(4), <a href="/docs/linux/man/8-reboot/">reboot</a>(8), <a href="/docs/linux/man/8-shutdown/">shutdown</a>(8), <a href="/docs/linux/man/8-watchdog/">watchdog</a>(8), watchdogd(8), watchdog(9)</p> <h2>HISTORY</h2>
<p>The <code>ipmi</code> driver first appeared in FreeBSD 6.2.</p> <h2>AUTHORS</h2>
<p>The <code>ipmi</code> driver was written by Doug Ambrisko &lt;<a href="mailto:ambrisko@FreeBSD.org">ambrisko@FreeBSD.org</a>&gt;. This manual page was written by Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Not all features of the MontaVista driver are supported.</p>
<p>Currently, IPMB and BT modes are not implemented.</p>
