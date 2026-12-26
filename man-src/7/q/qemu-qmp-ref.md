---
title: "qemu-qmp-ref(7)"
name: "qemu-qmp-ref"
section: "7"
letter: "q"
url: "/docs/linux/man/7-qemu-qmp-ref/"
description: "qemu-qmp-ref – QEMU QMP Reference Manual"
---

<p>qemu-qmp-ref – QEMU QMP Reference Manual</p> <ul> <li>Introduction</li> <li>QMP errors</li> <li>Common data types</li> <li>Socket data types</li> <li>VM run state</li> <li>Cryptography</li> <li>Background jobs</li> <li>Accelerators</li> <li>Block devices</li>
</ul> <ul> <li>Block core (VM unrelated)</li> <li>Additional block stuff (VM related)</li> <li>Block device exports</li>
</ul>
<ul> <li>Character devices</li> <li>Dump guest memory</li> <li>Net devices</li> <li>eBPF Objects</li> <li>Rocker switch device</li> <li>TPM (trusted platform module) devices</li> <li>Remote desktop</li>
</ul> <ul> <li>Spice</li> <li>VNC</li>
</ul>
<ul> <li>Input</li> <li>User authorization</li> <li>Migration</li> <li>Transactions</li> <li>Tracing</li> <li>Compatibility policy</li> <li>QMP monitor control</li> <li>QMP introspection</li> <li>QEMU Object Model (QOM)</li> <li>Device infrastructure (qdev)</li> <li>Common machine types</li> <li>Machines</li> <li>Record/replay</li> <li>Yank feature</li> <li>Miscellanea</li> <li>Audio</li> <li>ACPI</li> <li>PCI</li> <li>Statistics</li> <li>Virtio devices</li> <li>VFIO devices</li> <li>Cryptography devices</li> <li>CXL devices</li> <li>UEFI Variable Store</li>
</ul><h2>INTRODUCTION</h2>
<p>This manual describes the commands and events supported by the QEMU Monitor Protocol (QMP).</p>
<p>For locating a particular item, please see the QMP Index &lt;&gt;.</p>
<p>The following notation is used in examples:</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; ... text sent by client (commands) ...
&lt;- ... text sent by server (command responses and events) ...
</pre>
<p>Example text is formatted for readability. However, in real protocol usage, its commonly emitted as a single line.</p>
<p>Please refer to the QEMU Machine Protocol Specification &lt;&gt; for the general format of commands, responses, and events.</p> <h2>QMP ERRORS</h2> <dl> 
<dt><b>Enum QapiErrorClass (Since: 1.2)</b></dt> 
<dd>QEMU error classes</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>GenericError</b> -- this is used for errors that don't require a specific error class. This should be the default case for most errors</li> <li><b>CommandNotFound</b> -- the requested command has not been found</li> <li><b>DeviceNotActive</b> -- a device has failed to be become active</li> <li><b>DeviceNotFound</b> -- the requested device has not been found</li> <li><b>KVMMissingCap</b> -- the requested operation can't be fulfilled because a required KVM capability is missing</li>
</ul>
<h2>COMMON DATA TYPES</h2> <dl> 
<dt><b>Enum IoOperationType (Since: 2.1)</b></dt> 
<dd>An enumeration of the I/O operation types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>read</b> -- read operation</li> <li><b>write</b> -- write operation</li>
</ul>
<dl> 
<dt><b>Enum OnOffAuto (Since: 2.2)</b></dt> 
<dd>An enumeration of three options: on, off, and auto</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>auto</b> -- QEMU selects the value between on and off</li> <li><b>on</b> -- Enabled</li> <li><b>off</b> -- Disabled</li>
</ul>
<dl> 
<dt><b>Enum OnOffSplit (Since: 2.6)</b></dt> 
<dd>An enumeration of three values: on, off, and split</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>on</b> -- Enabled</li> <li><b>off</b> -- Disabled</li> <li><b>split</b> -- Mixed</li>
</ul>
<dl> 
<dt><b>Alternate StrOrNull (Since: 2.10)</b></dt> 
<dd>This is a string value or the explicit lack of a string (null pointer in C). Intended for cases when 'optional absent' already has a different meaning.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>s</b> (<b>string</b>) -- the string value</li> <li><b>n</b> (<b>null</b>) -- no string value</li>
</ul>
<dl> 
<dt><b>Enum OffAutoPCIBAR (Since: 2.12)</b></dt> 
<dd>An enumeration of options for specifying a PCI BAR</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- The specified feature is disabled</li> <li><b>auto</b> -- The PCI BAR for the feature is automatically selected</li> <li><b>bar0</b> -- PCI BAR0 is used for the feature</li> <li><b>bar1</b> -- PCI BAR1 is used for the feature</li> <li><b>bar2</b> -- PCI BAR2 is used for the feature</li> <li><b>bar3</b> -- PCI BAR3 is used for the feature</li> <li><b>bar4</b> -- PCI BAR4 is used for the feature</li> <li><b>bar5</b> -- PCI BAR5 is used for the feature</li>
</ul>
<dl> 
<dt><b>Enum PCIELinkSpeed (Since: 4.0)</b></dt> 
<dd>An enumeration of PCIe link speeds in units of GT/s</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>2_5</b> -- 2.5GT/s</li> <li><b>5</b> -- 5.0GT/s</li> <li><b>8</b> -- 8.0GT/s</li> <li><b>16</b> -- 16.0GT/s</li> <li><b>32</b> -- 32.0GT/s (since 9.0)</li> <li><b>64</b> -- 64.0GT/s (since 9.0)</li>
</ul>
<dl> 
<dt><b>Enum PCIELinkWidth (Since: 4.0)</b></dt> 
<dd>An enumeration of PCIe link width</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>1</b> -- x1</li> <li><b>2</b> -- x2</li> <li><b>4</b> -- x4</li> <li><b>8</b> -- x8</li> <li><b>12</b> -- x12</li> <li><b>16</b> -- x16</li> <li><b>32</b> -- x32</li>
</ul>
<dl> 
<dt><b>Enum HostMemPolicy (Since: 2.1)</b></dt> 
<dd>Host memory policy types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>default</b> -- restore default policy, remove any nondefault policy</li> <li><b>preferred</b> -- set the preferred host nodes for allocation</li> <li><b>bind</b> -- a strict policy that restricts memory allocation to the host nodes specified</li> <li><b>interleave</b> -- memory allocations are interleaved across the set of host nodes specified</li>
</ul>
<dl> 
<dt><b>Enum NetFilterDirection (Since: 2.5)</b></dt> 
<dd>Indicates whether a netfilter is attached to a netdev's transmit queue or receive queue or both.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>all</b> -- the filter is attached both to the receive and the transmit queue of the netdev (default).</li> <li><b>rx</b> -- the filter is attached to the receive queue of the netdev, where it will receive packets sent to the netdev.</li> <li><b>tx</b> -- the filter is attached to the transmit queue of the netdev, where it will receive packets sent by the netdev.</li>
</ul>
<dl> 
<dt><b>Enum GrabToggleKeys (Since: 4.0)</b></dt> 
<dd>Key combinations to toggle input-linux between host and guest.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ctrl-ctrl</b> -- left and right control key</li> <li><b>alt-alt</b> -- left and right alt key</li> <li><b>shift-shift</b> -- left and right shift key</li> <li><b>meta-meta</b> -- left and right meta key</li> <li><b>scrolllock</b> -- scroll lock key</li> <li><b>ctrl-scrolllock</b> -- either control key and scroll lock key</li>
</ul>
<dl> 
<dt><b>Object HumanReadableText (Since: 6.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>human-readable-text</b> (<b>string</b>) -- Formatted output intended for humans.</dd>
</dl>
<dl> 
<dt><b>Enum EndianMode (Since: 10.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unspecified</b> -- Endianness not specified</li> <li><b>little</b> -- Little endianness</li> <li><b>big</b> -- Big endianness</li>
</ul>
<h2>SOCKET DATA TYPES</h2> <dl> 
<dt><b>Enum NetworkAddressFamily (Since: 2.1)</b></dt> 
<dd>The network address family</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ipv4</b> -- IPV4 family</li> <li><b>ipv6</b> -- IPV6 family</li> <li><b>unix</b> -- unix socket</li> <li><b>vsock</b> -- vsock family (since 2.8)</li> <li><b>unknown</b> -- otherwise</li>
</ul>
<dl> 
<dt><b>Object InetSocketAddressBase</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>host</b> (<b>string</b>) -- host part of the address</li> <li><b>port</b> (<b>string</b>) -- port part of the address</li>
</ul>
<dl> 
<dt><b>Object InetSocketAddress (Since: 1.3)</b></dt> 
<dd>Captures a socket address or address range in the Internet namespace.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>numeric</b> (<b>boolean</b>, <i>optional</i>) -- true if the host/port are guaranteed to be numeric, false if name resolution should be attempted. Defaults to false. (Since 2.9)</li> <li><b>to</b> (<b>int</b>, <i>optional</i>) -- If present, this is range of possible addresses, with port between <b>port</b> and <b>to</b>.</li> <li><b>ipv4</b> (<b>boolean</b>, <i>optional</i>) -- whether to accept IPv4 addresses, default try both IPv4 and IPv6</li> <li><b>ipv6</b> (<b>boolean</b>, <i>optional</i>) -- whether to accept IPv6 addresses, default try both IPv4 and IPv6</li> <li><b>keep-alive</b> (<b>boolean</b>, <i>optional</i>) -- enable keep-alive when connecting to/listening on this socket. (Since 4.2, not supported for listening sockets until 10.1)</li> <li><b>keep-alive-count</b> (<b>int</b>, <i>optional</i>) -- number of keep-alive packets sent before the connection is closed. Only supported for TCP sockets on systems where TCP_KEEPCNT socket option is defined (this includes Linux, Windows, macOS, FreeBSD, but not OpenBSD). When set to 0, system setting is used. (Since 10.1)</li> <li><b>keep-alive-idle</b> (<b>int</b>, <i>optional</i>) -- time in seconds the connection needs to be idle before sending a keepalive packet. Only supported for TCP sockets on systems where TCP_KEEPIDLE socket option is defined (this includes Linux, Windows, macOS, FreeBSD, but not OpenBSD). When set to 0, system setting is used. (Since 10.1)</li> <li><b>keep-alive-interval</b> (<b>int</b>, <i>optional</i>) -- time in seconds between keep-alive packets. Only supported for TCP sockets on systems where TCP_KEEPINTVL is defined (this includes Linux, Windows, macOS, FreeBSD, but not OpenBSD). When set to 0, system setting is used. (Since 10.1)</li> <li><b>mptcp</b> (<b>boolean</b>, <i>optional</i>) -- enable multi-path TCP. (Since 6.1)</li> <li>The members of <b>InetSocketAddressBase</b>.</li>
</ul>
<dl> 
<dt><b>Object UnixSocketAddress (Since: 1.3)</b></dt> 
<dd>Captures a socket address in the local (&quot;Unix socket&quot;) namespace.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- filesystem path to use</li> <li><b>abstract</b> (<b>boolean</b>, <i>optional</i>) -- if true, this is a Linux abstract socket address. <b>path</b> will be prefixed by a null byte, and optionally padded with null bytes. Defaults to false. (Since 5.1)</li> <li><b>tight</b> (<b>boolean</b>, <i>optional</i>) -- if false, pad an abstract socket address with enough null bytes to make it fill struct sockaddr_un member sun_path. Defaults to true. (Since 5.1)</li>
</ul>
<dl> 
<dt><b>Object VsockSocketAddress (Since: 2.8)</b></dt> 
<dd>Captures a socket address in the vsock namespace.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cid</b> (<b>string</b>) -- unique host identifier</li> <li><b>port</b> (<b>string</b>) -- port</li>
</ul>
<p><b>Note:</b></p> <p>String types are used to allow for possible future hostname or service resolution support.</p><dl> 
<dt><b>Object FdSocketAddress (Since: 1.2)</b></dt> 
<dd>A file descriptor name or number.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>str</b> (<b>string</b>) -- decimal is for file descriptor number, otherwise it's a file descriptor name. Named file descriptors are permitted in monitor commands, in combination with the <b>getfd</b> command. Decimal file descriptors are permitted at startup or other contexts where no monitor context is active.</dd>
</dl>
<dl> 
<dt><b>Object InetSocketAddressWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>InetSocketAddress</b>) -- internet domain socket address</dd>
</dl>
<dl> 
<dt><b>Object UnixSocketAddressWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>UnixSocketAddress</b>) -- UNIX domain socket address</dd>
</dl>
<dl> 
<dt><b>Object VsockSocketAddressWrapper (Since: 2.8)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>VsockSocketAddress</b>) -- VSOCK domain socket address</dd>
</dl>
<dl> 
<dt><b>Object FdSocketAddressWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>FdSocketAddress</b>) -- file descriptor name or number</dd>
</dl>
<dl> 
<dt><b>Object SocketAddressLegacy (Since: 1.3)</b></dt> 
<dd>Captures the address of a socket, which could also be a named file descriptor</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>SocketAddressType</b>) -- Transport type</li> <li>When <b>type</b> is <b>inet</b>: The members of <b>InetSocketAddressWrapper</b>.</li> <li>When <b>type</b> is <b>unix</b>: The members of <b>UnixSocketAddressWrapper</b>.</li> <li>When <b>type</b> is <b>vsock</b>: The members of <b>VsockSocketAddressWrapper</b>.</li> <li>When <b>type</b> is <b>fd</b>: The members of <b>FdSocketAddressWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Enum SocketAddressType (Since: 2.9)</b></dt> 
<dd>Available <b>SocketAddress</b> types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>inet</b> -- Internet address</li> <li><b>unix</b> -- Unix domain socket</li> <li><b>vsock</b> -- VMCI address</li> <li><b>fd</b> -- Socket file descriptor</li>
</ul>
<dl> 
<dt><b>Object SocketAddress (Since: 2.9)</b></dt> 
<dd>Captures the address of a socket, which could also be a socket file descriptor</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>SocketAddressType</b>) -- Transport type</li> <li>When <b>type</b> is <b>inet</b>: The members of <b>InetSocketAddress</b>.</li> <li>When <b>type</b> is <b>unix</b>: The members of <b>UnixSocketAddress</b>.</li> <li>When <b>type</b> is <b>vsock</b>: The members of <b>VsockSocketAddress</b>.</li> <li>When <b>type</b> is <b>fd</b>: The members of <b>FdSocketAddress</b>.</li>
</ul>
<h2>VM RUN STATE</h2> <dl> 
<dt><b>Enum RunState</b></dt> 
<dd>An enumeration of VM run states.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>debug</b> -- QEMU is running on a debugger</li> <li><b>finish-migrate</b> -- guest is paused to finish the migration process</li> <li><b>inmigrate</b> -- guest is paused waiting for an incoming migration. Note that this state does not tell whether the machine will start at the end of the migration. This depends on the command-line -S option and any invocation of <b>stop</b> or <b>cont</b> that has happened since QEMU was started.</li> <li><b>internal-error</b> -- An internal error that prevents further guest execution has occurred</li> <li><b>io-error</b> -- the last IOP has failed and the device is configured to pause on I/O errors</li> <li><b>paused</b> -- guest has been paused via the 'stop' command</li> <li><b>postmigrate</b> -- guest is paused following a successful 'migrate'</li> <li><b>prelaunch</b> -- QEMU was started with -S and guest has not started</li> <li><b>restore-vm</b> -- guest is paused to restore VM state</li> <li><b>running</b> -- guest is actively running</li> <li><b>save-vm</b> -- guest is paused to save the VM state</li> <li><b>shutdown</b> -- guest is shut down (and -no-shutdown is in use)</li> <li><b>suspended</b> -- guest is suspended (ACPI S3)</li> <li><b>watchdog</b> -- the watchdog action is configured to pause and has been triggered</li> <li><b>guest-panicked</b> -- guest has been panicked as a result of guest OS panic</li> <li><b>colo</b> -- guest is paused to save/restore VM state under colo checkpoint, VM can not get into this state unless colo capability is enabled for migration. (since 2.8)</li>
</ul>
<dl> 
<dt><b>Enum ShutdownCause</b></dt> 
<dd>An enumeration of reasons for a shutdown.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- No shutdown request pending</li> <li><b>host-error</b> -- An error prevents further use of guest</li> <li><b>host-qmp-quit</b> -- Reaction to the QMP command <b>quit</b></li> <li><b>host-qmp-system-reset</b> -- Reaction to the QMP command <b>system_reset</b></li> <li><b>host-signal</b> -- Reaction to a signal, such as SIGINT</li> <li><b>host-ui</b> -- Reaction to a UI event, like window close</li> <li><b>guest-shutdown</b> -- Guest shutdown/suspend request, via ACPI or other hardware-specific means</li> <li><b>guest-reset</b> -- Guest reset request, and command line turns that into a shutdown</li> <li><b>guest-panic</b> -- Guest panicked, and command line turns that into a shutdown</li> <li><b>subsystem-reset</b> -- Partial guest reset that does not trigger QMP events and ignores --no-reboot. This is useful for sanitizing hypercalls on s390 that are used during kexec/kdump/boot</li> <li><b>snapshot-load</b> -- A snapshot is being loaded by the record &amp; replay subsystem. This value is used only within QEMU. It doesn't occur in QMP. (since 7.2)</li>
</ul>
<dl> 
<dt><b>Object StatusInfo (Since: 0.14)</b></dt> 
<dd>Information about VM run state</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>running</b> (<b>boolean</b>) -- true if all VCPUs are runnable, false if not runnable</li> <li><b>status</b> (<b>RunState</b>) -- the virtual machine <b>RunState</b></li>
</ul>
<dl> 
<dt><b>Command query-status (Since: 0.14)</b></dt> 
<dd>Query the run status of the VM</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>StatusInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-status&quot; }
&lt;- { &quot;return&quot;: { &quot;running&quot;: true,
                 &quot;status&quot;: &quot;running&quot; } }
</pre>
<dl> 
<dt><b>Event SHUTDOWN (Since: 0.12)</b></dt> 
<dd>Emitted when the virtual machine has shut down, indicating that QEMU is about to exit.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>guest</b> (<b>boolean</b>) -- If true, the shutdown was triggered by a guest request (such as a guest-initiated ACPI shutdown request or other hardware-specific action) rather than a host request (such as sending QEMU a SIGINT). (since 2.10)</li> <li><b>reason</b> (<b>ShutdownCause</b>) -- The <b>ShutdownCause</b> which resulted in the <b>SHUTDOWN</b>. (since 4.0)</li>
</ul>
<p><b>Note:</b></p> <p>If the command-line option <b>-no-shutdown</b> has been specified, QEMU will not exit, and a <b>STOP</b> event will eventually follow the <b>SHUTDOWN</b> event.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;SHUTDOWN&quot;,
     &quot;data&quot;: { &quot;guest&quot;: true, &quot;reason&quot;: &quot;guest-shutdown&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267040730, &quot;microseconds&quot;: 682951 } }
</pre>
<dl> 
<dt><b>Event POWERDOWN (Since: 0.12)</b></dt> 
<dd>Emitted when the virtual machine is powered down through the power control system, such as via ACPI.</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;POWERDOWN&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267040730, &quot;microseconds&quot;: 682951 } }
</pre>
<dl> 
<dt><b>Event RESET (Since: 0.12)</b></dt> 
<dd>Emitted when the virtual machine is reset</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>guest</b> (<b>boolean</b>) -- If true, the reset was triggered by a guest request (such as a guest-initiated ACPI reboot request or other hardware-specific action) rather than a host request (such as the QMP command <b>system_reset</b>). (since 2.10)</li> <li><b>reason</b> (<b>ShutdownCause</b>) -- The <b>ShutdownCause</b> of the <b>RESET</b>. (since 4.0)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;RESET&quot;,
     &quot;data&quot;: { &quot;guest&quot;: false, &quot;reason&quot;: &quot;guest-reset&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267041653, &quot;microseconds&quot;: 9518 } }
</pre>
<dl> 
<dt><b>Event STOP (Since: 0.12)</b></dt> 
<dd>Emitted when the virtual machine is stopped</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;STOP&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267041730, &quot;microseconds&quot;: 281295 } }
</pre>
<dl> 
<dt><b>Event RESUME (Since: 0.12)</b></dt> 
<dd>Emitted when the virtual machine resumes execution</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;RESUME&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1271770767, &quot;microseconds&quot;: 582542 } }
</pre>
<dl> 
<dt><b>Event SUSPEND (Since: 1.1)</b></dt> 
<dd>Emitted when guest enters a hardware suspension state, for example, S3 state, which is sometimes called standby state</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;SUSPEND&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1344456160, &quot;microseconds&quot;: 309119 } }
</pre>
<dl> 
<dt><b>Event SUSPEND_DISK (Since: 1.2)</b></dt> 
<dd>Emitted when guest enters a hardware suspension state with data saved on disk, for example, S4 state, which is sometimes called hibernate state <p><b>Note:</b></p> </dd>
</dl> <p>QEMU shuts down (similar to event <b>SHUTDOWN</b>) when entering this state.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;SUSPEND_DISK&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1344456160, &quot;microseconds&quot;: 309119 } }
</pre>
<dl> 
<dt><b>Event WAKEUP (Since: 1.1)</b></dt> 
<dd>Emitted when the guest has woken up from suspend state and is running</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;WAKEUP&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1344522075, &quot;microseconds&quot;: 745528 } }
</pre>
<dl> 
<dt><b>Event WATCHDOG (Since: 0.13)</b></dt> 
<dd>Emitted when the watchdog device's timer is expired</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>action</b> (<b>WatchdogAction</b>) -- action that has been taken</dd>
</dl>
<p><b>Note:</b></p> <p>If action is &quot;reset&quot;, &quot;shutdown&quot;, or &quot;pause&quot; the <b>WATCHDOG</b> event is followed respectively by the <b>RESET</b>, <b>SHUTDOWN</b>, or <b>STOP</b> events.</p><p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;WATCHDOG&quot;,
     &quot;data&quot;: { &quot;action&quot;: &quot;reset&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267061043, &quot;microseconds&quot;: 959568 } }
</pre>
<dl> 
<dt><b>Enum WatchdogAction (Since: 2.1)</b></dt> 
<dd>An enumeration of the actions taken when the watchdog device's timer is expired</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>reset</b> -- system resets</li> <li><b>shutdown</b> -- system shutdown, note that it is similar to <b>powerdown</b>, which tries to set to system status and notify guest</li> <li><b>poweroff</b> -- system poweroff, the emulator program exits</li> <li><b>pause</b> -- system pauses, similar to <b>stop</b></li> <li><b>debug</b> -- system enters debug state</li> <li><b>none</b> -- nothing is done</li> <li><b>inject-nmi</b> -- a non-maskable interrupt is injected into the first VCPU (all VCPUS on x86) (since 2.4)</li>
</ul>
<dl> 
<dt><b>Enum RebootAction (Since: 6.0)</b></dt> 
<dd>Possible QEMU actions upon guest reboot</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>reset</b> -- Reset the VM</li> <li><b>shutdown</b> -- Shutdown the VM and exit, according to the shutdown action</li>
</ul>
<dl> 
<dt><b>Enum ShutdownAction (Since: 6.0)</b></dt> 
<dd>Possible QEMU actions upon guest shutdown</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>poweroff</b> -- Shutdown the VM and exit</li> <li><b>pause</b> -- pause the VM</li>
</ul>
<dl> 
<dt><b>Enum PanicAction (Since: 6.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Continue VM execution</li> <li><b>pause</b> -- Pause the VM</li> <li><b>shutdown</b> -- Shutdown the VM and exit, according to the shutdown action</li> <li><b>exit-failure</b> -- Shutdown the VM and exit with nonzero status (since 7.1)</li>
</ul>
<dl> 
<dt><b>Command watchdog-set-action (Since: 2.11)</b></dt> 
<dd>Set watchdog action.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>action</b> (<b>WatchdogAction</b>) -- <b>WatchdogAction</b> action taken when watchdog timer expires.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;watchdog-set-action&quot;,
     &quot;arguments&quot;: { &quot;action&quot;: &quot;inject-nmi&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command set-action (Since: 6.0)</b></dt> 
<dd>Set the actions that will be taken by the emulator in response to guest events.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>reboot</b> (<b>RebootAction</b>, <i>optional</i>) -- <b>RebootAction</b> action taken on guest reboot.</li> <li><b>shutdown</b> (<b>ShutdownAction</b>, <i>optional</i>) -- <b>ShutdownAction</b> action taken on guest shutdown.</li> <li><b>panic</b> (<b>PanicAction</b>, <i>optional</i>) -- <b>PanicAction</b> action taken on guest panic.</li> <li><b>watchdog</b> (<b>WatchdogAction</b>, <i>optional</i>) -- <b>WatchdogAction</b> action taken when watchdog timer expires.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;set-action&quot;,
     &quot;arguments&quot;: { &quot;reboot&quot;: &quot;shutdown&quot;,
                    &quot;shutdown&quot; : &quot;pause&quot;,
                    &quot;panic&quot;: &quot;pause&quot;,
                    &quot;watchdog&quot;: &quot;inject-nmi&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event GUEST_PANICKED (Since: 1.5)</b></dt> 
<dd>Emitted when guest OS panic is detected</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>action</b> (<b>GuestPanicAction</b>) -- action that has been taken, currently always &quot;pause&quot;</li> <li><b>info</b> (<b>GuestPanicInformation</b>, <i>optional</i>) -- information about a panic (since 2.9)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;GUEST_PANICKED&quot;,
     &quot;data&quot;: { &quot;action&quot;: &quot;pause&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1648245231, &quot;microseconds&quot;: 900001 } }
</pre>
<dl> 
<dt><b>Event GUEST_CRASHLOADED (Since: 5.0)</b></dt> 
<dd>Emitted when guest OS crash loaded is detected</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>action</b> (<b>GuestPanicAction</b>) -- action that has been taken, currently always &quot;run&quot;</li> <li><b>info</b> (<b>GuestPanicInformation</b>, <i>optional</i>) -- information about a panic</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;GUEST_CRASHLOADED&quot;,
     &quot;data&quot;: { &quot;action&quot;: &quot;run&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1648245259, &quot;microseconds&quot;: 893771 } }
</pre>
<dl> 
<dt><b>Event GUEST_PVSHUTDOWN (Since: 9.1)</b></dt> 
<dd>Emitted when guest submits a shutdown request via pvpanic interface</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;GUEST_PVSHUTDOWN&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1648245259, &quot;microseconds&quot;: 893771 } }
</pre>
<dl> 
<dt><b>Enum GuestPanicAction (Since: 2.1)</b></dt> 
<dd>An enumeration of the actions taken when guest OS panic is detected</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>pause</b> -- system pauses</li> <li><b>poweroff</b> -- system powers off (since 2.8)</li> <li><b>run</b> -- system continues to run (since 5.0)</li>
</ul>
<dl> 
<dt><b>Enum GuestPanicInformationType (Since: 2.9)</b></dt> 
<dd>An enumeration of the guest panic information types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>hyper-v</b> -- hyper-v guest panic information type</li> <li><b>s390</b> -- s390 guest panic information type (Since: 2.12)</li> <li><b>tdx</b> -- tdx guest panic information type (Since: 10.1)</li> <li><b>sev</b> -- AMD SEV-ES guest termination information type (Since: 11.0)</li>
</ul>
<dl> 
<dt><b>Object GuestPanicInformation (Since: 2.9)</b></dt> 
<dd>Information about a guest panic</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>GuestPanicInformationType</b>) -- Crash type that defines the hypervisor specific information</li> <li>When <b>type</b> is <b>hyper-v</b>: The members of <b>GuestPanicInformationHyperV</b>.</li> <li>When <b>type</b> is <b>s390</b>: The members of <b>GuestPanicInformationS390</b>.</li> <li>When <b>type</b> is <b>tdx</b>: The members of <b>GuestPanicInformationTdx</b>.</li> <li>When <b>type</b> is <b>sev</b>: The members of <b>GuestPanicInformationSev</b>.</li>
</ul>
<dl> 
<dt><b>Object GuestPanicInformationHyperV (Since: 2.9)</b></dt> 
<dd>Hyper-V specific guest panic information (HV crash MSRs)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>arg1</b> (<b>int</b>) -- for Windows, <b>STOP</b> code for the guest crash. For Linux, an error code.</li> <li><b>arg2</b> (<b>int</b>) -- for Windows, first argument of the <b>STOP</b>. For Linux, the guest OS ID, which has the kernel version in bits 16-47 and 0x8100 in bits 48-63.</li> <li><b>arg3</b> (<b>int</b>) -- for Windows, second argument of the <b>STOP</b>. For Linux, the program counter of the guest.</li> <li><b>arg4</b> (<b>int</b>) -- for Windows, third argument of the <b>STOP</b>. For Linux, the RAX register (x86) or the stack pointer (aarch64) of the guest.</li> <li><b>arg5</b> (<b>int</b>) -- for Windows, fourth argument of the <b>STOP</b>. For x86 Linux, the stack pointer of the guest.</li>
</ul>
<dl> 
<dt><b>Enum S390CrashReason (Since: 2.12)</b></dt> 
<dd>Reason why the CPU is in a crashed state.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unknown</b> -- no crash reason was set</li> <li><b>disabled-wait</b> -- the CPU has entered a disabled wait state</li> <li><b>extint-loop</b> -- clock comparator or cpu timer interrupt with new PSW enabled for external interrupts</li> <li><b>pgmint-loop</b> -- program interrupt with BAD new PSW</li> <li><b>opint-loop</b> -- operation exception interrupt with invalid code at the program interrupt new PSW</li>
</ul>
<dl> 
<dt><b>Object GuestPanicInformationS390 (Since: 2.12)</b></dt> 
<dd>S390 specific guest panic information (PSW)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>core</b> (<b>int</b>) -- core id of the CPU that crashed</li> <li><b>psw-mask</b> (<b>int</b>) -- control fields of guest PSW</li> <li><b>psw-addr</b> (<b>int</b>) -- guest instruction address</li> <li><b>reason</b> (<b>S390CrashReason</b>) -- guest crash reason</li>
</ul>
<dl> 
<dt><b>Object GuestPanicInformationTdx (Since: 10.1)</b></dt> 
<dd>TDX Guest panic information specific to TDX, as specified in the &quot;Guest-Hypervisor Communication Interface (GHCI) Specification&quot;, section TDG.VP.VMCALL&lt;ReportFatalError&gt;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>error-code</b> (<b>int</b>) -- TD-specific error code</li> <li><b>message</b> (<b>string</b>) -- Human-readable error message provided by the guest. Not to be trusted.</li> <li><b>gpa</b> (<b>int</b>, <i>optional</i>) -- guest-physical address of a page that contains more verbose error information, as zero-terminated string. Present when the &quot;GPA valid&quot; bit (bit 63) is set in <b>error-code</b>.</li>
</ul>
<dl> 
<dt><b>Object GuestPanicInformationSev (Since: 11.0)</b></dt> 
<dd>Information for AMD SEV-specific termination request (GHCB MSR contents)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>set</b> (<b>int</b>) -- The reason code set provided by the guest</li> <li><b>code</b> (<b>int</b>) -- The reason code provided by the guest</li>
</ul>
<dl> 
<dt><b>Event MEMORY_FAILURE (Since: 5.2)</b></dt> 
<dd>Emitted when a memory failure occurs on host side.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>recipient</b> (<b>MemoryFailureRecipient</b>) -- recipient is defined as <b>MemoryFailureRecipient</b>.</li> <li><b>action</b> (<b>MemoryFailureAction</b>) -- action that has been taken.</li> <li><b>flags</b> (<b>MemoryFailureFlags</b>) -- flags for <b>MemoryFailureAction</b>.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;MEMORY_FAILURE&quot;,
     &quot;data&quot;: { &quot;recipient&quot;: &quot;hypervisor&quot;,
               &quot;action&quot;: &quot;fatal&quot;,
               &quot;flags&quot;: { &quot;action-required&quot;: false,
                          &quot;recursive&quot;: false } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267061043, &quot;microseconds&quot;: 959568 } }
</pre>
<dl> 
<dt><b>Enum MemoryFailureRecipient (Since: 5.2)</b></dt> 
<dd>Hardware memory failure occurs, handled by recipient.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>hypervisor</b> -- memory failure at QEMU process address space. (none guest memory, but used by QEMU itself).</li> <li><b>guest</b> -- memory failure at guest memory,</li>
</ul>
<dl> 
<dt><b>Enum MemoryFailureAction (Since: 5.2)</b></dt> 
<dd>Actions taken by QEMU in response to a hardware memory failure.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ignore</b> -- the memory failure could be ignored. This will only be the case for action-optional failures.</li> <li><b>inject</b> -- memory failure occurred in guest memory, the guest enabled MCE handling mechanism, and QEMU could inject the MCE into the guest successfully.</li> <li><b>fatal</b> -- the failure is unrecoverable. This occurs for action-required failures if the recipient is the hypervisor; QEMU will exit.</li> <li><b>reset</b> -- the failure is unrecoverable but confined to the guest. This occurs if the recipient is a guest guest which is not ready to handle memory failures.</li>
</ul>
<dl> 
<dt><b>Object MemoryFailureFlags (Since: 5.2)</b></dt> 
<dd>Additional information on memory failures.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>action-required</b> (<b>boolean</b>) -- whether a memory failure event is action-required or action-optional (e.g. a failure during memory scrub).</li> <li><b>recursive</b> (<b>boolean</b>) -- whether the failure occurred while the previous failure was still in progress.</li>
</ul>
<dl> 
<dt><b>Enum NotifyVmexitOption (Since: 7.2)</b></dt> 
<dd>An enumeration of the options specified when enabling notify VM exit</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>run</b> -- enable the feature, do nothing and continue if the notify VM exit happens.</li> <li><b>internal-error</b> -- enable the feature, raise a internal error if the notify VM exit happens.</li> <li><b>disable</b> -- disable the feature.</li>
</ul>
<h2>CRYPTOGRAPHY</h2> <dl> 
<dt><b>Enum QCryptoTLSCredsEndpoint (Since: 2.5)</b></dt> 
<dd>The type of network endpoint that will be using the credentials. Most types of credential require different setup / structures depending on whether they will be used in a server versus a client.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>client</b> -- the network endpoint is acting as the client</li> <li><b>server</b> -- the network endpoint is acting as the server</li>
</ul>
<dl> 
<dt><b>Enum QCryptoSecretFormat (Since: 2.6)</b></dt> 
<dd>The data format that the secret is provided in</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>raw</b> -- raw bytes. When encoded in JSON only valid UTF-8 sequences can be used</li> <li><b>base64</b> -- arbitrary base64 encoded binary data</li>
</ul>
<dl> 
<dt><b>Enum QCryptoHashAlgo (Since: 2.6)</b></dt> 
<dd>The supported algorithms for computing content digests</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>md5</b> -- MD5. Should not be used in any new code, legacy compat only</li> <li><b>sha1</b> -- SHA-1. Should not be used in any new code, legacy compat only</li> <li><b>sha224</b> -- SHA-224. (since 2.7)</li> <li><b>sha256</b> -- SHA-256. Current recommended strong hash.</li> <li><b>sha384</b> -- SHA-384. (since 2.7)</li> <li><b>sha512</b> -- SHA-512. (since 2.7)</li> <li><b>ripemd160</b> -- RIPEMD-160. (since 2.7)</li> <li><b>sm3</b> -- SM3. (since 9.2.0)</li>
</ul>
<dl> 
<dt><b>Enum QCryptoCipherAlgo (Since: 2.6)</b></dt> 
<dd>The supported algorithms for content encryption ciphers</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>aes-128</b> -- AES with 128 bit / 16 byte keys</li> <li><b>aes-192</b> -- AES with 192 bit / 24 byte keys</li> <li><b>aes-256</b> -- AES with 256 bit / 32 byte keys</li> <li><b>des</b> -- DES with 56 bit / 8 byte keys. Do not use except in VNC. (since 6.1)</li> <li><b>3des</b> -- 3DES(EDE) with 192 bit / 24 byte keys (since 2.9)</li> <li><b>cast5-128</b> -- Cast5 with 128 bit / 16 byte keys</li> <li><b>serpent-128</b> -- Serpent with 128 bit / 16 byte keys</li> <li><b>serpent-192</b> -- Serpent with 192 bit / 24 byte keys</li> <li><b>serpent-256</b> -- Serpent with 256 bit / 32 byte keys</li> <li><b>twofish-128</b> -- Twofish with 128 bit / 16 byte keys</li> <li><b>twofish-192</b> -- Twofish with 192 bit / 24 byte keys</li> <li><b>twofish-256</b> -- Twofish with 256 bit / 32 byte keys</li> <li><b>sm4</b> -- SM4 with 128 bit / 16 byte keys (since 9.0)</li>
</ul>
<dl> 
<dt><b>Enum QCryptoCipherMode (Since: 2.6)</b></dt> 
<dd>The supported modes for content encryption ciphers</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ecb</b> -- Electronic Code Book</li> <li><b>cbc</b> -- Cipher Block Chaining</li> <li><b>xts</b> -- XEX with tweaked code book and ciphertext stealing</li> <li><b>ctr</b> -- Counter (Since 2.8)</li>
</ul>
<dl> 
<dt><b>Enum QCryptoIVGenAlgo (Since: 2.6)</b></dt> 
<dd>The supported algorithms for generating initialization vectors for full disk encryption. The 'plain' generator should not be used for disks with sector numbers larger than 2^32, except where compatibility with pre-existing Linux dm-crypt volumes is required.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>plain</b> -- 64-bit sector number truncated to 32-bits</li> <li><b>plain64</b> -- 64-bit sector number</li> <li><b>essiv</b> -- 64-bit sector number encrypted with a hash of the encryption key</li>
</ul>
<dl> 
<dt><b>Enum QCryptoBlockFormat (Since: 2.6)</b></dt> 
<dd>The supported full disk encryption formats</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>qcow</b> -- QCow/QCow2 built-in AES-CBC encryption. Use only for liberating data from old images.</li> <li><b>luks</b> -- LUKS encryption format. Recommended for new images</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockOptionsBase (Since: 2.6)</b></dt> 
<dd>The common options that apply to all full disk encryption formats</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>format</b> (<b>QCryptoBlockFormat</b>) -- the encryption format</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockOptionsQCow (Since: 2.6)</b></dt> 
<dd>The options that apply to QCow/QCow2 AES-CBC encryption format</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- the ID of a QCryptoSecret object providing the decryption key. Mandatory except when probing image for metadata only.</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockOptionsLUKS (Since: 2.6)</b></dt> 
<dd>The options that apply to LUKS encryption format</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- the ID of a QCryptoSecret object providing the decryption key. Mandatory except when probing image for metadata only.</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockCreateOptionsLUKS (Since: 2.6)</b></dt> 
<dd>The options that apply to LUKS encryption format initialization</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cipher-alg</b> (<b>QCryptoCipherAlgo</b>, <i>optional</i>) -- the cipher algorithm for data encryption. Currently defaults to 'aes-256'.</li> <li><b>cipher-mode</b> (<b>QCryptoCipherMode</b>, <i>optional</i>) -- the cipher mode for data encryption. Currently defaults to 'xts'</li> <li><b>ivgen-alg</b> (<b>QCryptoIVGenAlgo</b>, <i>optional</i>) -- the initialization vector generator. Currently defaults to 'plain64'</li> <li><b>ivgen-hash-alg</b> (<b>QCryptoHashAlgo</b>, <i>optional</i>) -- the initialization vector generator hash. Currently defaults to 'sha256'</li> <li><b>hash-alg</b> (<b>QCryptoHashAlgo</b>, <i>optional</i>) -- the master key hash algorithm. Currently defaults to 'sha256'</li> <li><b>iter-time</b> (<b>int</b>, <i>optional</i>) -- number of milliseconds to spend in PBKDF passphrase processing. Currently defaults to 2000. (since 2.8)</li> <li>The members of <b>QCryptoBlockOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockOpenOptions (Since: 2.6)</b></dt> 
<dd>The options that are available for all encryption formats when opening an existing volume</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockOptionsBase</b>.</li> <li>When <b>format</b> is <b>qcow</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockCreateOptions (Since: 2.6)</b></dt> 
<dd>The options that are available for all encryption formats when initializing a new volume</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockOptionsBase</b>.</li> <li>When <b>format</b> is <b>qcow</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockCreateOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockInfoBase (Since: 2.7)</b></dt> 
<dd>The common information that applies to all full disk encryption formats</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>format</b> (<b>QCryptoBlockFormat</b>) -- the encryption format</dd>
</dl>
<dl> 
<dt><b>Object QCryptoBlockInfoLUKSSlot (Since: 2.7)</b></dt> 
<dd>Information about the LUKS block encryption key slot options</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>active</b> (<b>boolean</b>) -- whether the key slot is currently in use</li> <li><b>key-offset</b> (<b>int</b>) -- offset to the key material in bytes</li> <li><b>iters</b> (<b>int</b>, <i>optional</i>) -- number of PBKDF2 iterations for key material</li> <li><b>stripes</b> (<b>int</b>, <i>optional</i>) -- number of stripes for splitting key material</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockInfoLUKS (Since: 2.7)</b></dt> 
<dd>Information about the LUKS block encryption options</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cipher-alg</b> (<b>QCryptoCipherAlgo</b>) -- the cipher algorithm for data encryption</li> <li><b>cipher-mode</b> (<b>QCryptoCipherMode</b>) -- the cipher mode for data encryption</li> <li><b>ivgen-alg</b> (<b>QCryptoIVGenAlgo</b>) -- the initialization vector generator</li> <li><b>ivgen-hash-alg</b> (<b>QCryptoHashAlgo</b>, <i>optional</i>) -- the initialization vector generator hash</li> <li><b>hash-alg</b> (<b>QCryptoHashAlgo</b>) -- the master key hash algorithm</li> <li><b>detached-header</b> (<b>boolean</b>) -- whether the LUKS header is detached (Since 9.0)</li> <li><b>payload-offset</b> (<b>int</b>) -- offset to the payload data in bytes</li> <li><b>master-key-iters</b> (<b>int</b>) -- number of PBKDF2 iterations for key material</li> <li><b>uuid</b> (<b>string</b>) -- unique identifier for the volume</li> <li><b>slots</b> (<b>[</b><b>QCryptoBlockInfoLUKSSlot</b><b>]</b>) -- information about each key slot</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockInfo (Since: 2.7)</b></dt> 
<dd>Information about the block encryption options</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockInfoBase</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockInfoLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Enum QCryptoBlockLUKSKeyslotState (Since: 5.1)</b></dt> 
<dd>Defines state of keyslots that are affected by the update</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>active</b> -- The slots contain the given password and marked as active</li> <li><b>inactive</b> -- The slots are erased (contain garbage) and marked as inactive</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockAmendOptionsLUKS (Since: 5.1)</b></dt> 
<dd>This struct defines the update parameters that activate/de-activate set of keyslots</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>state</b> (<b>QCryptoBlockLUKSKeyslotState</b>) -- the desired state of the keyslots</li> <li><b>new-secret</b> (<b>string</b>, <i>optional</i>) -- The ID of a QCryptoSecret object providing the password to be written into added active keyslots</li> <li><b>old-secret</b> (<b>string</b>, <i>optional</i>) -- Optional (for deactivation only). If given will deactivate all keyslots that match password located in QCryptoSecret with this ID</li> <li><b>iter-time</b> (<b>int</b>, <i>optional</i>) -- Optional (for activation only). Number of milliseconds to spend in PBKDF passphrase processing for the newly activated keyslot. Currently defaults to 2000.</li> <li><b>keyslot</b> (<b>int</b>, <i>optional</i>) -- <p>Optional. ID of the keyslot to activate/deactivate. For keyslot activation, keyslot should not be active already (this is unsafe to update an active keyslot), but possible if 'force' parameter is given. If keyslot is not given, first free keyslot will be written.</p> <p>For keyslot deactivation, this parameter specifies the exact keyslot to deactivate</p>  </li> <li><b>secret</b> (<b>string</b>, <i>optional</i>) -- Optional. The ID of a QCryptoSecret object providing the password to use to retrieve current master key. Defaults to the same secret that was used to open the image</li>
</ul>
<dl> 
<dt><b>Object QCryptoBlockAmendOptions (Since: 5.1)</b></dt> 
<dd>The options that are available for all encryption formats when amending encryption settings</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>QCryptoBlockOptionsBase</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockAmendOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object SecretCommonProperties (Since: 2.6)</b></dt> 
<dd>Properties for objects of classes derived from secret-common.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>QCryptoSecretFormat</b>, <i>optional</i>) -- the data format that the secret is provided in (default: raw)</li> <li><b>keyid</b> (<b>string</b>, <i>optional</i>) -- the name of another secret that should be used to decrypt the provided data. If not present, the data is assumed to be unencrypted.</li> <li><b>iv</b> (<b>string</b>, <i>optional</i>) -- the random initialization vector used for encryption of this particular secret. Should be a base64 encrypted string of the 16-byte IV. Mandatory if <b>keyid</b> is given. Ignored if <b>keyid</b> is absent.</li>
</ul>
<dl> 
<dt><b>Object SecretProperties (Since: 2.6)</b></dt> 
<dd>Properties for secret objects. <p>Either <b>data</b> or <b>file</b> must be provided, but not both.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>data</b> (<b>string</b>, <i>optional</i>) -- the associated with the secret from</li> <li><b>file</b> (<b>string</b>, <i>optional</i>) -- the filename to load the data associated with the secret from</li> <li>The members of <b>SecretCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object SecretKeyringProperties (Since: 5.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SECRET_KEYRING</b> <p>Properties for secret_keyring objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>serial</b> (<b>int</b>) -- serial number that identifies a key to get from the kernel</li> <li>The members of <b>SecretCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object TlsCredsProperties (Since: 2.5)</b></dt> 
<dd>Properties for objects of classes derived from tls-creds.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>verify-peer</b> (<b>boolean</b>, <i>optional</i>) -- if true the peer credentials will be verified once the handshake is completed. This is a no-op for anonymous credentials. (default: true)</li> <li><b>dir</b> (<b>string</b>, <i>optional</i>) -- the path of the directory that contains the credential files</li> <li><b>endpoint</b> (<b>QCryptoTLSCredsEndpoint</b>, <i>optional</i>) -- whether the QEMU network backend that uses the credentials will be acting as a client or as a server (default: client)</li> <li><b>priority</b> (<b>string</b>, <i>optional</i>) -- a gnutls priority string as described at &lt;https://gnutls.org/manual/html_node/Priority-Strings.html&gt;</li>
</ul>
<dl> 
<dt><b>Object TlsCredsAnonProperties (Since: 2.5)</b></dt> 
<dd>Properties for tls-creds-anon objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>TlsCredsProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object TlsCredsPskProperties (Since: 3.0)</b></dt> 
<dd>Properties for tls-creds-psk objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>username</b> (<b>string</b>, <i>optional</i>) -- the username which will be sent to the server. For clients only. If absent, &quot;qemu&quot; is sent and the property will read back as an empty string.</li> <li>The members of <b>TlsCredsProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object TlsCredsX509Properties (Since: 2.5)</b></dt> 
<dd>Properties for tls-creds-x509 objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sanity-check</b> (<b>boolean</b>, <i>optional</i>) -- if true, perform some sanity checks before using the credentials (default: true)</li> <li><b>passwordid</b> (<b>string</b>, <i>optional</i>) -- For the server-key.pem and client-key.pem files which contain sensitive private keys, it is possible to use an encrypted version by providing the <b>passwordid</b> parameter. This provides the ID of a previously created secret object containing the password for decryption.</li> <li>The members of <b>TlsCredsProperties</b>.</li>
</ul>
<dl> 
<dt><b>Enum QCryptoAkCipherAlgo (Since: 7.1)</b></dt> 
<dd>The supported algorithms for asymmetric encryption ciphers</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>rsa</b> -- RSA algorithm</dd>
</dl>
<dl> 
<dt><b>Enum QCryptoAkCipherKeyType (Since: 7.1)</b></dt> 
<dd>The type of asymmetric keys.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>public</b> -- public key</li> <li><b>private</b> -- private key</li>
</ul>
<dl> 
<dt><b>Enum QCryptoRSAPaddingAlgo (Since: 7.1)</b></dt> 
<dd>The padding algorithm for RSA.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>raw</b> -- no padding used</li> <li><b>pkcs1</b> -- pkcs1#v1.5</li>
</ul>
<dl> 
<dt><b>Object QCryptoAkCipherOptionsRSA (Since: 7.1)</b></dt> 
<dd>Specific parameters for RSA algorithm.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>hash-alg</b> (<b>QCryptoHashAlgo</b>) -- <b>QCryptoHashAlgo</b></li> <li><b>padding-alg</b> (<b>QCryptoRSAPaddingAlgo</b>) -- <b>QCryptoRSAPaddingAlgo</b></li>
</ul>
<dl> 
<dt><b>Object QCryptoAkCipherOptions (Since: 7.1)</b></dt> 
<dd>The options that are available for all asymmetric key algorithms when creating a new QCryptoAkCipher.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>alg</b> (<b>QCryptoAkCipherAlgo</b>) -- encryption cipher algorithm</li> <li>When <b>alg</b> is <b>rsa</b>: The members of <b>QCryptoAkCipherOptionsRSA</b>.</li>
</ul>
<h2>BACKGROUND JOBS</h2> <dl> 
<dt><b>Enum JobType (Since: 1.7)</b></dt> 
<dd>Type of a background job.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>commit</b> -- block commit job type, see <b>block-commit</b></li> <li><b>stream</b> -- block stream job type, see <b>block-stream</b></li> <li><b>mirror</b> -- drive mirror job type, see <b>drive-mirror</b></li> <li><b>backup</b> -- drive backup job type, see <b>drive-backup</b></li> <li><b>create</b> -- image creation job type, see <b>blockdev-create</b> (since 3.0)</li> <li><b>amend</b> -- image options amend job type, see <b>x-blockdev-amend</b> (since 5.1)</li> <li><b>snapshot-load</b> -- snapshot load job type, see <b>snapshot-load</b> (since 6.0)</li> <li><b>snapshot-save</b> -- snapshot save job type, see <b>snapshot-save</b> (since 6.0)</li> <li><b>snapshot-delete</b> -- snapshot delete job type, see <b>snapshot-delete</b> (since 6.0)</li>
</ul>
<dl> 
<dt><b>Enum JobStatus (Since: 2.12)</b></dt> 
<dd>Indicates the present state of a given job in its lifetime.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>undefined</b> -- Erroneous, default state. Should not ever be visible.</li> <li><b>created</b> -- The job has been created, but not yet started.</li> <li><b>running</b> -- The job is currently running.</li> <li><b>paused</b> -- The job is running, but paused. The pause may be requested by either the QMP user or by internal processes.</li> <li><b>ready</b> -- The job is running, but is ready for the user to signal completion. This is used for long-running jobs like mirror that are designed to run indefinitely.</li> <li><b>standby</b> -- The job is ready, but paused. This is nearly identical to <b>paused</b>. The job may return to <b>ready</b> or otherwise be canceled.</li> <li><b>waiting</b> -- The job is waiting for other jobs in the transaction to converge to the waiting state. This status will likely not be visible for the last job in a transaction.</li> <li><b>pending</b> -- The job has finished its work, but has finalization steps that it needs to make prior to completing. These changes will require manual intervention via <b>job-finalize</b> if auto-finalize was set to false. These pending changes may still fail.</li> <li><b>aborting</b> -- The job is in the process of being aborted, and will finish with an error. The job will afterwards report that it is <b>concluded</b>. This status may not be visible to the management process.</li> <li><b>concluded</b> -- The job has finished all work. If auto-dismiss was set to false, the job will remain in this state until it is dismissed via <b>job-dismiss</b>.</li> <li><b>null</b> -- The job is in the process of being dismantled. This state should not ever be visible externally.</li>
</ul>
<dl> 
<dt><b>Enum JobVerb (Since: 2.12)</b></dt> 
<dd>Represents command verbs that can be applied to a job.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cancel</b> -- see <b>job-cancel</b></li> <li><b>pause</b> -- see <b>job-pause</b></li> <li><b>resume</b> -- see <b>job-resume</b></li> <li><b>set-speed</b> -- see <b>block-job-set-speed</b></li> <li><b>complete</b> -- see <b>job-complete</b></li> <li><b>dismiss</b> -- see <b>job-dismiss</b></li> <li><b>finalize</b> -- see <b>job-finalize</b></li> <li><b>change</b> -- see <b>block-job-change</b> (since 8.2)</li>
</ul>
<dl> 
<dt><b>Event JOB_STATUS_CHANGE (Since: 3.0)</b></dt> 
<dd>Emitted when a job transitions to a different status.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The job identifier</li> <li><b>status</b> (<b>JobStatus</b>) -- The new job status</li>
</ul>
<dl> 
<dt><b>Command job-pause (Since: 3.0)</b></dt> 
<dd>Pause an active job. <p>This command returns immediately after marking the active job for pausing. Pausing an already paused job is an error.</p> <p>The job will pause as soon as possible, which means transitioning into the PAUSED state if it was RUNNING, or into STANDBY if it was READY. The corresponding <b>JOB_STATUS_CHANGE</b> event will be emitted.</p> <p>Cancelling a paused job automatically resumes it.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-resume (Since: 3.0)</b></dt> 
<dd>Resume a paused job. <p>This command returns immediately after resuming a paused job. Resuming an already running job is an error.</p> <p>This command also clears the error status for block-jobs (stream, commit, mirror, backup).</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-cancel (Since: 3.0)</b></dt> 
<dd>Instruct an active background job to cancel at the next opportunity. This command returns immediately after marking the active job for cancellation. <p>The job will cancel as soon as possible and then emit a <b>JOB_STATUS_CHANGE</b> event. Usually, the status will change to ABORTING, but it is possible that a job successfully completes (e.g. because it was almost done and there was no opportunity to cancel earlier than completing the job) and transitions to PENDING instead.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-complete (Since: 3.0)</b></dt> 
<dd>Manually trigger completion of an active job in the READY or STANDBY state. Completing the job in any other state is an error. <p>This is supported only for drive mirroring, where it also switches the device to write to the target path only. Note that drive mirroring includes <b>drive-mirror</b>, <b>blockdev-mirror</b> and <b>block-commit</b> job (only in case of &quot;active commit&quot;, when the node being committed is used by the guest). The ability to complete is signaled with a <b>BLOCK_JOB_READY</b> event.</p> <p>This command completes an active background block operation synchronously. The ordering of this command's return with the <b>BLOCK_JOB_COMPLETED</b> event is not defined. Note that if an I/O error occurs during the processing of this command: 1) the command itself will fail; 2) the error will be processed according to the rerror/werror arguments that were specified when starting the operation.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-dismiss (Since: 3.0)</b></dt> 
<dd>Deletes a job that is in the CONCLUDED state. This command only needs to be run explicitly for jobs that don't have automatic dismiss enabled. In turn, automatic dismiss may be enabled only for jobs that have <b>auto-dismiss</b> option, which are <b>drive-backup</b>, <b>blockdev-backup</b>, <b>drive-mirror</b>, <b>blockdev-mirror</b>, <b>block-commit</b> and <b>block-stream</b>. <b>auto-dismiss</b> is enabled by default for these jobs. <p>This command will refuse to operate on any job that has not yet reached its terminal state, CONCLUDED. For jobs that make use of the JOB_READY event, <b>job-cancel</b> or <b>job-complete</b> will still need to be used as appropriate.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Command job-finalize (Since: 3.0)</b></dt> 
<dd>Instructs all jobs in a transaction (or a single job if it is not part of any transaction) to finalize any graph changes and do any necessary cleanup. This command requires that all involved jobs are in the PENDING state. <p>For jobs in a transaction, instructing one job to finalize will force ALL jobs in the transaction to finalize, so it is only necessary to instruct a single member job to finalize.</p> <p>The command is applicable only to jobs which have <b>auto-finalize</b> option and only when this option is set to false.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The identifier of any job in the transaction, or of a job that is not part of any transaction.</dd>
</dl>
<dl> 
<dt><b>Object JobInfo (Since: 3.0)</b></dt> 
<dd>Information about a job.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The job identifier</li> <li><b>type</b> (<b>JobType</b>) -- The kind of job that is being performed</li> <li><b>status</b> (<b>JobStatus</b>) -- Current job state/status</li> <li><b>current-progress</b> (<b>int</b>) -- Progress made until now. The unit is arbitrary and the value can only meaningfully be used for the ratio of <b>current-progress</b> to <b>total-progress</b>. The value is monotonically increasing.</li> <li><b>total-progress</b> (<b>int</b>) -- Estimated <b>current-progress</b> value at the completion of the job. This value can arbitrarily change while the job is running, in both directions.</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- <p>If this field is present, the job failed; if it is still missing in the CONCLUDED state, this indicates successful completion.</p> <p>The value is a human-readable error message to describe the reason for the job failure. It should not be parsed by applications.</p>  </li>
</ul>
<dl> 
<dt><b>Command query-jobs (Since: 3.0)</b></dt> 
<dd>Return information about jobs.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>JobInfo</b><b>]</b> -- a list with info for each active job</dd>
</dl>
<h2>ACCELERATORS</h2> <dl> 
<dt><b>Object KvmInfo (Since: 0.14)</b></dt> 
<dd>Information about support for KVM acceleration</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>enabled</b> (<b>boolean</b>) -- true if KVM acceleration is active</li> <li><b>present</b> (<b>boolean</b>) -- true if KVM acceleration is built into this executable</li>
</ul>
<dl> 
<dt><b>Command query-kvm (Since: 0.14)</b></dt> 
<dd>Return information about KVM acceleration</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>KvmInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-kvm&quot; }
&lt;- { &quot;return&quot;: { &quot;enabled&quot;: true, &quot;present&quot;: true } }
</pre>
<dl> 
<dt><b>Command x-accel-stats (Since: 10.1)</b></dt> 
<dd>This command is unstable/experimental. <p>Query accelerator statistics</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- accelerator statistics</dd>
</dl>
<dl> 
<dt><b>Enum Accelerator (Since: 10.2.0)</b></dt> 
<dd>Information about support for MSHV acceleration</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>hvf</b> -- Apple Hypervisor.framework</li> <li><b>kvm</b> -- KVM</li> <li><b>mshv</b> -- Hyper-V</li> <li><b>nvmm</b> -- NetBSD NVMM</li> <li><b>qtest</b> -- QTest (dummy accelerator)</li> <li><b>tcg</b> -- TCG (dynamic translation)</li> <li><b>whpx</b> -- Windows Hypervisor Platform</li> <li><b>xen</b> -- Xen</li>
</ul>
<dl> 
<dt><b>Object AcceleratorInfo (Since: 10.2.0)</b></dt> 
<dd>Information about support for various accelerators</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>enabled</b> (<b>Accelerator</b>) -- the accelerator that is in use</li> <li><b>present</b> (<b>[</b><b>Accelerator</b><b>]</b>) -- the list of accelerators that are built into this executable</li>
</ul>
<dl> 
<dt><b>Command query-accelerators (Since: 10.2.0)</b></dt> 
<dd>Return information about accelerators</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>AcceleratorInfo</b> -- <b>AcceleratorInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-accelerators&quot; }
&lt;- { &quot;return&quot;: { &quot;enabled&quot;: &quot;mshv&quot;, &quot;present&quot;: [&quot;kvm&quot;, &quot;mshv&quot;, &quot;qtest&quot;, &quot;tcg&quot;] } }
</pre>
<h2>BLOCK DEVICES</h2> <h3>Block core (VM unrelated)</h3> <dl> 
<dt><b>Object SnapshotInfo (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- unique snapshot id</li> <li><b>name</b> (<b>string</b>) -- user chosen name</li> <li><b>vm-state-size</b> (<b>int</b>) -- size of the VM state</li> <li><b>date-sec</b> (<b>int</b>) -- UTC date of the snapshot in seconds</li> <li><b>date-nsec</b> (<b>int</b>) -- fractional part in nano seconds to be used with date-sec</li> <li><b>vm-clock-sec</b> (<b>int</b>) -- VM clock relative to boot in seconds</li> <li><b>vm-clock-nsec</b> (<b>int</b>) -- fractional part in nano seconds to be used with vm-clock-sec</li> <li><b>icount</b> (<b>int</b>, <i>optional</i>) -- Current instruction count. Appears when execution record/replay is enabled. Used for &quot;time-traveling&quot; to match the moment in the recorded execution with the snapshots. This counter may be obtained through <b>query-replay</b> command (since 5.2)</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2EncryptionBase (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>format</b> (<b>BlockdevQcow2EncryptionFormat</b>) -- The encryption format</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2Encryption (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li>The members of <b>ImageInfoSpecificQCow2EncryptionBase</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockInfoLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2 (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>compat</b> (<b>string</b>) -- compatibility level</li> <li><b>data-file</b> (<b>string</b>, <i>optional</i>) -- the filename of the external data file that is stored in the image and used as a default for opening the image (since: 4.0)</li> <li><b>data-file-raw</b> (<b>boolean</b>, <i>optional</i>) -- True if the external data file must stay valid as a standalone (read-only) raw image without looking at qcow2 metadata (since: 4.0)</li> <li><b>extended-l2</b> (<b>boolean</b>, <i>optional</i>) -- true if the image has extended L2 entries; only valid for compat &gt;= 1.1 (since 5.2)</li> <li><b>lazy-refcounts</b> (<b>boolean</b>, <i>optional</i>) -- on or off; only valid for compat &gt;= 1.1</li> <li><b>corrupt</b> (<b>boolean</b>, <i>optional</i>) -- true if the image has been marked corrupt; only valid for compat &gt;= 1.1 (since 2.2)</li> <li><b>refcount-bits</b> (<b>int</b>) -- width of a refcount entry in bits (since 2.3)</li> <li><b>encrypt</b> (<b>ImageInfoSpecificQCow2Encryption</b>, <i>optional</i>) -- details about encryption parameters; only set if image is encrypted (since 2.10)</li> <li><b>bitmaps</b> (<b>[</b><b>Qcow2BitmapInfo</b><b>]</b>, <i>optional</i>) -- A list of qcow2 bitmap details (since 4.0)</li> <li><b>compression-type</b> (<b>Qcow2CompressionType</b>) -- the image cluster compression method (since 5.1)</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificVmdk (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>create-type</b> (<b>string</b>) -- The create type of VMDK image</li> <li><b>cid</b> (<b>int</b>) -- Content id of image</li> <li><b>parent-cid</b> (<b>int</b>) -- Parent VMDK image's cid</li> <li><b>extents</b> (<b>[</b><b>VmdkExtentInfo</b><b>]</b>) -- List of extent files</li>
</ul>
<dl> 
<dt><b>Object VmdkExtentInfo (Since: 8.0)</b></dt> 
<dd>Information about a VMDK extent file</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- Name of the extent file</li> <li><b>format</b> (<b>string</b>) -- Extent type (e.g. FLAT or SPARSE)</li> <li><b>virtual-size</b> (<b>int</b>) -- Number of bytes covered by this extent</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- Cluster size in bytes (for non-flat extents)</li> <li><b>compressed</b> (<b>boolean</b>, <i>optional</i>) -- Whether this extent contains compressed data</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificRbd (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>encryption-format</b> (<b>RbdImageEncryptionFormat</b>, <i>optional</i>) -- Image encryption format. If encryption is enabled for the image (see encrypted in BlockNodeInfo), this is the actual format in which the image is accessed. If encryption is not enabled, this is the result of probing when the image was opened, to give a suggestion which encryption format could be enabled. Note that probing results can be changed by the guest by writing a (possibly partial) encryption format header to the image, so don't treat this information as trusted if the guest is not trusted.</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificFile (Since: 8.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>extent-size-hint</b> (<b>int</b>, <i>optional</i>) -- Extent size hint (if available)</dd>
</dl>
<dl> 
<dt><b>Enum ImageInfoSpecificKind (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>luks</b> -- Since 2.7</li> <li><b>rbd</b> -- Since 6.1</li> <li><b>file</b> -- Since 8.0</li> <li><b>qcow2</b> -- Not documented</li> <li><b>vmdk</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object ImageInfoSpecificQCow2Wrapper (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificQCow2</b>) -- image information specific to QCOW2</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificVmdkWrapper (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificVmdk</b>) -- image information specific to VMDK</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificLUKSWrapper (Since: 2.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>QCryptoBlockInfoLUKS</b>) -- image information specific to LUKS</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificRbdWrapper (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificRbd</b>) -- image information specific to RBD</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecificFileWrapper (Since: 8.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ImageInfoSpecificFile</b>) -- image information specific to files</dd>
</dl>
<dl> 
<dt><b>Object ImageInfoSpecific (Since: 1.7)</b></dt> 
<dd>A discriminated record of image format specific information structures.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>ImageInfoSpecificKind</b>) -- block driver name</li> <li>When <b>type</b> is <b>qcow2</b>: The members of <b>ImageInfoSpecificQCow2Wrapper</b>.</li> <li>When <b>type</b> is <b>vmdk</b>: The members of <b>ImageInfoSpecificVmdkWrapper</b>.</li> <li>When <b>type</b> is <b>luks</b>: The members of <b>ImageInfoSpecificLUKSWrapper</b>.</li> <li>When <b>type</b> is <b>rbd</b>: The members of <b>ImageInfoSpecificRbdWrapper</b>.</li> <li>When <b>type</b> is <b>file</b>: The members of <b>ImageInfoSpecificFileWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockLimitsInfo</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>request-alignment</b> (<b>int</b>) -- Alignment requirement, in bytes, for offset/length of I/O requests.</li> <li><b>max-discard</b> (<b>int</b>, <i>optional</i>) -- Maximum number of bytes that can be discarded at once. If not present, there is no specific maximum.</li> <li><b>discard-alignment</b> (<b>int</b>, <i>optional</i>) -- Optimal alignment for discard requests in bytes. Note that this doesn't have to be a power of two. If not present, discards don't have a alignment requirement different from <b>request-alignment</b>.</li> <li><b>max-write-zeroes</b> (<b>int</b>, <i>optional</i>) -- Maximum number of bytes that can be zeroed out at once. If not present, there is no specific maximum.</li> <li><b>write-zeroes-alignment</b> (<b>int</b>, <i>optional</i>) -- Optimal alignment for write zeroes requests in bytes. Note that this doesn't have to be a power of two. If not present, write_zeroes doesn't have a alignment requirement different from <b>request-alignment</b>.</li> <li><b>opt-transfer</b> (<b>int</b>, <i>optional</i>) -- Optimal transfer length in bytes. If not present, there is no preferred size.</li> <li><b>max-transfer</b> (<b>int</b>, <i>optional</i>) -- Maximal transfer length in bytes. If not present, there is no specific maximum.</li> <li><b>max-hw-transfer</b> (<b>int</b>, <i>optional</i>) -- Maximal hardware transfer length in bytes. Applies whenever transfers to the device bypass the kernel I/O scheduler, for example with SG_IO. If not present, there is no specific maximum.</li> <li><b>max-iov</b> (<b>int</b>) -- Maximum number of scatter/gather elements</li> <li><b>max-hw-iov</b> (<b>int</b>, <i>optional</i>) -- Maximum number of scatter/gather elements allowed by the hardware. Applies whenever transfers to the device bypass the kernel I/O scheduler, for example with SG_IO. If not present, the hardware limits is unknown and <b>max-iov</b> is always used.</li> <li><b>min-mem-alignment</b> (<b>int</b>) -- Minimal required memory alignment in bytes for zero-copy I/O to succeed. For unaligned requests, a bounce buffer will be used.</li> <li><b>opt-mem-alignment</b> (<b>int</b>) -- Optimal memory alignment in bytes. This is the alignment used for any buffer allocations QEMU performs internally.</li>
</ul>
<dl> 
<dt><b>Object BlockNodeInfo (Since: 8.0)</b></dt> 
<dd>Information about a QEMU image file</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- name of the image file</li> <li><b>format</b> (<b>string</b>) -- format of the image file</li> <li><b>virtual-size</b> (<b>int</b>) -- maximum capacity in bytes of the image</li> <li><b>actual-size</b> (<b>int</b>, <i>optional</i>) -- actual size on disk in bytes of the image</li> <li><b>dirty-flag</b> (<b>boolean</b>, <i>optional</i>) -- true if image is not cleanly closed</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- size of a cluster in bytes</li> <li><b>encrypted</b> (<b>boolean</b>, <i>optional</i>) -- true if the image is encrypted</li> <li><b>compressed</b> (<b>boolean</b>, <i>optional</i>) -- true if the image is compressed (Since 1.7)</li> <li><b>backing-filename</b> (<b>string</b>, <i>optional</i>) -- name of the backing file</li> <li><b>full-backing-filename</b> (<b>string</b>, <i>optional</i>) -- full path of the backing file</li> <li><b>backing-filename-format</b> (<b>string</b>, <i>optional</i>) -- the format of the backing file</li> <li><b>snapshots</b> (<b>[</b><b>SnapshotInfo</b><b>]</b>, <i>optional</i>) -- list of VM snapshots</li> <li><b>limits</b> (<b>BlockLimitsInfo</b>, <i>optional</i>) -- block limits that are used for I/O on the node (Since 10.2)</li> <li><b>format-specific</b> (<b>ImageInfoSpecific</b>, <i>optional</i>) -- structure supplying additional format-specific information (since 1.7)</li>
</ul>
<dl> 
<dt><b>Object ImageInfo (Since: 1.3)</b></dt> 
<dd>Information about a QEMU image file, and potentially its backing image</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>backing-image</b> (<b>ImageInfo</b>, <i>optional</i>) -- info of the backing image</li> <li>The members of <b>BlockNodeInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockChildInfo (Since: 8.0)</b></dt> 
<dd>Information about all nodes in the block graph starting at some node, annotated with information about that node in relation to its parent.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Child name of the root node in the <b>BlockGraphInfo</b> struct, in its role as the child of some undescribed parent node</li> <li><b>info</b> (<b>BlockGraphInfo</b>) -- Block graph information starting at this node</li>
</ul>
<dl> 
<dt><b>Object BlockGraphInfo (Since: 8.0)</b></dt> 
<dd>Information about all nodes in a block (sub)graph in the form of <b>BlockNodeInfo</b> data. The base <b>BlockNodeInfo</b> struct contains the information for the (sub)graph's root node.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>children</b> (<b>[</b><b>BlockChildInfo</b><b>]</b>) -- Array of links to this node's child nodes' information</li> <li>The members of <b>BlockNodeInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object ImageCheck (Since: 1.4)</b></dt> 
<dd>Information about a QEMU image file check</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- name of the image file checked</li> <li><b>format</b> (<b>string</b>) -- format of the image file checked</li> <li><b>check-errors</b> (<b>int</b>) -- number of unexpected errors occurred during check</li> <li><b>image-end-offset</b> (<b>int</b>, <i>optional</i>) -- offset (in bytes) where the image ends, this field is present if the driver for the image format supports it</li> <li><b>corruptions</b> (<b>int</b>, <i>optional</i>) -- number of corruptions found during the check if any</li> <li><b>leaks</b> (<b>int</b>, <i>optional</i>) -- number of leaks found during the check if any</li> <li><b>corruptions-fixed</b> (<b>int</b>, <i>optional</i>) -- number of corruptions fixed during the check if any</li> <li><b>leaks-fixed</b> (<b>int</b>, <i>optional</i>) -- number of leaks fixed during the check if any</li> <li><b>total-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of clusters, this field is present if the driver for the image format supports it</li> <li><b>allocated-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of allocated clusters, this field is present if the driver for the image format supports it</li> <li><b>fragmented-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of fragmented clusters, this field is present if the driver for the image format supports it</li> <li><b>compressed-clusters</b> (<b>int</b>, <i>optional</i>) -- total number of compressed clusters, this field is present if the driver for the image format supports it</li>
</ul>
<dl> 
<dt><b>Object MapEntry (Since: 2.6)</b></dt> 
<dd>Mapping information from a virtual block range to a host file range</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>start</b> (<b>int</b>) -- virtual (guest) offset of the first byte described by this entry</li> <li><b>length</b> (<b>int</b>) -- the number of bytes of the mapped virtual range</li> <li><b>data</b> (<b>boolean</b>) -- reading the image will actually read data from a file (in particular, if <b>offset</b> is present this means that the sectors are not simply preallocated, but contain actual data in raw format)</li> <li><b>zero</b> (<b>boolean</b>) -- whether the virtual blocks read as zeroes</li> <li><b>compressed</b> (<b>boolean</b>) -- true if the data is stored compressed (since 8.2)</li> <li><b>depth</b> (<b>int</b>) -- number of layers (0 = top image, 1 = top image's backing file, ..., n - 1 = bottom image (where n is the number of images in the chain)) before reaching one for which the range is allocated</li> <li><b>present</b> (<b>boolean</b>) -- true if this layer provides the data, false if adding a backing layer could impact this region (since 6.1)</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- if present, the image file stores the data for this range in raw format at the given (host) offset</li> <li><b>filename</b> (<b>string</b>, <i>optional</i>) -- filename that is referred to by <b>offset</b></li>
</ul>
<dl> 
<dt><b>Object BlockdevCacheInfo (Since: 2.3)</b></dt> 
<dd>Cache mode information for a block device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>writeback</b> (<b>boolean</b>) -- true if writeback mode is enabled</li> <li><b>direct</b> (<b>boolean</b>) -- true if the host page cache is bypassed (O_DIRECT)</li> <li><b>no-flush</b> (<b>boolean</b>) -- true if flush requests are ignored for the device</li>
</ul>
<dl> 
<dt><b>Object BlockdevChild (Since: 10.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>child</b> (<b>string</b>) -- The name of the child, for example 'file' or 'backing'.</li> <li><b>node-name</b> (<b>string</b>) -- The name of the child's block driver node.</li>
</ul>
<dl> 
<dt><b>Object BlockDeviceInfo (Since: 0.14)</b></dt> 
<dd>Information about the backing device for a block device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>string</b>) -- the filename of the backing device</li> <li><b>node-name</b> (<b>string</b>) -- the name of the block driver node (Since 2.0)</li> <li><b>ro</b> (<b>boolean</b>) -- true if the backing device was open read-only</li> <li><b>drv</b> (<b>string</b>) -- the name of the block format used to open the backing device. As of 0.14 this can be: 'blkdebug', 'bochs', 'cloop', 'cow', 'dmg', 'file', 'file', 'ftp', 'ftps', 'host_cdrom', 'host_device', 'http', 'https', 'luks', 'nbd', 'parallels', 'qcow', 'qcow2', 'raw', 'vdi', 'vmdk', 'vpc', 'vvfat' 2.2: 'archipelago' added, 'cow' dropped 2.3: 'host_floppy' deprecated 2.5: 'host_floppy' dropped 2.6: 'luks' added 2.8: 'replication' added, 'tftp' dropped 2.9: 'archipelago' dropped</li> <li><b>backing_file</b> (<b>string</b>, <i>optional</i>) -- the name of the backing file (for copy-on-write)</li> <li><b>backing_file_depth</b> (<b>int</b>) -- number of files in the backing file chain (since: 1.2)</li> <li><b>children</b> (<b>[</b><b>BlockdevChild</b><b>]</b>) -- Information about child block nodes. (since: 10.1)</li> <li><b>active</b> (<b>boolean</b>) -- true if the backend is active; typical cases for inactive backends are on the migration source instance after migration completes and on the destination before it completes. (since: 10.0)</li> <li><b>encrypted</b> (<b>boolean</b>) -- true if the backing device is encrypted</li> <li><b>detect_zeroes</b> (<b>BlockdevDetectZeroesOptions</b>) -- detect and optimize zero writes (Since 2.1)</li> <li><b>bps</b> (<b>int</b>) -- total throughput limit in bytes per second is specified</li> <li><b>bps_rd</b> (<b>int</b>) -- read throughput limit in bytes per second is specified</li> <li><b>bps_wr</b> (<b>int</b>) -- write throughput limit in bytes per second is specified</li> <li><b>iops</b> (<b>int</b>) -- total I/O operations per second is specified</li> <li><b>iops_rd</b> (<b>int</b>) -- read I/O operations per second is specified</li> <li><b>iops_wr</b> (<b>int</b>) -- write I/O operations per second is specified</li> <li><b>image</b> (<b>ImageInfo</b>) -- the info of image used (since: 1.6)</li> <li><b>bps_max</b> (<b>int</b>, <i>optional</i>) -- total throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_rd_max</b> (<b>int</b>, <i>optional</i>) -- read throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_wr_max</b> (<b>int</b>, <i>optional</i>) -- write throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>iops_max</b> (<b>int</b>, <i>optional</i>) -- total I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_rd_max</b> (<b>int</b>, <i>optional</i>) -- read I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_wr_max</b> (<b>int</b>, <i>optional</i>) -- write I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>bps_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>bps_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_rd_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>bps_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_wr_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_rd_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_wr_max</b> burst period, in seconds. (Since 2.6)</li> <li><b>iops_size</b> (<b>int</b>, <i>optional</i>) -- an I/O size in bytes (Since 1.7)</li> <li><b>group</b> (<b>string</b>, <i>optional</i>) -- throttle group name (Since 2.4)</li> <li><b>cache</b> (<b>BlockdevCacheInfo</b>) -- the cache mode used for the block device (since: 2.3)</li> <li><b>write_threshold</b> (<b>int</b>) -- configured write threshold for the device. 0 if disabled. (Since 2.3)</li> <li><b>dirty-bitmaps</b> (<b>[</b><b>BlockDirtyInfo</b><b>]</b>, <i>optional</i>) -- dirty bitmaps information (only present if node has one or more dirty bitmaps) (Since 4.2)</li>
</ul>
<dl> 
<dt><b>Enum BlockDeviceIoStatus (Since: 1.0)</b></dt> 
<dd>An enumeration of block device I/O status.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ok</b> -- The last I/O operation has succeeded</li> <li><b>failed</b> -- The last I/O operation has failed</li> <li><b>nospace</b> -- The last I/O operation has failed due to a no-space condition</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyInfo (Since: 1.3)</b></dt> 
<dd>Block dirty bitmap information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- the name of the dirty bitmap (Since 2.4)</li> <li><b>count</b> (<b>int</b>) -- number of dirty bytes according to the dirty bitmap</li> <li><b>granularity</b> (<b>int</b>) -- granularity of the dirty bitmap in bytes (since 1.4)</li> <li><b>recording</b> (<b>boolean</b>) -- true if the bitmap is recording new writes from the guest. (since 4.0)</li> <li><b>busy</b> (<b>boolean</b>) -- true if the bitmap is in-use by some operation (NBD or jobs) and cannot be modified via QMP or used by another operation. (since 4.0)</li> <li><b>persistent</b> (<b>boolean</b>) -- true if the bitmap was stored on disk, is scheduled to be stored on disk, or both. (since 4.0)</li> <li><b>inconsistent</b> (<b>boolean</b>, <i>optional</i>) -- true if this is a persistent bitmap that was improperly stored. Implies <b>persistent</b> to be true; <b>recording</b> and <b>busy</b> to be false. This bitmap cannot be used. To remove it, use <b>block-dirty-bitmap-remove</b>. (Since 4.0)</li>
</ul>
<dl> 
<dt><b>Enum Qcow2BitmapInfoFlags (Since: 4.0)</b></dt> 
<dd>An enumeration of flags that a bitmap can report to the user.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>in-use</b> -- This flag is set by any process actively modifying the qcow2 file, and cleared when the updated bitmap is flushed to the qcow2 image. The presence of this flag in an offline image means that the bitmap was not saved correctly after its last usage, and may contain inconsistent data.</li> <li><b>auto</b> -- The bitmap must reflect all changes of the virtual disk by any application that would write to this qcow2 file.</li>
</ul>
<dl> 
<dt><b>Object Qcow2BitmapInfo (Since: 4.0)</b></dt> 
<dd>Qcow2 bitmap information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the bitmap</li> <li><b>granularity</b> (<b>int</b>) -- granularity of the bitmap in bytes</li> <li><b>flags</b> (<b>[</b><b>Qcow2BitmapInfoFlags</b><b>]</b>) -- flags of the bitmap</li>
</ul>
<dl> 
<dt><b>Object BlockLatencyHistogramInfo (Since: 4.0)</b></dt> 
<dd>Block latency histogram.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>boundaries</b> (<b>[</b><b>int</b><b>]</b>) -- list of interval boundary values in nanoseconds, all greater than zero and in ascending order. For example, the list [10, 50, 100] produces the following histogram intervals: [0, 10), [10, 50), [50, 100), [100, +inf).</li> <li><b>bins</b> (<b>[</b><b>int</b><b>]</b>) -- <p>list of io request counts corresponding to histogram intervals, one more element than <b>boundaries</b> has. For the example above, <b>bins</b> may be something like [3, 1, 5, 2], and corresponding histogram looks like:</p> </li>
</ul> 
<pre>5|           *
4|           *
3| *         *
2| *         *    *
1| *    *    *    *
 +------------------
     10   50   100
</pre>

<dl> 
<dt><b>Object BlockInfo (Since: 0.14)</b></dt> 
<dd>Block device information. This structure describes a virtual device and the backing device associated with it.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The device name associated with the virtual device.</li> <li><b>qdev</b> (<b>string</b>, <i>optional</i>) -- The qdev ID, or if no ID is assigned, the QOM path of the block device. (since 2.10)</li> <li><b>type</b> (<b>string</b>) -- This field is returned only for compatibility reasons, it should not be used (always returns 'unknown')</li> <li><b>removable</b> (<b>boolean</b>) -- True if the device supports removable media.</li> <li><b>locked</b> (<b>boolean</b>) -- True if the guest has locked this device from having its media removed</li> <li><b>tray_open</b> (<b>boolean</b>, <i>optional</i>) -- True if the device's tray is open (only present if it has a tray)</li> <li><b>io-status</b> (<b>BlockDeviceIoStatus</b>, <i>optional</i>) -- <b>BlockDeviceIoStatus</b>. Only present if the device supports it and the VM is configured to stop on errors (supported device models: virtio-blk, IDE, SCSI except scsi-generic)</li> <li><b>inserted</b> (<b>BlockDeviceInfo</b>, <i>optional</i>) -- <b>BlockDeviceInfo</b> describing the device if media is present</li>
</ul>
<dl> 
<dt><b>Object BlockMeasureInfo (Since: 2.10)</b></dt> 
<dd>Image file size calculation information. This structure describes the size requirements for creating a new image file. <p>The size requirements depend on the new image file format. File size always equals virtual disk size for the 'raw' format, even for sparse POSIX files. Compact formats such as 'qcow2' represent unallocated and zero regions efficiently so file size may be smaller than virtual disk size.</p> <p>The values are upper bounds that are guaranteed to fit the new image file. Subsequent modification, such as internal snapshot or further bitmap creation, may require additional space and is not covered here.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>required</b> (<b>int</b>) -- Size required for a new image file, in bytes, when copying just allocated guest-visible contents.</li> <li><b>fully-allocated</b> (<b>int</b>) -- Image file size, in bytes, once data has been written to all sectors, when copying just guest-visible contents.</li> <li><b>bitmaps</b> (<b>int</b>, <i>optional</i>) -- Additional size required if all the top-level bitmap metadata in the source image were to be copied to the destination, present only when source and destination both support persistent bitmaps. (since 5.1)</li>
</ul>
<dl> 
<dt><b>Command query-block (Since: 0.14)</b></dt> 
<dd>Get a list of <b>BlockInfo</b> for all virtual block devices.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>flat</b> (<b>boolean</b>, <i>optional</i>) -- Omit nested data about the backing image, i.e. <b>BlockInfo</b> member 'inserted.image.backing-image' will be absent. Default is false. (Since 11.0)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockInfo</b><b>]</b> -- a list describing each virtual block device. Filter nodes that were created implicitly are skipped over.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-block&quot; }
&lt;- {
      &quot;return&quot;:[
         {
            &quot;io-status&quot;: &quot;ok&quot;,
            &quot;device&quot;:&quot;ide0-hd0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:false,
            &quot;inserted&quot;:{
               &quot;ro&quot;:false,
               &quot;drv&quot;:&quot;qcow2&quot;,
               &quot;encrypted&quot;:false,
               &quot;file&quot;:&quot;disks/test.qcow2&quot;,
               &quot;backing_file_depth&quot;:1,
               &quot;bps&quot;:1000000,
               &quot;bps_rd&quot;:0,
               &quot;bps_wr&quot;:0,
               &quot;iops&quot;:1000000,
               &quot;iops_rd&quot;:0,
               &quot;iops_wr&quot;:0,
               &quot;bps_max&quot;: 8000000,
               &quot;bps_rd_max&quot;: 0,
               &quot;bps_wr_max&quot;: 0,
               &quot;iops_max&quot;: 0,
               &quot;iops_rd_max&quot;: 0,
               &quot;iops_wr_max&quot;: 0,
               &quot;iops_size&quot;: 0,
               &quot;detect_zeroes&quot;: &quot;on&quot;,
               &quot;write_threshold&quot;: 0,
               &quot;image&quot;:{
                  &quot;filename&quot;:&quot;disks/test.qcow2&quot;,
                  &quot;format&quot;:&quot;qcow2&quot;,
                  &quot;virtual-size&quot;:2048000,
                  &quot;backing_file&quot;:&quot;base.qcow2&quot;,
                  &quot;full-backing-filename&quot;:&quot;disks/base.qcow2&quot;,
                  &quot;backing-filename-format&quot;:&quot;qcow2&quot;,
                  &quot;snapshots&quot;:[
                     {
                        &quot;id&quot;: &quot;1&quot;,
                        &quot;name&quot;: &quot;snapshot1&quot;,
                        &quot;vm-state-size&quot;: 0,
                        &quot;date-sec&quot;: 10000200,
                        &quot;date-nsec&quot;: 12,
                        &quot;vm-clock-sec&quot;: 206,
                        &quot;vm-clock-nsec&quot;: 30
                     }
                  ],
                  &quot;backing-image&quot;:{
                      &quot;filename&quot;:&quot;disks/base.qcow2&quot;,
                      &quot;format&quot;:&quot;qcow2&quot;,
                      &quot;virtual-size&quot;:2048000
                  }
               }
            },
            &quot;qdev&quot;: &quot;ide_disk&quot;,
            &quot;type&quot;:&quot;unknown&quot;
         },
         {
            &quot;io-status&quot;: &quot;ok&quot;,
            &quot;device&quot;:&quot;ide1-cd0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:true,
            &quot;qdev&quot;: &quot;/machine/unattached/device[23]&quot;,
            &quot;tray_open&quot;: false,
            &quot;type&quot;:&quot;unknown&quot;
         },
         {
            &quot;device&quot;:&quot;floppy0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:true,
            &quot;qdev&quot;: &quot;/machine/unattached/device[20]&quot;,
            &quot;type&quot;:&quot;unknown&quot;
         },
         {
            &quot;device&quot;:&quot;sd0&quot;,
            &quot;locked&quot;:false,
            &quot;removable&quot;:true,
            &quot;type&quot;:&quot;unknown&quot;
         }
      ]
   }
</pre>
<dl> 
<dt><b>Object BlockDeviceTimedStats (Since: 2.5)</b></dt> 
<dd>Statistics of a block device during a given interval of time.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>interval_length</b> (<b>int</b>) -- Interval used for calculating the statistics, in seconds.</li> <li><b>min_rd_latency_ns</b> (<b>int</b>) -- Minimum latency of read operations in the defined interval, in nanoseconds.</li> <li><b>min_wr_latency_ns</b> (<b>int</b>) -- Minimum latency of write operations in the defined interval, in nanoseconds.</li> <li><b>min_zone_append_latency_ns</b> (<b>int</b>) -- Minimum latency of zone append operations in the defined interval, in nanoseconds (since 8.1)</li> <li><b>min_flush_latency_ns</b> (<b>int</b>) -- Minimum latency of flush operations in the defined interval, in nanoseconds.</li> <li><b>max_rd_latency_ns</b> (<b>int</b>) -- Maximum latency of read operations in the defined interval, in nanoseconds.</li> <li><b>max_wr_latency_ns</b> (<b>int</b>) -- Maximum latency of write operations in the defined interval, in nanoseconds.</li> <li><b>max_zone_append_latency_ns</b> (<b>int</b>) -- Maximum latency of zone append operations in the defined interval, in nanoseconds (since 8.1)</li> <li><b>max_flush_latency_ns</b> (<b>int</b>) -- Maximum latency of flush operations in the defined interval, in nanoseconds.</li> <li><b>avg_rd_latency_ns</b> (<b>int</b>) -- Average latency of read operations in the defined interval, in nanoseconds.</li> <li><b>avg_wr_latency_ns</b> (<b>int</b>) -- Average latency of write operations in the defined interval, in nanoseconds.</li> <li><b>avg_zone_append_latency_ns</b> (<b>int</b>) -- Average latency of zone append operations in the defined interval, in nanoseconds (since 8.1)</li> <li><b>avg_flush_latency_ns</b> (<b>int</b>) -- Average latency of flush operations in the defined interval, in nanoseconds.</li> <li><b>avg_rd_queue_depth</b> (<b>number</b>) -- Average number of pending read operations in the defined interval.</li> <li><b>avg_wr_queue_depth</b> (<b>number</b>) -- Average number of pending write operations in the defined interval.</li> <li><b>avg_zone_append_queue_depth</b> (<b>number</b>) -- Average number of pending zone append operations in the defined interval (since 8.1).</li>
</ul>
<dl> 
<dt><b>Object BlockDeviceStats (Since: 0.14)</b></dt> 
<dd>Statistics of a virtual block device or a block backing device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>rd_bytes</b> (<b>int</b>) -- The number of bytes read by the device.</li> <li><b>wr_bytes</b> (<b>int</b>) -- The number of bytes written by the device.</li> <li><b>zone_append_bytes</b> (<b>int</b>) -- The number of bytes appended by the zoned devices (since 8.1)</li> <li><b>unmap_bytes</b> (<b>int</b>) -- The number of bytes unmapped by the device (Since 4.2)</li> <li><b>rd_operations</b> (<b>int</b>) -- The number of read operations performed by the device.</li> <li><b>wr_operations</b> (<b>int</b>) -- The number of write operations performed by the device.</li> <li><b>zone_append_operations</b> (<b>int</b>) -- The number of zone append operations performed by the zoned devices (since 8.1)</li> <li><b>flush_operations</b> (<b>int</b>) -- The number of cache flush operations performed by the device (since 0.15)</li> <li><b>unmap_operations</b> (<b>int</b>) -- The number of unmap operations performed by the device (Since 4.2)</li> <li><b>rd_total_time_ns</b> (<b>int</b>) -- Total time spent on reads in nanoseconds (since 0.15)</li> <li><b>wr_total_time_ns</b> (<b>int</b>) -- Total time spent on writes in nanoseconds (since 0.15)</li> <li><b>zone_append_total_time_ns</b> (<b>int</b>) -- Total time spent on zone append writes in nanoseconds (since 8.1)</li> <li><b>flush_total_time_ns</b> (<b>int</b>) -- Total time spent on cache flushes in nanoseconds (since 0.15).</li> <li><b>unmap_total_time_ns</b> (<b>int</b>) -- Total time spent on unmap operations in nanoseconds (Since 4.2)</li> <li><b>wr_highest_offset</b> (<b>int</b>) -- The offset after the greatest byte written to the device. The intended use of this information is for growable sparse files (like qcow2) that are used on top of a physical device.</li> <li><b>rd_merged</b> (<b>int</b>) -- Number of read requests that have been merged into another request (Since 2.3).</li> <li><b>wr_merged</b> (<b>int</b>) -- Number of write requests that have been merged into another request (Since 2.3).</li> <li><b>zone_append_merged</b> (<b>int</b>) -- Number of zone append requests that have been merged into another request (since 8.1)</li> <li><b>unmap_merged</b> (<b>int</b>) -- Number of unmap requests that have been merged into another request (Since 4.2)</li> <li><b>idle_time_ns</b> (<b>int</b>, <i>optional</i>) -- Time since the last I/O operation, in nanoseconds. If the field is absent it means that there haven't been any operations yet (Since 2.5).</li> <li><b>failed_rd_operations</b> (<b>int</b>) -- The number of failed read operations performed by the device (Since 2.5)</li> <li><b>failed_wr_operations</b> (<b>int</b>) -- The number of failed write operations performed by the device (Since 2.5)</li> <li><b>failed_zone_append_operations</b> (<b>int</b>) -- The number of failed zone append write operations performed by the zoned devices (since 8.1)</li> <li><b>failed_flush_operations</b> (<b>int</b>) -- The number of failed flush operations performed by the device (Since 2.5)</li> <li><b>failed_unmap_operations</b> (<b>int</b>) -- The number of failed unmap operations performed by the device (Since 4.2)</li> <li><b>invalid_rd_operations</b> (<b>int</b>) -- The number of invalid read operations performed by the device (Since 2.5)</li> <li><b>invalid_wr_operations</b> (<b>int</b>) -- The number of invalid write operations performed by the device (Since 2.5)</li> <li><b>invalid_zone_append_operations</b> (<b>int</b>) -- The number of invalid zone append operations performed by the zoned device (since 8.1)</li> <li><b>invalid_flush_operations</b> (<b>int</b>) -- The number of invalid flush operations performed by the device (Since 2.5)</li> <li><b>invalid_unmap_operations</b> (<b>int</b>) -- The number of invalid unmap operations performed by the device (Since 4.2)</li> <li><b>account_invalid</b> (<b>boolean</b>) -- Whether invalid operations are included in the last access statistics (Since 2.5)</li> <li><b>account_failed</b> (<b>boolean</b>) -- Whether failed operations are included in the latency and last access statistics (Since 2.5)</li> <li><b>timed_stats</b> (<b>[</b><b>BlockDeviceTimedStats</b><b>]</b>) -- Statistics specific to the set of previously defined intervals of time (Since 2.5)</li> <li><b>rd_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (Since 4.0)</li> <li><b>wr_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (Since 4.0)</li> <li><b>zone_append_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (since 8.1)</li> <li><b>flush_latency_histogram</b> (<b>BlockLatencyHistogramInfo</b>, <i>optional</i>) -- <b>BlockLatencyHistogramInfo</b>. (Since 4.0)</li>
</ul>
<dl> 
<dt><b>Object BlockStatsSpecificFile (Since: 4.2)</b></dt> 
<dd>File driver statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>discard-nb-ok</b> (<b>int</b>) -- The number of successful discard operations performed by the driver.</li> <li><b>discard-nb-failed</b> (<b>int</b>) -- The number of failed discard operations performed by the driver.</li> <li><b>discard-bytes-ok</b> (<b>int</b>) -- The number of bytes discarded by the driver.</li>
</ul>
<dl> 
<dt><b>Object BlockStatsSpecificNvme (Since: 5.2)</b></dt> 
<dd>NVMe driver statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>completion-errors</b> (<b>int</b>) -- The number of completion errors.</li> <li><b>aligned-accesses</b> (<b>int</b>) -- The number of aligned accesses performed by the driver.</li> <li><b>unaligned-accesses</b> (<b>int</b>) -- The number of unaligned accesses performed by the driver.</li>
</ul>
<dl> 
<dt><b>Object BlockStatsSpecific (Since: 4.2)</b></dt> 
<dd>Block driver specific statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- block driver name</li> <li>When <b>driver</b> is <b>file</b>: The members of <b>BlockStatsSpecificFile</b>.</li> <li>When <b>driver</b> is <b>host_device</b>: The members of <b>BlockStatsSpecificFile</b>.</li> <li>When <b>driver</b> is <b>nvme</b>: The members of <b>BlockStatsSpecificNvme</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockStats (Since: 0.14)</b></dt> 
<dd>Statistics of a virtual block device or a block backing device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- If the stats are for a virtual block device, the name corresponding to the virtual block device.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- The node name of the device. (Since 2.3)</li> <li><b>qdev</b> (<b>string</b>, <i>optional</i>) -- The qdev ID, or if no ID is assigned, the QOM path of the block device. (since 3.0)</li> <li><b>stats</b> (<b>BlockDeviceStats</b>) -- A <b>BlockDeviceStats</b> for the device.</li> <li><b>driver-specific</b> (<b>BlockStatsSpecific</b>, <i>optional</i>) -- Optional driver-specific stats. (Since 4.2)</li> <li><b>parent</b> (<b>BlockStats</b>, <i>optional</i>) -- This describes the file block device if it has one. Contains recursively the statistics of the underlying protocol (e.g. the host file for a qcow2 image). If there is no underlying protocol, this field is omitted</li> <li><b>backing</b> (<b>BlockStats</b>, <i>optional</i>) -- This describes the backing block device if it has one. (Since 2.0)</li>
</ul>
<dl> 
<dt><b>Command query-blockstats (Since: 0.14)</b></dt> 
<dd>Query the <b>BlockStats</b> for all virtual block devices.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>query-nodes</b> (<b>boolean</b>, <i>optional</i>) -- If true, the command will query all the block nodes that have a node name, in a list which will include &quot;parent&quot; information, but not &quot;backing&quot;. If false or omitted, the behavior is as before - query all the device backends, recursively including their &quot;parent&quot; and &quot;backing&quot;. Filter nodes that were created implicitly are skipped over in this mode. (Since 2.3)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockStats</b><b>]</b> -- A list of statistics for each virtual block device.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-blockstats&quot; }
&lt;- {
      &quot;return&quot;:[
         {
            &quot;device&quot;:&quot;ide0-hd0&quot;,
            &quot;parent&quot;:{
               &quot;stats&quot;:{
                  &quot;wr_highest_offset&quot;:3686448128,
                  &quot;wr_bytes&quot;:9786368,
                  &quot;wr_operations&quot;:751,
                  &quot;rd_bytes&quot;:122567168,
                  &quot;rd_operations&quot;:36772
                  &quot;wr_total_times_ns&quot;:313253456
                  &quot;rd_total_times_ns&quot;:3465673657
                  &quot;flush_total_times_ns&quot;:49653
                  &quot;flush_operations&quot;:61,
                  &quot;rd_merged&quot;:0,
                  &quot;wr_merged&quot;:0,
                  &quot;idle_time_ns&quot;:2953431879,
                  &quot;account_invalid&quot;:true,
                  &quot;account_failed&quot;:false
               }
            },
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:2821110784,
               &quot;wr_bytes&quot;:9786368,
               &quot;wr_operations&quot;:692,
               &quot;rd_bytes&quot;:122739200,
               &quot;rd_operations&quot;:36604
               &quot;flush_operations&quot;:51,
               &quot;wr_total_times_ns&quot;:313253456
               &quot;rd_total_times_ns&quot;:3465673657
               &quot;flush_total_times_ns&quot;:49653,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;idle_time_ns&quot;:2953431879,
               &quot;account_invalid&quot;:true,
               &quot;account_failed&quot;:false
            },
            &quot;qdev&quot;: &quot;/machine/unattached/device[23]&quot;
         },
         {
            &quot;device&quot;:&quot;ide1-cd0&quot;,
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:0,
               &quot;wr_bytes&quot;:0,
               &quot;wr_operations&quot;:0,
               &quot;rd_bytes&quot;:0,
               &quot;rd_operations&quot;:0
               &quot;flush_operations&quot;:0,
               &quot;wr_total_times_ns&quot;:0
               &quot;rd_total_times_ns&quot;:0
               &quot;flush_total_times_ns&quot;:0,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;account_invalid&quot;:false,
               &quot;account_failed&quot;:false
            },
            &quot;qdev&quot;: &quot;/machine/unattached/device[24]&quot;
         },
         {
            &quot;device&quot;:&quot;floppy0&quot;,
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:0,
               &quot;wr_bytes&quot;:0,
               &quot;wr_operations&quot;:0,
               &quot;rd_bytes&quot;:0,
               &quot;rd_operations&quot;:0
               &quot;flush_operations&quot;:0,
               &quot;wr_total_times_ns&quot;:0
               &quot;rd_total_times_ns&quot;:0
               &quot;flush_total_times_ns&quot;:0,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;account_invalid&quot;:false,
               &quot;account_failed&quot;:false
            },
            &quot;qdev&quot;: &quot;/machine/unattached/device[16]&quot;
         },
         {
            &quot;device&quot;:&quot;sd0&quot;,
            &quot;stats&quot;:{
               &quot;wr_highest_offset&quot;:0,
               &quot;wr_bytes&quot;:0,
               &quot;wr_operations&quot;:0,
               &quot;rd_bytes&quot;:0,
               &quot;rd_operations&quot;:0
               &quot;flush_operations&quot;:0,
               &quot;wr_total_times_ns&quot;:0
               &quot;rd_total_times_ns&quot;:0
               &quot;flush_total_times_ns&quot;:0,
               &quot;rd_merged&quot;:0,
               &quot;wr_merged&quot;:0,
               &quot;account_invalid&quot;:false,
               &quot;account_failed&quot;:false
            }
         }
      ]
   }
</pre>
<dl> 
<dt><b>Enum BlockdevOnError (Since: 1.3)</b></dt> 
<dd>An enumeration of possible behaviors for errors on I/O operations. The exact meaning depends on whether the I/O was initiated by a guest or by a block job</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>report</b> -- for guest operations, report the error to the guest; for jobs, cancel the job</li> <li><b>ignore</b> -- ignore the error, only report a QMP event (<b>BLOCK_IO_ERROR</b> or <b>BLOCK_JOB_ERROR</b>). The backup, mirror and commit block jobs retry the failing request later and may still complete successfully. The stream block job continues to stream and will complete with an error.</li> <li><b>enospc</b> -- same as <b>stop</b> on ENOSPC, same as <b>report</b> otherwise.</li> <li><b>stop</b> -- for guest operations, stop the virtual machine; for jobs, pause the job</li> <li><b>auto</b> -- inherit the error handling policy of the backend (since: 2.7)</li>
</ul>
<dl> 
<dt><b>Enum MirrorSyncMode (Since: 1.3)</b></dt> 
<dd>An enumeration of possible behaviors for the initial synchronization phase of storage mirroring.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>top</b> -- copies data in the topmost image to the destination</li> <li><b>full</b> -- copies data from all images to the destination</li> <li><b>none</b> -- only copy data written from now on</li> <li><b>incremental</b> -- only copy data described by the dirty bitmap. (since: 2.4)</li> <li><b>bitmap</b> -- only copy data described by the dirty bitmap. Behavior on completion is determined by the <b>BitmapSyncMode</b>. (since: 4.2)</li>
</ul>
<dl> 
<dt><b>Enum BitmapSyncMode (Since: 4.2)</b></dt> 
<dd>An enumeration of possible behaviors for the synchronization of a bitmap when used for data copy operations.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>on-success</b> -- The bitmap is only synced when the operation is successful. This is the behavior always used for incremental backups.</li> <li><b>never</b> -- The bitmap is never synchronized with the operation, and is treated solely as a read-only manifest of blocks to copy.</li> <li><b>always</b> -- The bitmap is always synchronized with the operation, regardless of whether or not the operation was successful.</li>
</ul>
<dl> 
<dt><b>Enum MirrorCopyMode (Since: 3.0)</b></dt> 
<dd>An enumeration whose values tell the mirror block job when to trigger writes to the target.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>background</b> -- copy data in background only.</li> <li><b>write-blocking</b> -- when data is written to the source, write it (synchronously) to the target as well. In addition, data is copied in background just like in <b>background</b> mode.</li>
</ul>
<dl> 
<dt><b>Object BlockJobInfoMirror (Since: 8.2)</b></dt> 
<dd>Information specific to mirror block jobs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>actively-synced</b> (<b>boolean</b>) -- Whether the source is actively synced to the target, i.e. same data and new writes are done synchronously to both.</dd>
</dl>
<dl> 
<dt><b>Object BlockJobInfo (Since: 1.1)</b></dt> 
<dd>Information about a long-running block device operation.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- the job type ('stream' for image streaming)</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- Estimated <b>offset</b> value at the completion of the job. This value can arbitrarily change while the job is running, in both directions.</li> <li><b>offset</b> (<b>int</b>) -- Progress made until now. The unit is arbitrary and the value can only meaningfully be used for the ratio of <b>offset</b> to <b>len</b>. The value is monotonically increasing.</li> <li><b>busy</b> (<b>boolean</b>) -- false if the job is known to be in a quiescent state, with no pending I/O. (Since 1.3)</li> <li><b>paused</b> (<b>boolean</b>) -- whether the job is paused or, if <b>busy</b> is true, will pause itself as soon as possible. (Since 1.3)</li> <li><b>speed</b> (<b>int</b>) -- the rate limit, bytes per second</li> <li><b>io-status</b> (<b>BlockDeviceIoStatus</b>) -- the status of the job (since 1.3)</li> <li><b>ready</b> (<b>boolean</b>) -- true if the job may be completed (since 2.2)</li> <li><b>status</b> (<b>JobStatus</b>) -- Current job state/status (since 2.12)</li> <li><b>auto-finalize</b> (<b>boolean</b>) -- Job will finalize itself when PENDING, moving to the CONCLUDED state. (since 2.12)</li> <li><b>auto-dismiss</b> (<b>boolean</b>) -- Job will dismiss itself when CONCLUDED, and disappear. (since 2.12)</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- Error information if the job did not complete successfully. Not set if the job completed successfully. (since 2.12.1)</li> <li>When <b>type</b> is <b>mirror</b>: The members of <b>BlockJobInfoMirror</b>.</li>
</ul>
<dl> 
<dt><b>Command query-block-jobs (Since: 1.1)</b></dt> 
<dd>Return information about long-running block device operations.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockJobInfo</b><b>]</b> -- a list of job info for each active block job</dd>
</dl>
<dl> 
<dt><b>Command block_resize (Since: 0.14)</b></dt> 
<dd>Resize a block image while a guest is running. <p>Either <b>device</b> or <b>node-name</b> must be set but not both.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- the name of the device to get the image resized</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- graph node name to get the image resized (Since 2.0)</li> <li><b>size</b> (<b>int</b>) -- new image size in bytes</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block_resize&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;scratch&quot;, &quot;size&quot;: 1073741824 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum NewImageMode (Since: 1.1)</b></dt> 
<dd>An enumeration that tells QEMU how to set the backing file path in a new image file.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>existing</b> -- QEMU should look for an existing image file.</li> <li><b>absolute-paths</b> -- QEMU should create a new image with absolute paths for the backing file. If there is no backing file available, the new image will not be backed either.</li>
</ul>
<dl> 
<dt><b>Object BlockdevSnapshotSync</b></dt> 
<dd>Either <b>device</b> or <b>node-name</b> must be set but not both.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- the name of the device to take a snapshot of.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- graph node name to generate the snapshot from (Since 2.0)</li> <li><b>snapshot-file</b> (<b>string</b>) -- the target of the new overlay image. If the file exists, or if it is a device, the overlay will be created in the existing file/device. Otherwise, a new file will be created.</li> <li><b>snapshot-node-name</b> (<b>string</b>, <i>optional</i>) -- the graph node name of the new image (Since 2.0)</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- the format of the overlay image, default is 'qcow2'.</li> <li><b>mode</b> (<b>NewImageMode</b>, <i>optional</i>) -- whether and how QEMU should create a new image, default is 'absolute-paths'.</li>
</ul>
<dl> 
<dt><b>Object BlockdevSnapshot (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- device or node name that will have a snapshot taken.</li> <li><b>overlay</b> (<b>string</b>) -- reference to the existing block device that will become the overlay of <b>node</b>, as part of taking the snapshot. It must not have a current backing file (this can be achieved by passing &quot;backing&quot;: null to <b>blockdev-add</b>).</li>
</ul>
<dl> 
<dt><b>Object BackupPerf (Since: 6.0)</b></dt> 
<dd>Optional parameters for backup. These parameters don't affect functionality, but may significantly affect performance.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>use-copy-range</b> (<b>boolean</b>, <i>optional</i>) -- Use copy offloading. Default false.</li> <li><b>max-workers</b> (<b>int</b>, <i>optional</i>) -- Maximum number of parallel requests for the sustained background copying process. Doesn't influence copy-before-write operations. Default 64.</li> <li><b>max-chunk</b> (<b>int</b>, <i>optional</i>) -- Maximum request length for the sustained background copying process. Doesn't influence copy-before-write operations. 0 means unlimited. If max-chunk is non-zero then it should not be less than job cluster size which is calculated as maximum of target image cluster size and 64k. Default 0.</li> <li><b>min-cluster-size</b> (<b>int</b>, <i>optional</i>) -- Minimum size of blocks used by copy-before-write and background copy operations. Has to be a power of 2. No effect if smaller than the maximum of the target's cluster size and 64 KiB. Default 0. (Since 9.2)</li>
</ul>
<dl> 
<dt><b>Object BackupCommon (Since: 4.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node which should be copied.</li> <li><b>sync</b> (<b>MirrorSyncMode</b>) -- what parts of the disk image should be copied to the destination (all the disk, only the sectors allocated in the topmost image, from a dirty bitmap, or only new I/O).</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second. The default is 0, for unlimited.</li> <li><b>bitmap</b> (<b>string</b>, <i>optional</i>) -- The name of a dirty bitmap to use. Must be present if sync is &quot;bitmap&quot; or &quot;incremental&quot;. Can be present if sync is &quot;full&quot; or &quot;top&quot;. Must not be present otherwise. (Since 2.4 (<b>drive-backup</b>), 3.1 (<b>blockdev-backup</b>))</li> <li><b>bitmap-mode</b> (<b>BitmapSyncMode</b>, <i>optional</i>) -- Specifies the type of data the bitmap should contain after the operation concludes. Must be present if a bitmap was provided, must <b>not</b> be present otherwise. (Since 4.2)</li> <li><b>compress</b> (<b>boolean</b>, <i>optional</i>) -- true to compress data, if the target format supports it. (default: false) (since 2.8)</li> <li><b>on-source-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the source, default 'report'. 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>).</li> <li><b>on-target-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the target, default 'report' (no limitations, since this applies to a different block device than <b>device</b>).</li> <li><b>on-cbw-error</b> (<b>OnCbwError</b>, <i>optional</i>) -- policy defining behavior on I/O errors in copy-before-write jobs; defaults to break-guest-write. (Since 10.1)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 2.12)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 2.12)</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the backup job inserts into the graph above node specified by <b>drive</b>. If this option is not given, a node name is autogenerated. (Since: 4.2)</li> <li><b>discard-source</b> (<b>boolean</b>, <i>optional</i>) -- Discard blocks on source which have already been copied to the target. (Since 9.1)</li> <li><b>x-perf</b> (<b>BackupPerf</b>, <i>optional</i>) -- Performance options. (Since 6.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Member <b>x-perf</b> is experimental.</dd>
</dl>
<p><b>Note:</b></p> <p><b>on-source-error</b> and <b>on-target-error</b> only affect background I/O. If an error occurs during a guest write request, the device's rerror/werror actions will be used.</p><dl> 
<dt><b>Object DriveBackup (Since: 1.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>string</b>) -- the target of the new image. If the file exists, or if it is a device, the existing file/device will be used as the new destination. If it does not exist, a new file will be created.</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- the format of the new destination, default is to probe if <b>mode</b> is 'existing', else the format of the source</li> <li><b>mode</b> (<b>NewImageMode</b>, <i>optional</i>) -- whether and how QEMU should create a new image, default is 'absolute-paths'.</li> <li>The members of <b>BackupCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevBackup (Since: 2.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>string</b>) -- the device name or node-name of the backup target node.</li> <li>The members of <b>BackupCommon</b>.</li>
</ul>
<dl> 
<dt><b>Command blockdev-snapshot-sync (Since: 0.14)</b></dt> 
<dd>Takes a synchronous snapshot of a block device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevSnapshotSync</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot-sync&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;snapshot-file&quot;:
                    &quot;/some/place/my-image&quot;,
                    &quot;format&quot;: &quot;qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-snapshot (Since: 2.5)</b></dt> 
<dd>Takes a snapshot of a block device. <p>Take a snapshot, by installing 'node' as the backing image of 'overlay'. Additionally, if 'node' is associated with a block device, the block device changes to using 'overlay' as its new active image.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevSnapshot</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>allow-write-only-overlay</b> -- If present, the check whether this operation is safe was relaxed so that it can be used to change backing file of a destination of a <b>blockdev-mirror</b>. (since 5.0)</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: { &quot;driver&quot;: &quot;qcow2&quot;,
                    &quot;node-name&quot;: &quot;node1534&quot;,
                    &quot;file&quot;: { &quot;driver&quot;: &quot;file&quot;,
                              &quot;filename&quot;: &quot;hd1.qcow2&quot; },
                    &quot;backing&quot;: null } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;ide-hd0&quot;,
                    &quot;overlay&quot;: &quot;node1534&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command change-backing-file (Since: 2.1)</b></dt> 
<dd>Change the backing file in the image file metadata. This does not cause QEMU to reopen the image file to reparse the backing filename (it may, however, perform a reopen to change permissions from r/o -&gt; r/w -&gt; r/o, if needed). The new backing file string is written into the image file metadata, and the QEMU internal strings are updated.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>image-node-name</b> (<b>string</b>) -- The name of the block driver state node of the image to modify. The &quot;device&quot; argument is used to verify &quot;image-node-name&quot; is in the chain described by &quot;device&quot;.</li> <li><b>device</b> (<b>string</b>) -- The device name or node-name of the root node that owns image-node-name.</li> <li><b>backing-file</b> (<b>string</b>) -- The string to write as the backing file. This string is not validated, so care should be taken when specifying the string or the image chain may not be able to be reopened again.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If &quot;device&quot; does not exist or cannot be determined, DeviceNotFound</dd>
</dl>

<dl> 
<dt><b>Command block-commit (Since: 1.3)</b></dt> 
<dd>Live commit of data from overlay image nodes into backing nodes - i.e., writes data between 'top' and 'base' into 'base'. <p>If top == base, that is an error. If top has no overlays on top of it, or if it is in use by a writer, the job will not be completed by itself. The user needs to complete the job with the <b>job-complete</b> command after getting the ready event. (Since 2.0)</p> <p>If the base image is smaller than top, then the base image will be resized to be the same size as top. If top is smaller than the base image, the base will not be truncated. If you want the base image size to match the size of the smaller top, you can safely truncate it yourself once the commit operation successfully completes.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node</li> <li><b>base-node</b> (<b>string</b>, <i>optional</i>) -- The node name of the backing image to write data into. If not specified, this is the deepest backing image. (since: 3.1)</li> <li><b>base</b> (<b>string</b>, <i>optional</i>) -- Same as <b>base-node</b>, except that it is a file name rather than a node name. This must be the exact filename string that was used to open the node; other strings, even if addressing the same file, are not accepted</li> <li><b>top-node</b> (<b>string</b>, <i>optional</i>) -- The node name of the backing image within the image chain which contains the topmost data to be committed down. If not specified, this is the active layer. (since: 3.1)</li> <li><b>top</b> (<b>string</b>, <i>optional</i>) -- Same as <b>top-node</b>, except that it is a file name rather than a node name. This must be the exact filename string that was used to open the node; other strings, even if addressing the same file, are not accepted</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- <p>The backing file string to write into the overlay image of 'top'. If 'top' does not have an overlay image, or if 'top' is in use by a writer, specifying a backing file string is an error.</p> <p>This filename is not validated. If a pathname string is such that it cannot be resolved by QEMU, that means that subsequent QMP or HMP commands must use node-names for the image in question, as filename lookup methods will fail.</p> <p>If not specified, QEMU will automatically determine the backing file string to use, or error out if there is no obvious choice. Care should be taken when specifying the string, to specify a valid filename or protocol. (Since 2.1)</p>  </li> <li><b>backing-mask-protocol</b> (<b>boolean</b>, <i>optional</i>) -- If true, replace any protocol mentioned in the 'backing file format' with 'raw', rather than storing the protocol name as the backing format. Can be used even when no image header will be updated (default false; since 9.0).</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>on-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error. 'ignore' means that the request should be retried. (default: report; since: 5.0)</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the commit job inserts into the graph above <b>top</b>. If this option is not given, a node name is autogenerated. (Since: 2.9)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Members <b>base</b> and <b>top</b> are deprecated. Use <b>base-node</b> and <b>top-node</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> does not exist, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-commit&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;virtio0&quot;,
                    &quot;top&quot;: &quot;/tmp/snap1.qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command drive-backup (Since: 1.6)</b></dt> 
<dd>This command is deprecated. <p>Start a point-in-time copy of a block device to a new destination. The status of ongoing <b>drive-backup</b> operations can be checked with <b>query-block-jobs</b> where the <b>BlockJobInfo</b>.type field has the value 'backup'. The operation can be stopped before it has completed using the <b>job-cancel</b> or <b>block-job-cancel</b> command.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>DriveBackup</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>blockdev-backup</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;drive-backup&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;drive0&quot;,
                    &quot;sync&quot;: &quot;full&quot;,
                    &quot;target&quot;: &quot;backup.img&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-backup (Since: 2.3)</b></dt> 
<dd>Start a point-in-time copy of a block device to a new destination. The status of ongoing <b>blockdev-backup</b> operations can be checked with <b>query-block-jobs</b> where the <b>BlockJobInfo</b>.type field has the value 'backup'. The operation can be stopped before it has completed using the <b>job-cancel</b> or <b>block-job-cancel</b> command.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevBackup</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-backup&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;src-id&quot;,
                    &quot;sync&quot;: &quot;full&quot;,
                    &quot;target&quot;: &quot;tgt-id&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command query-named-block-nodes (Since: 2.0)</b></dt> 
<dd>Get the named block driver list</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>flat</b> (<b>boolean</b>, <i>optional</i>) -- Omit the nested data about backing image (&quot;backing-image&quot; key) if true. Default is false (Since 5.0)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockDeviceInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-named-block-nodes&quot; }
&lt;- { &quot;return&quot;: [ { &quot;ro&quot;:false,
                   &quot;drv&quot;:&quot;qcow2&quot;,
                   &quot;encrypted&quot;:false,
                   &quot;file&quot;:&quot;disks/test.qcow2&quot;,
                   &quot;node-name&quot;: &quot;my-node&quot;,
                   &quot;backing_file_depth&quot;:1,
                   &quot;detect_zeroes&quot;:&quot;off&quot;,
                   &quot;bps&quot;:1000000,
                   &quot;bps_rd&quot;:0,
                   &quot;bps_wr&quot;:0,
                   &quot;iops&quot;:1000000,
                   &quot;iops_rd&quot;:0,
                   &quot;iops_wr&quot;:0,
                   &quot;bps_max&quot;: 8000000,
                   &quot;bps_rd_max&quot;: 0,
                   &quot;bps_wr_max&quot;: 0,
                   &quot;iops_max&quot;: 0,
                   &quot;iops_rd_max&quot;: 0,
                   &quot;iops_wr_max&quot;: 0,
                   &quot;iops_size&quot;: 0,
                   &quot;write_threshold&quot;: 0,
                   &quot;image&quot;:{
                      &quot;filename&quot;:&quot;disks/test.qcow2&quot;,
                      &quot;format&quot;:&quot;qcow2&quot;,
                      &quot;virtual-size&quot;:2048000,
                      &quot;backing_file&quot;:&quot;base.qcow2&quot;,
                      &quot;full-backing-filename&quot;:&quot;disks/base.qcow2&quot;,
                      &quot;backing-filename-format&quot;:&quot;qcow2&quot;,
                      &quot;snapshots&quot;:[
                         {
                            &quot;id&quot;: &quot;1&quot;,
                            &quot;name&quot;: &quot;snapshot1&quot;,
                            &quot;vm-state-size&quot;: 0,
                            &quot;date-sec&quot;: 10000200,
                            &quot;date-nsec&quot;: 12,
                            &quot;vm-clock-sec&quot;: 206,
                            &quot;vm-clock-nsec&quot;: 30
                         }
                      ],
                      &quot;backing-image&quot;:{
                          &quot;filename&quot;:&quot;disks/base.qcow2&quot;,
                          &quot;format&quot;:&quot;qcow2&quot;,
                          &quot;virtual-size&quot;:2048000
                      }
                   } } ] }
</pre>
<dl> 
<dt><b>Enum XDbgBlockGraphNodeType (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>block-backend</b> -- corresponds to BlockBackend</li> <li><b>block-job</b> -- corresponds to BlockJob</li> <li><b>block-driver</b> -- corresponds to BlockDriverState</li>
</ul>
<dl> 
<dt><b>Object XDbgBlockGraphNode (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>int</b>) -- Block graph node identifier. This <b>id</b> is generated only for <b>x-debug-query-block-graph</b> and does not relate to any other identifiers in QEMU.</li> <li><b>type</b> (<b>XDbgBlockGraphNodeType</b>) -- Type of graph node. Can be one of block-backend, block-job or block-driver-state.</li> <li><b>name</b> (<b>string</b>) -- Human readable name of the node. Corresponds to node-name for block-driver-state nodes; is not guaranteed to be unique in the whole graph (with block-jobs and block-backends).</li>
</ul>
<dl> 
<dt><b>Enum BlockPermission (Since: 4.0)</b></dt> 
<dd>Enum of base block permissions.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>consistent-read</b> -- A user that has the &quot;permission&quot; of consistent reads is guaranteed that their view of the contents of the block device is complete and self-consistent, representing the contents of a disk at a specific point. For most block devices (including their backing files) this is true, but the property cannot be maintained in a few situations like for intermediate nodes of a commit block job.</li> <li><b>write</b> -- This permission is required to change the visible disk contents.</li> <li><b>write-unchanged</b> -- This permission (which is weaker than BLK_PERM_WRITE) is both enough and required for writes to the block node when the caller promises that the visible disk content doesn't change. As the BLK_PERM_WRITE permission is strictly stronger, either is sufficient to perform an unchanging write.</li> <li><b>resize</b> -- This permission is required to change the size of a block node.</li>
</ul>
<dl> 
<dt><b>Object XDbgBlockGraphEdge (Since: 4.0)</b></dt> 
<dd>Block Graph edge description for <b>x-debug-query-block-graph</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>parent</b> (<b>int</b>) -- parent id</li> <li><b>child</b> (<b>int</b>) -- child id</li> <li><b>name</b> (<b>string</b>) -- name of the relation (examples are 'file' and 'backing')</li> <li><b>perm</b> (<b>[</b><b>BlockPermission</b><b>]</b>) -- granted permissions for the parent operating on the child</li> <li><b>shared-perm</b> (<b>[</b><b>BlockPermission</b><b>]</b>) -- permissions that can still be granted to other users of the child while it is still attached to this parent</li>
</ul>
<dl> 
<dt><b>Object XDbgBlockGraph (Since: 4.0)</b></dt> 
<dd>Block Graph - list of nodes and list of edges.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>nodes</b> (<b>[</b><b>XDbgBlockGraphNode</b><b>]</b>) -- Not documented</li> <li><b>edges</b> (<b>[</b><b>XDbgBlockGraphEdge</b><b>]</b>) -- Not documented</li>
</ul>
<dl> 
<dt><b>Command x-debug-query-block-graph (Since: 4.0)</b></dt> 
<dd>This command is unstable/experimental. <p>Get the block graph.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>XDbgBlockGraph</b></dd> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Command drive-mirror (Since: 1.3)</b></dt> 
<dd>Start mirroring a block device's writes to a new destination. target specifies the target of the new image. If the file exists, or if it is a device, it will be used as the new destination for writes. If it does not exist, a new file will be created. <b>format</b> specifies the format of the mirror image, default is to probe if mode='existing', else the format of the source.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>DriveMirror</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;drive-mirror&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;target&quot;: &quot;/some/place/my-image&quot;,
                    &quot;sync&quot;: &quot;full&quot;,
                    &quot;format&quot;: &quot;qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object DriveMirror (Since: 1.3)</b></dt> 
<dd>A set of parameters describing drive mirror setup.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node whose writes should be mirrored.</li> <li><b>target</b> (<b>string</b>) -- the target of the new image. If the file exists, or if it is a device, the existing file/device will be used as the new destination. If it does not exist, a new file will be created.</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- the format of the new destination, default is to probe if <b>mode</b> is 'existing', else the format of the source</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- the new block driver state node name in the graph (Since 2.1)</li> <li><b>replaces</b> (<b>string</b>, <i>optional</i>) -- with sync=full graph node name to be replaced by the new image when a whole image copy is done. This can be used to repair broken Quorum files. By default, <b>device</b> is replaced, although implicitly created filters on it are kept. (Since 2.1)</li> <li><b>mode</b> (<b>NewImageMode</b>, <i>optional</i>) -- whether and how QEMU should create a new image, default is 'absolute-paths'.</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>sync</b> (<b>MirrorSyncMode</b>) -- what parts of the disk image should be copied to the destination (all the disk, only the sectors allocated in the topmost image, or only new I/O).</li> <li><b>granularity</b> (<b>int</b>, <i>optional</i>) -- granularity of the dirty bitmap, default is 64K if the image format doesn't have clusters, 4K if the clusters are smaller than that, else the cluster size. Must be a power of 2 between 512 and 64M (since 1.4).</li> <li><b>buf-size</b> (<b>int</b>, <i>optional</i>) -- maximum amount of data in flight from source to target (since 1.4).</li> <li><b>on-source-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the source, default 'report'. 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>).</li> <li><b>on-target-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the target, default 'report' (no limitations, since this applies to a different block device than <b>device</b>).</li> <li><b>unmap</b> (<b>boolean</b>, <i>optional</i>) -- Whether to try to unmap target sectors where source has only zero. If true, and target unallocated sectors will read as zero, target image sectors will be unmapped; otherwise, zeroes will be written. Both will result in identical contents. Default is true. (Since 2.4)</li> <li><b>copy-mode</b> (<b>MirrorCopyMode</b>, <i>optional</i>) -- when to copy data to the destination; defaults to 'background' (Since: 3.0)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyBitmap (Since: 2.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- name of device/node which the bitmap is tracking</li> <li><b>name</b> (<b>string</b>) -- name of the dirty bitmap</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyBitmapAdd (Since: 2.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- name of device/node which the bitmap is tracking</li> <li><b>name</b> (<b>string</b>) -- name of the dirty bitmap (must be less than 1024 bytes)</li> <li><b>granularity</b> (<b>int</b>, <i>optional</i>) -- the bitmap granularity, default is 64k for <b>block-dirty-bitmap-add</b></li> <li><b>persistent</b> (<b>boolean</b>, <i>optional</i>) -- the bitmap is persistent, i.e. it will be saved to the corresponding block device image file on its close. For now only Qcow2 disks support persistent bitmaps. Default is false for <b>block-dirty-bitmap-add</b>. (Since: 2.10)</li> <li><b>disabled</b> (<b>boolean</b>, <i>optional</i>) -- the bitmap is created in the disabled state, which means that it will not track drive changes. The bitmap may be enabled with <b>block-dirty-bitmap-enable</b>. Default is false. (Since: 4.0)</li>
</ul>
<dl> 
<dt><b>Alternate BlockDirtyBitmapOrStr (Since: 4.1)</b></dt> 

</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>local</b> (<b>string</b>) -- name of the bitmap, attached to the same node as target bitmap.</li> <li><b>external</b> (<b>BlockDirtyBitmap</b>) -- bitmap with specified node</li>
</ul>
<dl> 
<dt><b>Object BlockDirtyBitmapMerge (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>string</b>) -- name of device/node which the <b>target</b> bitmap is tracking</li> <li><b>target</b> (<b>string</b>) -- name of the destination dirty bitmap</li> <li><b>bitmaps</b> (<b>[</b><b>BlockDirtyBitmapOrStr</b><b>]</b>) -- name(s) of the source dirty bitmap(s) at <b>node</b> and/or fully specified <b>BlockDirtyBitmap</b> elements. The latter are supported since 4.1.</li>
</ul>
<dl> 
<dt><b>Command block-dirty-bitmap-add (Since: 2.4)</b></dt> 
<dd>Create a dirty bitmap with a name on the node, and start tracking the writes.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmapAdd</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device or node, DeviceNotFound</li> <li>If <b>name</b> is already taken, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-add&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-remove (Since: 2.4)</b></dt> 
<dd>Stop write tracking and remove the dirty bitmap that was created with <b>block-dirty-bitmap-add</b>. If the bitmap is persistent, remove it from its storage too.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device or node, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li> <li>if <b>name</b> is frozen by an operation, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-remove&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-clear (Since: 2.4)</b></dt> 
<dd>Clear (reset) a dirty bitmap on the device, so that an incremental backup from this point in time forward will only backup clusters modified after this clear operation.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-clear&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-enable (Since: 4.0)</b></dt> 
<dd>Enables a dirty bitmap so that it will begin tracking disk changes.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-enable&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-disable (Since: 4.0)</b></dt> 
<dd>Disables a dirty bitmap so that it will stop tracking disk changes.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-disable&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;name&quot;: &quot;bitmap0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-dirty-bitmap-merge (Since: 4.0)</b></dt> 
<dd>Merge dirty bitmaps listed in <b>bitmaps</b> to the <b>target</b> dirty bitmap. Dirty bitmaps in <b>bitmaps</b> will be unchanged, except if it also appears as the <b>target</b> bitmap. Any bits already set in <b>target</b> will still be set after the merge, i.e., this operation does not clear the target. On error, <b>target</b> is unchanged. <p>The resulting bitmap will count as dirty any clusters that were dirty in any of the source bitmaps. This can be used to achieve backup checkpoints, or in simpler usages, to copy bitmaps.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmapMerge</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If any bitmap in <b>bitmaps</b> or <b>target</b> is not found, GenericError</li> <li>If any of the bitmaps have different sizes or granularities, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-dirty-bitmap-merge&quot;,
     &quot;arguments&quot;: { &quot;node&quot;: &quot;drive0&quot;, &quot;target&quot;: &quot;bitmap0&quot;,
                    &quot;bitmaps&quot;: [&quot;bitmap1&quot;] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object BlockDirtyBitmapSha256 (Since: 2.10)</b></dt> 
<dd>SHA256 hash of dirty bitmap data</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sha256</b> (<b>string</b>) -- ASCII representation of SHA256 bitmap hash</dd>
</dl>
<dl> 
<dt><b>Command x-debug-block-dirty-bitmap-sha256 (Since: 2.10)</b></dt> 
<dd>This command is unstable/experimental. <p>Get bitmap SHA256.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockDirtyBitmap</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>BlockDirtyBitmapSha256</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>node</b> is not a valid block device, DeviceNotFound</li> <li>If <b>name</b> is not found or if hashing has failed, GenericError</li>
</ul>

<dl> 
<dt><b>Command blockdev-mirror (Since: 2.6)</b></dt> 
<dd>Start mirroring a block device's writes to a new destination.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- The device name or node-name of a root node whose writes should be mirrored.</li> <li><b>target</b> (<b>string</b>) -- the id or node-name of the block device to mirror to. This mustn't be attached to guest.</li> <li><b>replaces</b> (<b>string</b>, <i>optional</i>) -- with sync=full graph node name to be replaced by the new image when a whole image copy is done. This can be used to repair broken Quorum files. By default, <b>device</b> is replaced, although implicitly created filters on it are kept.</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>sync</b> (<b>MirrorSyncMode</b>) -- what parts of the disk image should be copied to the destination (all the disk, only the sectors allocated in the topmost image, or only new I/O).</li> <li><b>granularity</b> (<b>int</b>, <i>optional</i>) -- granularity of the dirty bitmap, default is 64K if the image format doesn't have clusters, 4K if the clusters are smaller than that, else the cluster size. Must be a power of 2 between 512 and 64M</li> <li><b>buf-size</b> (<b>int</b>, <i>optional</i>) -- maximum amount of data in flight from source to target</li> <li><b>on-source-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the source, default 'report'. 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>).</li> <li><b>on-target-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error on the target, default 'report' (no limitations, since this applies to a different block device than <b>device</b>).</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the mirror job inserts into the graph above <b>device</b>. If this option is not given, a node name is autogenerated. (Since: 2.9)</li> <li><b>copy-mode</b> (<b>MirrorCopyMode</b>, <i>optional</i>) -- when to copy data to the destination; defaults to 'background' (Since: 3.0)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li> <li><b>target-is-zero</b> (<b>boolean</b>, <i>optional</i>) -- Assume the destination reads as all zeroes before the mirror started. Setting this to true can speed up the mirror. Setting this to true when the destination is not actually all zero can corrupt the destination. (Since 10.1)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-mirror&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;target&quot;: &quot;target0&quot;,
                    &quot;sync&quot;: &quot;full&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object BlockIOThrottle (Since: 1.1)</b></dt> 
<dd>A set of parameters describing block throttling.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- Block device name</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- The name or QOM path of the guest device (since: 2.8)</li> <li><b>bps</b> (<b>int</b>) -- total throughput limit in bytes per second</li> <li><b>bps_rd</b> (<b>int</b>) -- read throughput limit in bytes per second</li> <li><b>bps_wr</b> (<b>int</b>) -- write throughput limit in bytes per second</li> <li><b>iops</b> (<b>int</b>) -- total I/O operations per second</li> <li><b>iops_rd</b> (<b>int</b>) -- read I/O operations per second</li> <li><b>iops_wr</b> (<b>int</b>) -- write I/O operations per second</li> <li><b>bps_max</b> (<b>int</b>, <i>optional</i>) -- total throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_rd_max</b> (<b>int</b>, <i>optional</i>) -- read throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>bps_wr_max</b> (<b>int</b>, <i>optional</i>) -- write throughput limit during bursts, in bytes (Since 1.7)</li> <li><b>iops_max</b> (<b>int</b>, <i>optional</i>) -- total I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_rd_max</b> (<b>int</b>, <i>optional</i>) -- read I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>iops_wr_max</b> (<b>int</b>, <i>optional</i>) -- write I/O operations per second during bursts, in bytes (Since 1.7)</li> <li><b>bps_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_max</b> burst period, in seconds. It must only be set if <b>bps_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>bps_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_rd_max</b> burst period, in seconds. It must only be set if <b>bps_rd_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>bps_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>bps_wr_max</b> burst period, in seconds. It must only be set if <b>bps_wr_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops</b> burst period, in seconds. It must only be set if <b>iops_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_rd_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_rd_max</b> burst period, in seconds. It must only be set if <b>iops_rd_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_wr_max_length</b> (<b>int</b>, <i>optional</i>) -- maximum length of the <b>iops_wr_max</b> burst period, in seconds. It must only be set if <b>iops_wr_max</b> is set as well. Defaults to 1. (Since 2.6)</li> <li><b>iops_size</b> (<b>int</b>, <i>optional</i>) -- an I/O size in bytes (Since 1.7)</li> <li><b>group</b> (<b>string</b>, <i>optional</i>) -- throttle group name (Since 2.4)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>device</b> is deprecated. Use <b>id</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object ThrottleLimits (Since: 2.11)</b></dt> 
<dd>Limit parameters for throttling. Since some limit combinations are illegal, limits should always be set in one transaction. All fields are optional. When setting limits, if a field is missing the current value is not changed.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>iops-total</b> (<b>int</b>, <i>optional</i>) -- limit total I/O operations per second</li> <li><b>iops-total-max</b> (<b>int</b>, <i>optional</i>) -- I/O operations burst</li> <li><b>iops-total-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the iops-total-max burst period, in seconds. It must only be set if <b>iops-total-max</b> is set as well.</li> <li><b>iops-read</b> (<b>int</b>, <i>optional</i>) -- limit read operations per second</li> <li><b>iops-read-max</b> (<b>int</b>, <i>optional</i>) -- I/O operations read burst</li> <li><b>iops-read-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the iops-read-max burst period, in seconds. It must only be set if <b>iops-read-max</b> is set as well.</li> <li><b>iops-write</b> (<b>int</b>, <i>optional</i>) -- limit write operations per second</li> <li><b>iops-write-max</b> (<b>int</b>, <i>optional</i>) -- I/O operations write burst</li> <li><b>iops-write-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the iops-write-max burst period, in seconds. It must only be set if <b>iops-write-max</b> is set as well.</li> <li><b>bps-total</b> (<b>int</b>, <i>optional</i>) -- limit total bytes per second</li> <li><b>bps-total-max</b> (<b>int</b>, <i>optional</i>) -- total bytes burst</li> <li><b>bps-total-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the bps-total-max burst period, in seconds. It must only be set if <b>bps-total-max</b> is set as well.</li> <li><b>bps-read</b> (<b>int</b>, <i>optional</i>) -- limit read bytes per second</li> <li><b>bps-read-max</b> (<b>int</b>, <i>optional</i>) -- total bytes read burst</li> <li><b>bps-read-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the bps-read-max burst period, in seconds. It must only be set if <b>bps-read-max</b> is set as well.</li> <li><b>bps-write</b> (<b>int</b>, <i>optional</i>) -- limit write bytes per second</li> <li><b>bps-write-max</b> (<b>int</b>, <i>optional</i>) -- total bytes write burst</li> <li><b>bps-write-max-length</b> (<b>int</b>, <i>optional</i>) -- length of the bps-write-max burst period, in seconds. It must only be set if <b>bps-write-max</b> is set as well.</li> <li><b>iops-size</b> (<b>int</b>, <i>optional</i>) -- when limiting by iops max size of an I/O in bytes</li>
</ul>
<dl> 
<dt><b>Object ThrottleGroupProperties (Since: 2.11)</b></dt> 
<dd>Properties for throttle-group objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>limits</b> (<b>ThrottleLimits</b>, <i>optional</i>) -- limits to apply for this throttle group</li> <li><b>x-iops-total</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-total-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-total-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-read</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-read-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-read-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-write</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-write-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-write-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-total</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-total-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-total-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-read</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-read-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-read-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-write</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-write-max</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-bps-write-max-length</b> (<b>int</b>, <i>optional</i>) -- Not documented</li> <li><b>x-iops-size</b> (<b>int</b>, <i>optional</i>) -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- All members starting with x- are aliases for the same key without x- in the <b>limits</b> object. This is not a stable interface and may be removed or changed incompatibly in the future. Use <b>limits</b> for a supported stable interface.</dd>
</dl>
<dl> 
<dt><b>Command block-stream (Since: 1.1)</b></dt> 
<dd>Copy data from a backing file into a block device. <p>The block streaming operation is performed in the background until the entire backing file has been copied. This command returns immediately once streaming has started. The status of ongoing block streaming operations can be checked with <b>query-block-jobs</b>. The operation can be stopped before it has completed using the <b>job-cancel</b> or <b>block-job-cancel</b> command.</p> <p>The node that receives the data is called the top image, can be located in any part of the chain (but always above the base image; see below) and can be specified using its device or node name. Earlier QEMU versions only allowed 'device' to name the top level node; presence of the 'base-node' parameter during introspection can be used as a witness of the enhanced semantics of 'device'.</p> <p>If a base file is specified then sectors are not copied from that base file and its backing chain. This can be used to stream a subset of the backing file chain instead of flattening the entire image. When streaming completes the image file will have the base file as its backing file, unless that node was changed while the job was running. In that case, base's parent's backing (or filtered, whichever exists) child (i.e., base at the beginning of the job) will be the new backing file.</p> <p>On successful completion the image file is updated to drop the backing file and the <b>BLOCK_JOB_COMPLETED</b> event is emitted.</p> <p>In case <b>device</b> is a filter node, <b>block-stream</b> modifies the first non-filter overlay node below it to point to the new backing node instead of modifying <b>device</b> itself.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>, <i>optional</i>) -- identifier for the newly-created block job. If omitted, the device name will be used. (Since 2.7)</li> <li><b>device</b> (<b>string</b>) -- the device or node name of the top image</li> <li><b>base</b> (<b>string</b>, <i>optional</i>) -- the common backing file name. It cannot be set if <b>base-node</b> or <b>bottom</b> is also set.</li> <li><b>base-node</b> (<b>string</b>, <i>optional</i>) -- the node name of the backing file. It cannot be set if <b>base</b> or <b>bottom</b> is also set. (Since 2.8)</li> <li><b>bottom</b> (<b>string</b>, <i>optional</i>) -- the last node in the chain that should be streamed into top. It cannot be set if <b>base</b> or <b>base-node</b> is also set. It cannot be filter node. (Since 6.0)</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- <p>The backing file string to write into the top image. This filename is not validated.</p> <p>If a pathname string is such that it cannot be resolved by QEMU, that means that subsequent QMP or HMP commands must use node-names for the image in question, as filename lookup methods will fail.</p> <p>If not specified, QEMU will automatically determine the backing file string to use, or error out if there is no obvious choice. Care should be taken when specifying the string, to specify a valid filename or protocol. (Since 2.1)</p>  </li> <li><b>backing-mask-protocol</b> (<b>boolean</b>, <i>optional</i>) -- If true, replace any protocol mentioned in the 'backing file format' with 'raw', rather than storing the protocol name as the backing format. Can be used even when no image header will be updated (default false; since 9.0).</li> <li><b>speed</b> (<b>int</b>, <i>optional</i>) -- the maximum speed, in bytes per second</li> <li><b>on-error</b> (<b>BlockdevOnError</b>, <i>optional</i>) -- the action to take on an error (default report). 'stop' and 'enospc' can only be used if the block device supports io-status (see <b>BlockInfo</b>). (Since 1.3)</li> <li><b>filter-node-name</b> (<b>string</b>, <i>optional</i>) -- the node name that should be assigned to the filter driver that the stream job inserts into the graph above <b>device</b>. If this option is not given, a node name is autogenerated. (Since: 6.0)</li> <li><b>auto-finalize</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a PENDING state after it has finished its work, waiting for <b>job-finalize</b> before making any block graph changes. When true, this job will automatically perform its abort or commit actions. Defaults to true. (Since 3.1)</li> <li><b>auto-dismiss</b> (<b>boolean</b>, <i>optional</i>) -- When false, this job will wait in a CONCLUDED state after it has completely ceased all work, and awaits <b>job-dismiss</b>. When true, this job will automatically disappear without user intervention. Defaults to true. (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> does not exist, DeviceNotFound.</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-stream&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;virtio0&quot;,
                    &quot;base&quot;: &quot;/tmp/master.qcow2&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-job-set-speed (Since: 1.1)</b></dt> 
<dd>Set maximum speed for a background block operation. <p>This command can only be issued when there is an active block job.</p> <p>Throttling can be disabled by setting the speed to 0.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</li> <li><b>speed</b> (<b>int</b>) -- the maximum speed, in bytes per second, or 0 for unlimited. Defaults to 0.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-cancel (Since: 1.1)</b></dt> 
<dd>Stop an active background block operation. <p>This command returns immediately after marking the active background block operation for cancellation. It is an error to call this command if no operation is in progress.</p> <p>The operation will cancel as soon as possible and then emit the <b>BLOCK_JOB_CANCELLED</b> event. Before that happens the job is still visible when enumerated using <b>query-block-jobs</b>.</p> <p>Note that if you issue <b>block-job-cancel</b> after <b>drive-mirror</b> has indicated (via the event <b>BLOCK_JOB_READY</b>) that the source and destination are synchronized, then the event triggered by this command changes to <b>BLOCK_JOB_COMPLETED</b>, to indicate that the mirroring has ended and the destination now has a point-in-time copy tied to the time of the cancellation.</p> <p>For streaming, the image file retains its backing file unless the streaming operation happens to complete just as it is being cancelled. A new streaming operation can be started at a later time to finish copying all data from the backing file.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- If true, and the job has already emitted the event <b>BLOCK_JOB_READY</b>, abandon the job immediately (even if it is paused) instead of waiting for the destination to complete its final synchronization (since 1.3)</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-pause (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Pause an active background block operation.</p> <p>This command returns immediately after marking the active job for pausing. Pausing an already paused job is an error.</p> <p>The job will pause as soon as possible, which means transitioning into the PAUSED state if it was RUNNING, or into STANDBY if it was READY. The corresponding <b>JOB_STATUS_CHANGE</b> event will be emitted.</p> <p>Cancelling a paused job automatically resumes it.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-pause</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-resume (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Resume an active background block operation.</p> <p>This command returns immediately after resuming a paused job. Resuming an already running job is an error.</p> <p>This command also clears the error status of the job.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-resume</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-complete (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Manually trigger completion of an active job in the READY or STANDBY state. Completing the job in any other state is an error.</p> <p>This is supported only for drive mirroring, where it also switches the device to write to the target path only. Note that drive mirroring includes <b>drive-mirror</b>, <b>blockdev-mirror</b> and <b>block-commit</b> job (only in case of &quot;active commit&quot;, when the node being committed is used by the guest). The ability to complete is signaled with a <b>BLOCK_JOB_READY</b> event.</p> <p>This command completes an active background block operation synchronously. The ordering of this command's return with the <b>BLOCK_JOB_COMPLETED</b> event is not defined. Note that if an I/O error occurs during the processing of this command: 1) the command itself will fail; 2) the error will be processed according to the rerror/werror arguments that were specified when starting the operation.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device</b> (<b>string</b>) -- The job identifier. This used to be a device name (hence the name of the parameter), but since QEMU 2.7 it can have other values.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-complete</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no background operation is active on this device, DeviceNotActive</dd>
</dl>

<dl> 
<dt><b>Command block-job-dismiss (Since: 2.12)</b></dt> 
<dd>This command is deprecated. <p>Deletes a job that is in the CONCLUDED state. This command only needs to be run explicitly for jobs that don't have automatic dismiss enabled. In turn, automatic dismiss may be enabled only for jobs that have <b>auto-dismiss</b> option, which are <b>drive-backup</b>, <b>blockdev-backup</b>, <b>drive-mirror</b>, <b>blockdev-mirror</b>, <b>block-commit</b> and <b>block-stream</b>. <b>auto-dismiss</b> is enabled by default for these jobs.</p> <p>This command will refuse to operate on any job that has not yet reached its terminal state, CONCLUDED. For jobs that make use of the <b>BLOCK_JOB_READY</b> event, <b>job-cancel</b>, <b>block-job-cancel</b> or <b>job-complete</b> will still need to be used as appropriate.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-dismiss</b> instead.</dd>
</dl>
<dl> 
<dt><b>Command block-job-finalize (Since: 2.12)</b></dt> 
<dd>This command is deprecated. <p>Instructs all jobs in a transaction (or a single job if it is not part of any transaction) to finalize any graph changes and do any necessary cleanup. This command requires that all involved jobs are in the PENDING state.</p> <p>For jobs in a transaction, instructing one job to finalize will force ALL jobs in the transaction to finalize, so it is only necessary to instruct a single member job to finalize.</p> <p>The command is applicable only to jobs which have <b>auto-finalize</b> option and only when this option is set to false.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The job identifier.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>job-finalize</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object BlockJobChangeOptionsMirror (Since: 8.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>copy-mode</b> (<b>MirrorCopyMode</b>) -- Switch to this copy mode. Currently, only the switch from 'background' to 'write-blocking' is implemented.</dd>
</dl>
<dl> 
<dt><b>Object BlockJobChangeOptions (Since: 8.2)</b></dt> 
<dd>Block job options that can be changed after job creation.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The job identifier</li> <li><b>type</b> (<b>JobType</b>) -- The job type</li> <li>When <b>type</b> is <b>mirror</b>: The members of <b>BlockJobChangeOptionsMirror</b>.</li>
</ul>
<dl> 
<dt><b>Command block-job-change (Since: 8.2)</b></dt> 
<dd>Change the block job's options.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockJobChangeOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Enum BlockdevDiscardOptions (Since: 2.9)</b></dt> 
<dd>Determines how to handle discard requests.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ignore</b> -- Ignore the request</li> <li><b>unmap</b> -- Forward as an unmap request</li>
</ul>
<dl> 
<dt><b>Enum BlockdevDetectZeroesOptions (Since: 2.1)</b></dt> 
<dd>Describes the operation mode for the automatic conversion of plain zero writes by the OS to driver specific optimized zero write commands.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- Disabled (default)</li> <li><b>on</b> -- Enabled</li> <li><b>unmap</b> -- Enabled and even try to unmap blocks if possible. This requires also that <b>BlockdevDiscardOptions</b> is set to unmap for this device.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevAioOptions (Since: 2.9)</b></dt> 
<dd>Selects the AIO backend to handle I/O requests</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>threads</b> -- Use QEMU's thread pool</li> <li><b>native</b> -- Use native AIO backend (only Linux and Windows)</li> <li><b>io_uring</b> -- Use linux io_uring (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCacheOptions (Since: 2.9)</b></dt> 
<dd>Includes cache-related options for block devices</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>direct</b> (<b>boolean</b>, <i>optional</i>) -- enables use of O_DIRECT (bypass the host page cache; default: false)</li> <li><b>no-flush</b> (<b>boolean</b>, <i>optional</i>) -- ignore any flush requests for the device (default: false)</li>
</ul>
<dl> 
<dt><b>Enum BlockdevDriver (Since: 2.9)</b></dt> 
<dd>Drivers that are supported in block device operations.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>throttle</b> -- Since 2.11</li> <li><b>nvme</b> -- Since 2.12</li> <li><b>copy-on-read</b> -- Since 3.0</li> <li><b>blklogwrites</b> -- Since 3.0</li> <li><b>blkreplay</b> -- Since 4.2</li> <li><b>compress</b> -- Since 5.0</li> <li><b>copy-before-write</b> -- Since 6.2</li> <li><b>snapshot-access</b> -- Since 7.0</li> <li><b>blkdebug</b> -- Not documented</li> <li><b>blkverify</b> -- Not documented</li> <li><b>bochs</b> -- Not documented</li> <li><b>cloop</b> -- Not documented</li> <li><b>dmg</b> -- Not documented</li> <li><b>file</b> -- Not documented</li> <li><b>ftp</b> -- Not documented</li> <li><b>ftps</b> -- Not documented</li> <li><b>gluster</b> -- Not documented</li> <li><b>host_cdrom</b> -- Not documented</li> <li><b>host_device</b> -- Not documented</li> <li><b>http</b> -- Not documented</li> <li><b>https</b> -- Not documented</li> <li><b>io_uring</b> -- Not documented</li> <li><b>iscsi</b> -- Not documented</li> <li><b>luks</b> -- Not documented</li> <li><b>nbd</b> -- Not documented</li> <li><b>nfs</b> -- Not documented</li> <li><b>null-aio</b> -- Not documented</li> <li><b>null-co</b> -- Not documented</li> <li><b>nvme-io_uring</b> -- Not documented</li> <li><b>parallels</b> -- Not documented</li> <li><b>preallocate</b> -- Not documented</li> <li><b>qcow</b> -- Not documented</li> <li><b>qcow2</b> -- Not documented</li> <li><b>qed</b> -- Not documented</li> <li><b>quorum</b> -- Not documented</li> <li><b>raw</b> -- Not documented</li> <li><b>rbd</b> -- Not documented</li> <li><b>replication</b> -- Not documented</li> <li><b>ssh</b> -- Not documented</li> <li><b>vdi</b> -- Not documented</li> <li><b>vhdx</b> -- Not documented</li> <li><b>virtio-blk-vfio-pci</b> -- Not documented</li> <li><b>virtio-blk-vhost-user</b> -- Not documented</li> <li><b>virtio-blk-vhost-vdpa</b> -- Not documented</li> <li><b>vmdk</b> -- Not documented</li> <li><b>vpc</b> -- Not documented</li> <li><b>vvfat</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>gluster</b> is deprecated because GlusterFS development ceased.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsFile (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the file backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- path to the image file</li> <li><b>pr-manager</b> (<b>string</b>, <i>optional</i>) -- the id for the object that will handle persistent reservations for this device (default: none, forward the commands via SG_IO; since 2.11)</li> <li><b>aio</b> (<b>BlockdevAioOptions</b>, <i>optional</i>) -- AIO backend (default: threads) (since: 2.8)</li> <li><b>aio-max-batch</b> (<b>int</b>, <i>optional</i>) -- maximum number of requests to batch together into a single submission in the AIO backend. The smallest value between this and the aio-max-batch value of the IOThread object is chosen. 0 means that the AIO backend will handle it automatically. (default: 0, since 6.2)</li> <li><b>locking</b> (<b>OnOffAuto</b>, <i>optional</i>) -- whether to enable file locking. If set to 'auto', only enable when Open File Descriptor (OFD) locking API is available (default: auto, since 2.10)</li> <li><b>drop-cache</b> (<b>boolean</b>, <i>optional</i>) -- invalidate page cache during live migration. This prevents stale data on the migration destination with cache.direct=off. Currently only supported on Linux hosts. (default: on, since: 4.0)</li> <li><b>x-check-cache-dropped</b> (<b>boolean</b>, <i>optional</i>) -- whether to check that page cache was dropped on live migration. May cause noticeable delays if the image file is large, do not use in production. (default: off) (since: 3.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <ul> <li><b>dynamic-auto-read-only</b> -- If present, enabled auto-read-only means that the driver will open the image read-only at first, dynamically reopen the image file read-write when the first writer is attached to the node and reopen read-only when the last writer is detached. This allows giving QEMU write permissions only on demand when an operation actually needs write access.</li> <li><b>unstable</b> -- Member x-check-cache-dropped is meant for debugging.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNull (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the null backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- size of the device in bytes.</li> <li><b>latency-ns</b> (<b>int</b>, <i>optional</i>) -- emulated latency (in nanoseconds) in processing requests. Default to zero which completes requests immediately. (Since 2.4)</li> <li><b>read-zeroes</b> (<b>boolean</b>, <i>optional</i>) -- if true, reads from the device produce zeroes; if false, the buffer is left unchanged. (default: false; since: 4.1)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNVMe (Since: 2.12)</b></dt> 
<dd>Driver specific block device options for the NVMe backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- PCI controller address of the NVMe device in format hhhh:bb:ss.f (host:bus:slot.function)</li> <li><b>namespace</b> (<b>int</b>) -- namespace number of the device, starting from 1.</li>
</ul>
<p>Note that the PCI <b>device</b> must have been unbound from any host kernel driver before instructing QEMU to add the blockdev.</p><dl> 
<dt><b>Object BlockdevOptionsVVFAT (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the vvfat protocol.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dir</b> (<b>string</b>) -- directory to be exported as FAT image</li> <li><b>fat-type</b> (<b>int</b>, <i>optional</i>) -- FAT type: 12, 16 or 32</li> <li><b>floppy</b> (<b>boolean</b>, <i>optional</i>) -- whether to export a floppy image (true) or partitioned hard disk (false; default)</li> <li><b>label</b> (<b>string</b>, <i>optional</i>) -- set the volume label, limited to 11 bytes. FAT16 and FAT32 traditionally have some restrictions on labels, which are ignored by most operating systems. Defaults to &quot;QEMU VVFAT&quot;. (since 2.4)</li> <li><b>rw</b> (<b>boolean</b>, <i>optional</i>) -- whether to allow write operations (default: false)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsGenericFormat (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for image format that have no option besides their data source.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>file</b> (<b>BlockdevRef</b>) -- reference to or definition of the data source block device</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsLUKS (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for LUKS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- the ID of a QCryptoSecret object providing the decryption key. Mandatory except when doing a metadata-only probe of the image. (since 2.6)</li> <li><b>header</b> (<b>BlockdevRef</b>, <i>optional</i>) -- block device holding a detached LUKS header. (since 9.0)</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsGenericCOWFormat (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for image format that have no option besides their data source and an optional backing file.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>backing</b> (<b>BlockdevRefOrNull</b>, <i>optional</i>) -- reference to or definition of the backing file block device, null disables the backing file entirely. Defaults to the backing file stored the image file.</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum Qcow2OverlapCheckMode (Since: 2.9)</b></dt> 
<dd>General overlap check modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Do not perform any checks</li> <li><b>constant</b> -- Perform only checks which can be done in constant time and without reading anything from disk</li> <li><b>cached</b> -- Perform only checks which can be done without reading anything from disk</li> <li><b>all</b> -- Perform all available overlap checks</li>
</ul>
<dl> 
<dt><b>Object Qcow2OverlapCheckFlags (Since: 2.9)</b></dt> 
<dd>Structure of flags for each metadata structure. Setting a field to 'true' makes QEMU guard that Qcow2 format structure against unintended overwriting. See Qcow2 format specification for detailed information on these structures. The default value is chosen according to the template given.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>template</b> (<b>Qcow2OverlapCheckMode</b>, <i>optional</i>) -- Specifies a template mode which can be adjusted using the other flags, defaults to 'cached'</li> <li><b>main-header</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 format header</li> <li><b>active-l1</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 active L1 table</li> <li><b>active-l2</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 active L2 table</li> <li><b>refcount-table</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 refcount table</li> <li><b>refcount-block</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 refcount blocks</li> <li><b>snapshot-table</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 snapshot table</li> <li><b>inactive-l1</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 inactive L1 tables</li> <li><b>inactive-l2</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 inactive L2 tables</li> <li><b>bitmap-directory</b> (<b>boolean</b>, <i>optional</i>) -- Qcow2 bitmap directory (since 3.0)</li>
</ul>
<dl> 
<dt><b>Alternate Qcow2OverlapChecks (Since: 2.9)</b></dt> 
<dd>Specifies which metadata structures should be guarded against unintended overwriting.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>flags</b> (<b>Qcow2OverlapCheckFlags</b>) -- set of flags for separate specification of each metadata structure type</li> <li><b>mode</b> (<b>Qcow2OverlapCheckMode</b>) -- named mode which chooses a specific set of flags</li>
</ul>
<dl> 
<dt><b>Enum BlockdevQcowEncryptionFormat (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>aes</b> -- AES-CBC with plain64 initialization vectors</dd>
</dl>
<dl> 
<dt><b>Object BlockdevQcowEncryption (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>BlockdevQcowEncryptionFormat</b>) -- encryption format</li> <li>When <b>format</b> is <b>aes</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsQcow (Since: 2.10)</b></dt> 
<dd>Driver specific block device options for qcow.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>encrypt</b> (<b>BlockdevQcowEncryption</b>, <i>optional</i>) -- Image decryption options. Mandatory for encrypted images, except when doing a metadata-only probe of the image.</li> <li>The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevQcow2EncryptionFormat (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>aes</b> -- AES-CBC with plain64 initialization vectors</li> <li><b>luks</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object BlockdevQcow2Encryption (Since: 2.10)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>BlockdevQcow2EncryptionFormat</b>) -- encryption format</li> <li>When <b>format</b> is <b>aes</b>: The members of <b>QCryptoBlockOptionsQCow</b>.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>QCryptoBlockOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsPreallocate (Since: 6.0)</b></dt> 
<dd>Filter driver intended to be inserted between format and protocol node and do preallocation in protocol node on write.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>prealloc-align</b> (<b>int</b>, <i>optional</i>) -- on preallocation, align file length to this number, default 1048576 (1M)</li> <li><b>prealloc-size</b> (<b>int</b>, <i>optional</i>) -- how much to preallocate, default 134217728 (128M)</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsQcow2 (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for qcow2.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>lazy-refcounts</b> (<b>boolean</b>, <i>optional</i>) -- whether to enable the lazy refcounts feature (default is taken from the image file)</li> <li><b>pass-discard-request</b> (<b>boolean</b>, <i>optional</i>) -- whether discard requests to the qcow2 device should be forwarded to the data source</li> <li><b>pass-discard-snapshot</b> (<b>boolean</b>, <i>optional</i>) -- whether discard requests for the data source should be issued when a snapshot operation (e.g. deleting a snapshot) frees clusters in the qcow2 file</li> <li><b>pass-discard-other</b> (<b>boolean</b>, <i>optional</i>) -- whether discard requests for the data source should be issued on other occasions where a cluster gets freed</li> <li><b>discard-no-unref</b> (<b>boolean</b>, <i>optional</i>) -- when enabled, data clusters will remain preallocated when they are no longer used, e.g. because they are discarded or converted to zero clusters. As usual, whether the old data is discarded or kept on the protocol level (i.e. in the image file) depends on the setting of the pass-discard-request option. Keeping the clusters preallocated prevents qcow2 fragmentation that would otherwise be caused by freeing and re-allocating them later. Besides potential performance degradation, such fragmentation can lead to increased allocation of clusters past the end of the image file, resulting in image files whose file length can grow much larger than their guest disk size would suggest. If image file length is of concern (e.g. when storing qcow2 images directly on block devices), you should consider enabling this option. (since 8.1)</li> <li><b>overlap-check</b> (<b>Qcow2OverlapChecks</b>, <i>optional</i>) -- which overlap checks to perform for writes to the image, defaults to 'cached' (since 2.2)</li> <li><b>cache-size</b> (<b>int</b>, <i>optional</i>) -- the maximum total size of the L2 table and refcount block caches in bytes (since 2.2)</li> <li><b>l2-cache-size</b> (<b>int</b>, <i>optional</i>) -- the maximum size of the L2 table cache in bytes (since 2.2)</li> <li><b>l2-cache-entry-size</b> (<b>int</b>, <i>optional</i>) -- the size of each entry in the L2 cache in bytes. It must be a power of two between 512 and the cluster size. The default value is the cluster size (since 2.12)</li> <li><b>refcount-cache-size</b> (<b>int</b>, <i>optional</i>) -- the maximum size of the refcount block cache in bytes (since 2.2)</li> <li><b>cache-clean-interval</b> (<b>int</b>, <i>optional</i>) -- clean unused entries in the L2 and refcount caches. The interval is in seconds. The default value is 600 on supporting platforms, and 0 on other platforms. 0 disables this feature. (since 2.5)</li> <li><b>encrypt</b> (<b>BlockdevQcow2Encryption</b>, <i>optional</i>) -- Image decryption options. Mandatory for encrypted images, except when doing a metadata-only probe of the image. (since 2.10)</li> <li><b>data-file</b> (<b>BlockdevRef</b>, <i>optional</i>) -- reference to or definition of the external data file. This may only be specified for images that require an external data file. If it is not specified for such an image, the data file name is loaded from the image file. (since 4.0)</li> <li>The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum SshHostKeyCheckMode (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Don't check the host key at all</li> <li><b>hash</b> -- Compare the host key with a given hash</li> <li><b>known_hosts</b> -- Check the host key against the known_hosts file</li>
</ul>
<dl> 
<dt><b>Enum SshHostKeyCheckHashType (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>md5</b> -- The given hash is an md5 hash</li> <li><b>sha1</b> -- The given hash is an sha1 hash</li> <li><b>sha256</b> -- The given hash is an sha256 hash</li>
</ul>
<dl> 
<dt><b>Object SshHostKeyHash (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>SshHostKeyCheckHashType</b>) -- The hash algorithm used for the hash</li> <li><b>hash</b> (<b>string</b>) -- The expected hash value</li>
</ul>
<dl> 
<dt><b>Object SshHostKeyCheck (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>SshHostKeyCheckMode</b>) -- How to check the host key</li> <li>When <b>mode</b> is <b>hash</b>: The members of <b>SshHostKeyHash</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsSsh (Since: 2.9)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>InetSocketAddress</b>) -- host address</li> <li><b>path</b> (<b>string</b>) -- path to the image on the host</li> <li><b>user</b> (<b>string</b>, <i>optional</i>) -- user as which to connect, defaults to current local user name</li> <li><b>host-key-check</b> (<b>SshHostKeyCheck</b>, <i>optional</i>) -- Defines how and what to check the host key against (default: known_hosts)</li>
</ul>
<dl> 
<dt><b>Enum BlkdebugEvent (Since: 2.9)</b></dt> 
<dd>Trigger events supported by blkdebug.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>l1_shrink_write_table</b> -- write zeros to the l1 table to shrink image. (since 2.11)</li> <li><b>l1_shrink_free_l2_clusters</b> -- discard the l2 tables. (since 2.11)</li> <li><b>cor_write</b> -- a write due to copy-on-read (since 2.11)</li> <li><b>cluster_alloc_space</b> -- an allocation of file space for a cluster (since 4.1)</li> <li><b>none</b> -- triggers once at creation of the blkdebug node (since 4.1)</li> <li><b>l1_update</b> -- Not documented</li> <li><b>l1_grow_alloc_table</b> -- Not documented</li> <li><b>l1_grow_write_table</b> -- Not documented</li> <li><b>l1_grow_activate_table</b> -- Not documented</li> <li><b>l2_load</b> -- Not documented</li> <li><b>l2_update</b> -- Not documented</li> <li><b>l2_update_compressed</b> -- Not documented</li> <li><b>l2_alloc_cow_read</b> -- Not documented</li> <li><b>l2_alloc_write</b> -- Not documented</li> <li><b>read_aio</b> -- Not documented</li> <li><b>read_backing_aio</b> -- Not documented</li> <li><b>read_compressed</b> -- Not documented</li> <li><b>write_aio</b> -- Not documented</li> <li><b>write_compressed</b> -- Not documented</li> <li><b>vmstate_load</b> -- Not documented</li> <li><b>vmstate_save</b> -- Not documented</li> <li><b>cow_read</b> -- Not documented</li> <li><b>cow_write</b> -- Not documented</li> <li><b>reftable_load</b> -- Not documented</li> <li><b>reftable_grow</b> -- Not documented</li> <li><b>reftable_update</b> -- Not documented</li> <li><b>refblock_load</b> -- Not documented</li> <li><b>refblock_update</b> -- Not documented</li> <li><b>refblock_update_part</b> -- Not documented</li> <li><b>refblock_alloc</b> -- Not documented</li> <li><b>refblock_alloc_hookup</b> -- Not documented</li> <li><b>refblock_alloc_write</b> -- Not documented</li> <li><b>refblock_alloc_write_blocks</b> -- Not documented</li> <li><b>refblock_alloc_write_table</b> -- Not documented</li> <li><b>refblock_alloc_switch_table</b> -- Not documented</li> <li><b>cluster_alloc</b> -- Not documented</li> <li><b>cluster_alloc_bytes</b> -- Not documented</li> <li><b>cluster_free</b> -- Not documented</li> <li><b>flush_to_os</b> -- Not documented</li> <li><b>flush_to_disk</b> -- Not documented</li> <li><b>pwritev_rmw_head</b> -- Not documented</li> <li><b>pwritev_rmw_after_head</b> -- Not documented</li> <li><b>pwritev_rmw_tail</b> -- Not documented</li> <li><b>pwritev_rmw_after_tail</b> -- Not documented</li> <li><b>pwritev</b> -- Not documented</li> <li><b>pwritev_zero</b> -- Not documented</li> <li><b>pwritev_done</b> -- Not documented</li> <li><b>empty_image_prepare</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum BlkdebugIOType (Since: 4.1)</b></dt> 
<dd>Kinds of I/O that blkdebug can inject errors in.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>read</b> -- .bdrv_co_preadv()</li> <li><b>write</b> -- .bdrv_co_pwritev()</li> <li><b>write-zeroes</b> -- .bdrv_co_pwrite_zeroes()</li> <li><b>discard</b> -- .bdrv_co_pdiscard()</li> <li><b>flush</b> -- .bdrv_co_flush_to_disk()</li> <li><b>block-status</b> -- .bdrv_co_block_status()</li>
</ul>
<dl> 
<dt><b>Object BlkdebugInjectErrorOptions (Since: 2.9)</b></dt> 
<dd>Describes a single error injection for blkdebug.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>event</b> (<b>BlkdebugEvent</b>) -- trigger event</li> <li><b>state</b> (<b>int</b>, <i>optional</i>) -- the state identifier blkdebug needs to be in to actually trigger the event; defaults to &quot;any&quot;</li> <li><b>iotype</b> (<b>BlkdebugIOType</b>, <i>optional</i>) -- the type of I/O operations on which this error should be injected; defaults to &quot;all read, write, write-zeroes, discard, and flush operations&quot; (since: 4.1)</li> <li><b>errno</b> (<b>int</b>, <i>optional</i>) -- error identifier (errno) to be returned; defaults to EIO</li> <li><b>delay-ns</b> (<b>int</b>, <i>optional</i>) -- request delay before completion in nanoseconds (default: 0, since: 11.1)</li> <li><b>sector</b> (<b>int</b>, <i>optional</i>) -- specifies the sector index which has to be affected in order to actually trigger the event; defaults to &quot;any sector&quot;</li> <li><b>once</b> (<b>boolean</b>, <i>optional</i>) -- disables further events after this one has been triggered; defaults to false</li> <li><b>immediately</b> (<b>boolean</b>, <i>optional</i>) -- fail immediately; defaults to false</li>
</ul>
<dl> 
<dt><b>Object BlkdebugSetStateOptions (Since: 2.9)</b></dt> 
<dd>Describes a single state-change event for blkdebug.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>event</b> (<b>BlkdebugEvent</b>) -- trigger event</li> <li><b>state</b> (<b>int</b>, <i>optional</i>) -- the current state identifier blkdebug needs to be in; defaults to &quot;any&quot;</li> <li><b>new_state</b> (<b>int</b>) -- the state identifier blkdebug is supposed to assume if this event is triggered</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlkdebug (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for blkdebug.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>image</b> (<b>BlockdevRef</b>) -- underlying raw block device (or image file)</li> <li><b>config</b> (<b>string</b>, <i>optional</i>) -- filename of the configuration file</li> <li><b>align</b> (<b>int</b>, <i>optional</i>) -- required alignment for requests in bytes, must be positive power of 2, or 0 for default</li> <li><b>max-transfer</b> (<b>int</b>, <i>optional</i>) -- maximum size for I/O transfers in bytes, must be positive multiple of <b>align</b> and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>opt-write-zero</b> (<b>int</b>, <i>optional</i>) -- preferred alignment for write zero requests in bytes, must be positive multiple of <b>align</b> and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>max-write-zero</b> (<b>int</b>, <i>optional</i>) -- maximum size for write zero requests in bytes, must be positive multiple of <b>align</b>, of <b>opt-write-zero</b>, and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>opt-discard</b> (<b>int</b>, <i>optional</i>) -- preferred alignment for discard requests in bytes, must be positive multiple of <b>align</b> and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>max-discard</b> (<b>int</b>, <i>optional</i>) -- maximum size for discard requests in bytes, must be positive multiple of <b>align</b>, of <b>opt-discard</b>, and of the underlying file's request alignment (but need not be a power of 2), or 0 for default (since 2.10)</li> <li><b>inject-error</b> (<b>[</b><b>BlkdebugInjectErrorOptions</b><b>]</b>, <i>optional</i>) -- array of error injection descriptions</li> <li><b>set-state</b> (<b>[</b><b>BlkdebugSetStateOptions</b><b>]</b>, <i>optional</i>) -- array of state-change descriptions</li> <li><b>take-child-perms</b> (<b>[</b><b>BlockPermission</b><b>]</b>, <i>optional</i>) -- Permissions to take on <b>image</b> in addition to what is necessary anyway (which depends on how the blkdebug node is used). Defaults to none. (since 5.0)</li> <li><b>unshare-child-perms</b> (<b>[</b><b>BlockPermission</b><b>]</b>, <i>optional</i>) -- Permissions not to share on <b>image</b> in addition to what cannot be shared anyway (which depends on how the blkdebug node is used). Defaults to none. (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlklogwrites (Since: 3.0)</b></dt> 
<dd>Driver specific block device options for blklogwrites.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- block device</li> <li><b>log</b> (<b>BlockdevRef</b>) -- block device used to log writes to <b>file</b></li> <li><b>log-sector-size</b> (<b>int</b>, <i>optional</i>) -- sector size used in logging writes to <b>file</b>, determines granularity of offsets and sizes of writes (default: 512)</li> <li><b>log-append</b> (<b>boolean</b>, <i>optional</i>) -- append to an existing log (default: false)</li> <li><b>log-super-update-interval</b> (<b>int</b>, <i>optional</i>) -- interval of write requests after which the log super block is updated to disk (default: 4096)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlkverify (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for blkverify.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>test</b> (<b>BlockdevRef</b>) -- block device to be tested</li> <li><b>raw</b> (<b>BlockdevRef</b>) -- raw image used for verification</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsBlkreplay (Since: 4.2)</b></dt> 
<dd>Driver specific block device options for blkreplay.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>image</b> (<b>BlockdevRef</b>) -- disk image which should be controlled with blkreplay</dd>
</dl>
<dl> 
<dt><b>Enum QuorumReadPattern (Since: 2.9)</b></dt> 
<dd>An enumeration of quorum read patterns.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>quorum</b> -- read all the children and do a quorum vote on reads</li> <li><b>fifo</b> -- read only from the first child that has not failed</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsQuorum (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for Quorum</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>blkverify</b> (<b>boolean</b>, <i>optional</i>) -- true if the driver must print content mismatch set to false by default</li> <li><b>children</b> (<b>[</b><b>BlockdevRef</b><b>]</b>) -- the children block devices to use</li> <li><b>vote-threshold</b> (<b>int</b>) -- the vote limit under which a read will fail</li> <li><b>rewrite-corrupted</b> (<b>boolean</b>, <i>optional</i>) -- rewrite corrupted data when quorum is reached (Since 2.1)</li> <li><b>read-pattern</b> (<b>QuorumReadPattern</b>, <i>optional</i>) -- choose read pattern and set to quorum by default (Since 2.2)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsGluster (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for Gluster</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>volume</b> (<b>string</b>) -- name of gluster volume where VM image resides</li> <li><b>path</b> (<b>string</b>) -- absolute path to image file in gluster volume</li> <li><b>server</b> (<b>[</b><b>SocketAddress</b><b>]</b>) -- gluster servers description</li> <li><b>debug</b> (<b>int</b>, <i>optional</i>) -- libgfapi log level (default '4' which is Error) (Since 2.8)</li> <li><b>logfile</b> (<b>string</b>, <i>optional</i>) -- libgfapi log file (default /dev/stderr) (Since 2.8)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsIoUring (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the io_uring backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>filename</b> (<b>string</b>) -- path to the image file</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsNvmeIoUring (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the nvme-io_uring backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the NVMe namespace's character device (e.g. /dev/ng0n1).</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsVirtioBlkVfioPci (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the virtio-blk-vfio-pci backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the PCI device's sysfs directory (e.g. /sys/bus/pci/devices/0000:00:01.0).</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsVirtioBlkVhostUser (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the virtio-blk-vhost-user backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the vhost-user UNIX domain socket.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsVirtioBlkVhostVdpa (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_BLKIO</b> <p>Driver specific block device options for the virtio-blk-vhost-vdpa backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- path to the vhost-vdpa character device.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>fdset</b> -- Member <b>path</b> supports the special &quot;/dev/fdset/N&quot; path (since 8.1)</dd>
</dl>
<dl> 
<dt><b>Enum IscsiTransport (Since: 2.9)</b></dt> 
<dd>An enumeration of libiscsi transport types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>tcp</b> -- Not documented</li> <li><b>iser</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum IscsiHeaderDigest (Since: 2.9)</b></dt> 
<dd>An enumeration of header digests supported by libiscsi</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>crc32c</b> -- Not documented</li> <li><b>none</b> -- Not documented</li> <li><b>crc32c-none</b> -- Not documented</li> <li><b>none-crc32c</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsIscsi (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for iscsi</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>transport</b> (<b>IscsiTransport</b>) -- The iscsi transport type</li> <li><b>portal</b> (<b>string</b>) -- The address of the iscsi portal</li> <li><b>target</b> (<b>string</b>) -- The target iqn name</li> <li><b>lun</b> (<b>int</b>, <i>optional</i>) -- LUN to connect to. Defaults to 0.</li> <li><b>user</b> (<b>string</b>, <i>optional</i>) -- User name to log in with. If omitted, no CHAP authentication is performed.</li> <li><b>password-secret</b> (<b>string</b>, <i>optional</i>) -- The ID of a QCryptoSecret object providing the password for the login. This option is required if <b>user</b> is specified.</li> <li><b>initiator-name</b> (<b>string</b>, <i>optional</i>) -- The iqn name we want to identify to the target as. If this option is not specified, an initiator name is generated automatically.</li> <li><b>header-digest</b> (<b>IscsiHeaderDigest</b>, <i>optional</i>) -- The desired header digest. Defaults to none-crc32c.</li> <li><b>timeout</b> (<b>int</b>, <i>optional</i>) -- Timeout in seconds after which a request will timeout. 0 means no timeout and is the default.</li>
</ul>
<dl> 
<dt><b>Enum RbdAuthMode (Since: 3.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cephx</b> -- Not documented</li> <li><b>none</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum RbdImageEncryptionFormat (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>luks-any</b> -- Used for opening either luks or luks2 (Since 8.0)</li> <li><b>luks</b> -- Not documented</li> <li><b>luks2</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKSBase (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>key-secret</b> (<b>string</b>) -- ID of a QCryptoSecret object providing a passphrase for unlocking the encryption</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionCreateOptionsLUKSBase (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cipher-alg</b> (<b>QCryptoCipherAlgo</b>, <i>optional</i>) -- The encryption algorithm</li> <li>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</li>
</ul>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKS (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKS2 (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionOptionsLUKSAny (Since: 8.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionCreateOptionsLUKS (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionCreateOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionCreateOptionsLUKS2 (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>RbdEncryptionCreateOptionsLUKSBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object RbdEncryptionOptions (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>RbdImageEncryptionFormat</b>) -- Encryption format.</li> <li><b>parent</b> (<b>RbdEncryptionOptions</b>, <i>optional</i>) -- Parent image encryption options (for cloned images). Can be left unspecified if this cloned image is encrypted using the same format and secret as its parent image (i.e. not explicitly formatted) or if its parent image is not encrypted. (Since 8.0)</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>RbdEncryptionOptionsLUKS</b>.</li> <li>When <b>format</b> is <b>luks2</b>: The members of <b>RbdEncryptionOptionsLUKS2</b>.</li> <li>When <b>format</b> is <b>luks-any</b>: The members of <b>RbdEncryptionOptionsLUKSAny</b>.</li>
</ul>
<dl> 
<dt><b>Object RbdEncryptionCreateOptions (Since: 6.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>format</b> (<b>RbdImageEncryptionFormat</b>) -- Encryption format.</li> <li>When <b>format</b> is <b>luks</b>: The members of <b>RbdEncryptionCreateOptionsLUKS</b>.</li> <li>When <b>format</b> is <b>luks2</b>: The members of <b>RbdEncryptionCreateOptionsLUKS2</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsRbd (Since: 2.9)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pool</b> (<b>string</b>) -- Ceph pool name.</li> <li><b>namespace</b> (<b>string</b>, <i>optional</i>) -- Rados namespace name in the Ceph pool. (Since 5.0)</li> <li><b>image</b> (<b>string</b>) -- Image name in the Ceph pool.</li> <li><b>conf</b> (<b>string</b>, <i>optional</i>) -- path to Ceph configuration file. Values in the configuration file will be overridden by options specified via QAPI.</li> <li><b>snapshot</b> (<b>string</b>, <i>optional</i>) -- Ceph snapshot name.</li> <li><b>encrypt</b> (<b>RbdEncryptionOptions</b>, <i>optional</i>) -- Image encryption options. (Since 6.1)</li> <li><b>user</b> (<b>string</b>, <i>optional</i>) -- Ceph id name.</li> <li><b>auth-client-required</b> (<b>[</b><b>RbdAuthMode</b><b>]</b>, <i>optional</i>) -- Acceptable authentication modes. This maps to Ceph configuration option &quot;auth_client_required&quot;. (Since 3.0)</li> <li><b>key-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing a key for cephx authentication. This maps to Ceph configuration option &quot;key&quot;. (Since 3.0)</li> <li><b>server</b> (<b>[</b><b>InetSocketAddressBase</b><b>]</b>, <i>optional</i>) -- Monitor host address and port. This maps to the &quot;mon_host&quot; Ceph option.</li>
</ul>
<dl> 
<dt><b>Enum ReplicationMode (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>An enumeration of replication modes.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>primary</b> -- Primary mode, the vm's state will be sent to secondary QEMU.</li> <li><b>secondary</b> -- Secondary mode, receive the vm's state from primary QEMU.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsReplication (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Driver specific block device options for replication</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>ReplicationMode</b>) -- the replication mode</li> <li><b>top-id</b> (<b>string</b>, <i>optional</i>) -- In secondary mode, node name or device ID of the root node who owns the replication node chain. Must not be given in primary mode.</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum NFSTransport (Since: 2.9)</b></dt> 
<dd>An enumeration of NFS transport types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>inet</b> -- TCP transport</dd>
</dl>
<dl> 
<dt><b>Object NFSServer (Since: 2.9)</b></dt> 
<dd>Captures the address of the socket</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>NFSTransport</b>) -- transport type used for NFS (only TCP supported)</li> <li><b>host</b> (<b>string</b>) -- host address for NFS server</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNfs (Since: 2.9)</b></dt> 
<dd>Driver specific block device option for NFS</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>NFSServer</b>) -- host address</li> <li><b>path</b> (<b>string</b>) -- path of the image on the host</li> <li><b>user</b> (<b>int</b>, <i>optional</i>) -- UID value to use when talking to the server (defaults to 65534 on Windows and getuid() on unix)</li> <li><b>group</b> (<b>int</b>, <i>optional</i>) -- GID value to use when talking to the server (defaults to 65534 on Windows and getgid() in unix)</li> <li><b>tcp-syn-count</b> (<b>int</b>, <i>optional</i>) -- number of SYNs during the session establishment (defaults to libnfs default)</li> <li><b>readahead-size</b> (<b>int</b>, <i>optional</i>) -- set the readahead size in bytes (defaults to libnfs default)</li> <li><b>page-cache-size</b> (<b>int</b>, <i>optional</i>) -- set the pagecache size in bytes (defaults to libnfs default)</li> <li><b>debug</b> (<b>int</b>, <i>optional</i>) -- set the NFS debug level (max 2) (defaults to libnfs default)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlBase (Since: 2.9)</b></dt> 
<dd>Driver specific block device options shared by all protocols supported by the curl backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>url</b> (<b>string</b>) -- URL of the image file</li> <li><b>readahead</b> (<b>int</b>, <i>optional</i>) -- Size of the read-ahead cache; must be a multiple of 512 (defaults to 256 kB)</li> <li><b>timeout</b> (<b>int</b>, <i>optional</i>) -- Timeout for connections, in seconds (defaults to 5)</li> <li><b>username</b> (<b>string</b>, <i>optional</i>) -- Username for authentication (defaults to none)</li> <li><b>password-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing a password for authentication (defaults to no password)</li> <li><b>proxy-username</b> (<b>string</b>, <i>optional</i>) -- Username for proxy authentication (defaults to none)</li> <li><b>proxy-password-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing a password for proxy authentication (defaults to no password)</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlHttp (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for HTTP connections over the curl backend. URLs must start with &quot;&lt;http://&gt;&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cookie</b> (<b>string</b>, <i>optional</i>) -- List of cookies to set; format is &quot;name1=content1; name2=content2;&quot; as explained by <a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a>(3). Defaults to no cookies.</li> <li><b>cookie-secret</b> (<b>string</b>, <i>optional</i>) -- ID of a QCryptoSecret object providing the cookie data in a secure way. See <b>cookie</b> for the format. (since 2.10)</li> <li><b>force-range</b> (<b>boolean</b>, <i>optional</i>) -- Don't issue a HEAD HTTP request to discover if the http server supports range requests and rely only on GET requests. This is especially useful for S3 presigned URLs where HEAD requests are unauthorized. (default: false; since 11.0)</li> <li>The members of <b>BlockdevOptionsCurlBase</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlHttps (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for HTTPS connections over the curl backend. URLs must start with &quot;&lt;https://&gt;&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sslverify</b> (<b>boolean</b>, <i>optional</i>) -- Whether to verify the SSL certificate's validity (defaults to true)</li> <li>The members of <b>BlockdevOptionsCurlHttp</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCurlFtp (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for FTP connections over the curl backend. URLs must start with &quot;&lt;ftp://&gt;&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevOptionsCurlBase</b>.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsCurlFtps (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for FTPS connections over the curl backend. URLs must start with &quot;ftps://&quot;.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sslverify</b> (<b>boolean</b>, <i>optional</i>) -- Whether to verify the SSL certificate's validity (defaults to true)</li> <li>The members of <b>BlockdevOptionsCurlBase</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsNbd (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for NBD.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>SocketAddress</b>) -- NBD server address</li> <li><b>export</b> (<b>string</b>, <i>optional</i>) -- export name</li> <li><b>tls-creds</b> (<b>string</b>, <i>optional</i>) -- TLS credentials ID</li> <li><b>tls-hostname</b> (<b>string</b>, <i>optional</i>) -- TLS hostname override for certificate validation (Since 7.0)</li> <li><b>x-dirty-bitmap</b> (<b>string</b>, <i>optional</i>) -- A metadata context name such as &quot;qemu:dirty-bitmap:NAME&quot; or &quot;qemu:allocation-depth&quot; to query in place of the traditional &quot;base:allocation&quot; block status (see NBD_OPT_LIST_META_CONTEXT in the NBD protocol; and yes, naming this option x-context would have made more sense) (since 3.0)</li> <li><b>reconnect-delay</b> (<b>int</b>, <i>optional</i>) -- On an unexpected disconnect, the nbd client tries to connect again until succeeding or encountering a serious error. During the first <b>reconnect-delay</b> seconds, all requests are paused and will be rerun on a successful reconnect. After that time, any delayed requests and all future requests before a successful reconnect will immediately fail. Default 0 (Since 4.2)</li> <li><b>open-timeout</b> (<b>int</b>, <i>optional</i>) -- In seconds. If zero, the nbd driver tries the connection only once, and fails to open if the connection fails. If non-zero, the nbd driver will repeat connection attempts until successful or until <b>open-timeout</b> seconds have elapsed. Default 0 (Since 7.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Member <b>x-dirty-bitmap</b> is experimental.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevOptionsRaw (Since: 2.9)</b></dt> 
<dd>Driver specific block device options for the raw driver.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- position where the block device starts</li> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- the assumed size of the device</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsThrottle (Since: 2.11)</b></dt> 
<dd>Driver specific block device options for the throttle driver</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>throttle-group</b> (<b>string</b>) -- the name of the throttle-group object to use. It must already exist.</li> <li><b>file</b> (<b>BlockdevRef</b>) -- reference to or definition of the data source block device</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCor (Since: 6.0)</b></dt> 
<dd>Driver specific block device options for the copy-on-read driver.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bottom</b> (<b>string</b>, <i>optional</i>) -- The name of a non-filter node (allocation-bearing layer) that limits the COR operations in the backing chain (inclusive), so that no data below this node will be copied by this filter. If option is absent, the limit is not applied, so that data from all backing layers may be copied.</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Enum OnCbwError (Since: 7.1)</b></dt> 
<dd>An enumeration of possible behaviors for copy-before-write operation failures.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>break-guest-write</b> -- report the error to the guest. This way, the guest will not be able to overwrite areas that cannot be backed up, so the backup process remains valid.</li> <li><b>break-snapshot</b> -- continue guest write. Doing so will make the provided snapshot state invalid and any backup or export process based on it will finally fail.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptionsCbw (Since: 6.2)</b></dt> 
<dd>Driver specific block device options for the copy-before-write driver, which does so called copy-before-write operations: when data is written to the filter, the filter first reads corresponding blocks from its file child and copies them to <b>target</b> child. After successfully copying, the write request is propagated to file child. If copying fails, the original write request is failed too and no data is written to file child.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>BlockdevRef</b>) -- The target for copy-before-write operations.</li> <li><b>bitmap</b> (<b>BlockDirtyBitmap</b>, <i>optional</i>) -- If specified, copy-before-write filter will do copy-before-write operations only for dirty regions of the bitmap. Bitmap size must be equal to length of file and target child of the filter. Note also, that bitmap is used only to initialize internal bitmap of the process, so further modifications (or removing) of specified bitmap doesn't influence the filter. (Since 7.0)</li> <li><b>on-cbw-error</b> (<b>OnCbwError</b>, <i>optional</i>) -- Behavior on failure of copy-before-write operation. Default is <b>break-guest-write</b>. (Since 7.1)</li> <li><b>cbw-timeout</b> (<b>int</b>, <i>optional</i>) -- Zero means no limit. Non-zero sets the timeout in seconds for copy-before-write operation. When a timeout occurs, the respective copy-before-write operation will fail, and the <b>on-cbw-error</b> parameter will decide how this failure is handled. Default 0. (Since 7.1)</li> <li><b>min-cluster-size</b> (<b>int</b>, <i>optional</i>) -- Minimum size of blocks used by copy-before-write operations. Has to be a power of 2. No effect if smaller than the maximum of the target's cluster size and 64 KiB. Default 0. (Since 9.2)</li> <li>The members of <b>BlockdevOptionsGenericFormat</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevOptions (Since: 2.9)</b></dt> 
<dd>Options for creating a block device. Many options are available for all block devices, independent of the block driver:</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- block driver name</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- the node name of the new node. This option is required on the top level of <b>blockdev-add</b>. Valid node names start with an alphabetic character and may contain only alphanumeric characters, '-', '.' and '_'. Their maximum length is 31 characters. (Since 2.0)</li> <li><b>discard</b> (<b>BlockdevDiscardOptions</b>, <i>optional</i>) -- discard-related options (default: ignore)</li> <li><b>cache</b> (<b>BlockdevCacheOptions</b>, <i>optional</i>) -- cache-related options</li> <li><b>active</b> (<b>boolean</b>, <i>optional</i>) -- whether the block node should be activated (default: true). Having inactive block nodes is useful primarily for migration because it allows opening an image on the destination while the source is still holding locks for it. (Since 10.0)</li> <li><b>read-only</b> (<b>boolean</b>, <i>optional</i>) -- whether the block device should be read-only (default: false). Note that some block drivers support only read-only access, either generally or in certain configurations. In this case, the default value does not work and the option must be specified explicitly.</li> <li><b>auto-read-only</b> (<b>boolean</b>, <i>optional</i>) -- if true and <b>read-only</b> is false, QEMU may automatically decide not to open the image read-write as requested, but fall back to read-only instead (and switch between the modes later), e.g. depending on whether the image file is writable or whether a writing user is attached to the node (default: false, since 3.1)</li> <li><b>detect-zeroes</b> (<b>BlockdevDetectZeroesOptions</b>, <i>optional</i>) -- detect and optimize zero writes (Since 2.1) (default: off)</li> <li><b>force-share</b> (<b>boolean</b>, <i>optional</i>) -- force share all permission on added nodes. Requires read-only=true. (Since 2.10)</li> <li>When <b>driver</b> is <b>blkdebug</b>: The members of <b>BlockdevOptionsBlkdebug</b>.</li> <li>When <b>driver</b> is <b>blklogwrites</b>: The members of <b>BlockdevOptionsBlklogwrites</b>.</li> <li>When <b>driver</b> is <b>blkverify</b>: The members of <b>BlockdevOptionsBlkverify</b>.</li> <li>When <b>driver</b> is <b>blkreplay</b>: The members of <b>BlockdevOptionsBlkreplay</b>.</li> <li>When <b>driver</b> is <b>bochs</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>cloop</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>compress</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>copy-before-write</b>: The members of <b>BlockdevOptionsCbw</b>.</li> <li>When <b>driver</b> is <b>copy-on-read</b>: The members of <b>BlockdevOptionsCor</b>.</li> <li>When <b>driver</b> is <b>dmg</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>file</b>: The members of <b>BlockdevOptionsFile</b>.</li> <li>When <b>driver</b> is <b>ftp</b>: The members of <b>BlockdevOptionsCurlFtp</b>.</li> <li>When <b>driver</b> is <b>ftps</b>: The members of <b>BlockdevOptionsCurlFtps</b>.</li> <li>When <b>driver</b> is <b>gluster</b>: The members of <b>BlockdevOptionsGluster</b>.</li> <li>When <b>driver</b> is <b>host_cdrom</b>: The members of <b>BlockdevOptionsFile</b>.</li> <li>When <b>driver</b> is <b>host_device</b>: The members of <b>BlockdevOptionsFile</b>.</li> <li>When <b>driver</b> is <b>http</b>: The members of <b>BlockdevOptionsCurlHttp</b>.</li> <li>When <b>driver</b> is <b>https</b>: The members of <b>BlockdevOptionsCurlHttps</b>.</li> <li>When <b>driver</b> is <b>io_uring</b>: The members of <b>BlockdevOptionsIoUring</b>.</li> <li>When <b>driver</b> is <b>iscsi</b>: The members of <b>BlockdevOptionsIscsi</b>.</li> <li>When <b>driver</b> is <b>luks</b>: The members of <b>BlockdevOptionsLUKS</b>.</li> <li>When <b>driver</b> is <b>nbd</b>: The members of <b>BlockdevOptionsNbd</b>.</li> <li>When <b>driver</b> is <b>nfs</b>: The members of <b>BlockdevOptionsNfs</b>.</li> <li>When <b>driver</b> is <b>null-aio</b>: The members of <b>BlockdevOptionsNull</b>.</li> <li>When <b>driver</b> is <b>null-co</b>: The members of <b>BlockdevOptionsNull</b>.</li> <li>When <b>driver</b> is <b>nvme</b>: The members of <b>BlockdevOptionsNVMe</b>.</li> <li>When <b>driver</b> is <b>nvme-io_uring</b>: The members of <b>BlockdevOptionsNvmeIoUring</b>.</li> <li>When <b>driver</b> is <b>parallels</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>preallocate</b>: The members of <b>BlockdevOptionsPreallocate</b>.</li> <li>When <b>driver</b> is <b>qcow2</b>: The members of <b>BlockdevOptionsQcow2</b>.</li> <li>When <b>driver</b> is <b>qcow</b>: The members of <b>BlockdevOptionsQcow</b>.</li> <li>When <b>driver</b> is <b>qed</b>: The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li> <li>When <b>driver</b> is <b>quorum</b>: The members of <b>BlockdevOptionsQuorum</b>.</li> <li>When <b>driver</b> is <b>raw</b>: The members of <b>BlockdevOptionsRaw</b>.</li> <li>When <b>driver</b> is <b>rbd</b>: The members of <b>BlockdevOptionsRbd</b>.</li> <li>When <b>driver</b> is <b>replication</b>: The members of <b>BlockdevOptionsReplication</b>.</li> <li>When <b>driver</b> is <b>snapshot-access</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>ssh</b>: The members of <b>BlockdevOptionsSsh</b>.</li> <li>When <b>driver</b> is <b>throttle</b>: The members of <b>BlockdevOptionsThrottle</b>.</li> <li>When <b>driver</b> is <b>vdi</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>vhdx</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>virtio-blk-vfio-pci</b>: The members of <b>BlockdevOptionsVirtioBlkVfioPci</b>.</li> <li>When <b>driver</b> is <b>virtio-blk-vhost-user</b>: The members of <b>BlockdevOptionsVirtioBlkVhostUser</b>.</li> <li>When <b>driver</b> is <b>virtio-blk-vhost-vdpa</b>: The members of <b>BlockdevOptionsVirtioBlkVhostVdpa</b>.</li> <li>When <b>driver</b> is <b>vmdk</b>: The members of <b>BlockdevOptionsGenericCOWFormat</b>.</li> <li>When <b>driver</b> is <b>vpc</b>: The members of <b>BlockdevOptionsGenericFormat</b>.</li> <li>When <b>driver</b> is <b>vvfat</b>: The members of <b>BlockdevOptionsVVFAT</b>.</li>
</ul>
<dl> 
<dt><b>Alternate BlockdevRef (Since: 2.9)</b></dt> 
<dd>Reference to a block device.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>definition</b> (<b>BlockdevOptions</b>) -- defines a new block device inline</li> <li><b>reference</b> (<b>string</b>) -- references the ID of an existing block device</li>
</ul>
<dl> 
<dt><b>Alternate BlockdevRefOrNull (Since: 2.9)</b></dt> 
<dd>Reference to a block device.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>definition</b> (<b>BlockdevOptions</b>) -- defines a new block device inline</li> <li><b>reference</b> (<b>string</b>) -- references the ID of an existing block device. An empty string means that no block device should be referenced. Deprecated; use null instead.</li> <li><b>null</b> (<b>null</b>) -- No block device should be referenced (since 2.10)</li>
</ul>
<dl> 
<dt><b>Command blockdev-add (Since: 2.9)</b></dt> 
<dd>Creates a new block device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevOptions</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;qcow2&quot;,
          &quot;node-name&quot;: &quot;test1&quot;,
          &quot;file&quot;: {
              &quot;driver&quot;: &quot;file&quot;,
              &quot;filename&quot;: &quot;test.qcow2&quot;
           }
      }
    }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;qcow2&quot;,
          &quot;node-name&quot;: &quot;node0&quot;,
          &quot;discard&quot;: &quot;unmap&quot;,
          &quot;cache&quot;: {
             &quot;direct&quot;: true
           },
           &quot;file&quot;: {
             &quot;driver&quot;: &quot;file&quot;,
             &quot;filename&quot;: &quot;/tmp/test.qcow2&quot;
           },
           &quot;backing&quot;: {
              &quot;driver&quot;: &quot;raw&quot;,
              &quot;file&quot;: {
                 &quot;driver&quot;: &quot;file&quot;,
                 &quot;filename&quot;: &quot;/dev/fdset/4&quot;
               }
           }
       }
     }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-reopen (Since: 6.1)</b></dt> 
<dd>Reopens one or more block devices using the given set of options. Any option not specified will be reset to its default value regardless of its previous status. If an option cannot be changed or a particular driver does not support reopening then the command will return an error. All devices in the list are reopened in one transaction, so if one of them fails then the whole transaction is cancelled. <p>The command receives a list of block devices to reopen. For each one of them, the top-level <b>node-name</b> option (from <b>BlockdevOptions</b>) must be specified and is used to select the block device to be reopened. Other <b>node-name</b> options must be either omitted or set to the current name of the appropriate node. This command won't change any node name and any attempt to do it will result in an error.</p> <p>In the case of options that refer to child nodes, the behavior of this command depends on the value:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>A set of options (<b>BlockdevOptions</b>): the child is reopened with the specified set of options.</dd> 
<dt>2.</dt> 
<dd>A reference to the current child: the child is reopened using its existing set of options.</dd> 
<dt>3.</dt> 
<dd>A reference to a different node: the current child is replaced with the specified one.</dd> 
<dt>4.</dt> 
<dd>null: the current child (if any) is detached.</dd>
</dl>
<p>Options (1) and (2) are supported in all cases. Option (3) is supported for <b>file</b> and <b>backing</b>, and option (4) for <b>backing</b> only.</p>
<p>Unlike with <b>blockdev-add</b>, the <b>backing</b> option must always be present unless the node being reopened does not have a backing file and its image does not have a default backing file name as part of its metadata.</p> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>options</b> (<b>[</b><b>BlockdevOptions</b><b>]</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Command blockdev-del (Since: 2.9)</b></dt> 
<dd>Deletes a block device that has been added using <b>blockdev-add</b>. The command will fail if the node is attached to a device or is otherwise being used.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>node-name</b> (<b>string</b>) -- Name of the graph node to delete.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;qcow2&quot;,
          &quot;node-name&quot;: &quot;node0&quot;,
          &quot;file&quot;: {
              &quot;driver&quot;: &quot;file&quot;,
              &quot;filename&quot;: &quot;test.qcow2&quot;
          }
     }
   }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;blockdev-del&quot;,
     &quot;arguments&quot;: { &quot;node-name&quot;: &quot;node0&quot; }
   }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-set-active (Since: 10.0)</b></dt> 
<dd>Activate or deactivate a block device. Use this to manage the handover of block devices on migration with qemu-storage-daemon. <p>Activating a node automatically activates all of its child nodes first. Deactivating a node automatically deactivates any of its child nodes that are not in use by a still active node.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- Name of the graph node to activate or deactivate. By default, all nodes are affected by the operation.</li> <li><b>active</b> (<b>boolean</b>) -- true if the nodes should be active when the command returns success, false if they should be inactive.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-set-active&quot;,
     &quot;arguments&quot;: {
          &quot;node-name&quot;: &quot;node0&quot;,
          &quot;active&quot;: false
     }
   }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object BlockdevCreateOptionsFile (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for file.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- Filename for the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, falloc (if CONFIG_POSIX_FALLOCATE), full (if CONFIG_POSIX))</li> <li><b>nocow</b> (<b>boolean</b>, <i>optional</i>) -- Turn off copy-on-write (valid only on btrfs; default: off)</li> <li><b>extent-size-hint</b> (<b>int</b>, <i>optional</i>) -- Extent size hint to add to the image file; 0 for not adding an extent size hint (default: 1 MB, since 5.1)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsGluster (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for gluster.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsGluster</b>) -- Where to store the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, falloc (if CONFIG_GLUSTERFS_FALLOCATE), full (if CONFIG_GLUSTERFS_ZEROFILL))</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsLUKS (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for LUKS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>, <i>optional</i>) -- Node to create the image format on, mandatory except when 'preallocation' is not requested</li> <li><b>header</b> (<b>BlockdevRef</b>, <i>optional</i>) -- Block device holding a detached LUKS header. (since 9.0)</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (since: 4.2) (default: off; allowed values: off, metadata, falloc, full)</li> <li>The members of <b>QCryptoBlockCreateOptionsLUKS</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsNfs (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for NFS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsNfs</b>) -- Where to store the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsParallels (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for parallels.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- Cluster size in bytes (default: 1 MB)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsQcow (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for qcow.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- File name of the backing file if a backing file should be used</li> <li><b>encrypt</b> (<b>QCryptoBlockCreateOptions</b>, <i>optional</i>) -- Encryption options if the image should be encrypted</li>
</ul>
<dl> 
<dt><b>Enum BlockdevQcow2Version (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>v2</b> -- The original QCOW2 format as introduced in QEMU 0.10 (version 2)</li> <li><b>v3</b> -- The extended QCOW2 format as introduced in QEMU 1.1 (version 3)</li>
</ul>
<dl> 
<dt><b>Enum Qcow2CompressionType (Since: 5.1)</b></dt> 
<dd>Compression type used in qcow2 image file</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>zlib</b> -- zlib compression, see &lt;&lt;http://zlib.net/&gt;&gt;</li> <li><b>zstd</b> -- zstd compression, see &lt;&lt;http://github.com/facebook/zstd&gt;&gt;</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsQcow2 (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for qcow2.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>data-file</b> (<b>BlockdevRef</b>, <i>optional</i>) -- Node to use as an external data file in which all guest data is stored so that only metadata remains in the qcow2 file (since: 4.0)</li> <li><b>data-file-raw</b> (<b>boolean</b>, <i>optional</i>) -- True if the external data file must stay valid as a standalone (read-only) raw image without looking at qcow2 metadata (default: false; since: 4.0)</li> <li><b>extended-l2</b> (<b>boolean</b>, <i>optional</i>) -- True to make the image have extended L2 entries (default: false; since 5.2)</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>version</b> (<b>BlockdevQcow2Version</b>, <i>optional</i>) -- Compatibility level (default: v3)</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- File name of the backing file if a backing file should be used</li> <li><b>backing-fmt</b> (<b>BlockdevDriver</b>, <i>optional</i>) -- Name of the block driver to use for the backing file</li> <li><b>encrypt</b> (<b>QCryptoBlockCreateOptions</b>, <i>optional</i>) -- Encryption options if the image should be encrypted</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- qcow2 cluster size in bytes (default: 65536)</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, falloc, full, metadata)</li> <li><b>lazy-refcounts</b> (<b>boolean</b>, <i>optional</i>) -- True if refcounts may be updated lazily (default: off)</li> <li><b>refcount-bits</b> (<b>int</b>, <i>optional</i>) -- Width of reference counts in bits (default: 16)</li> <li><b>compression-type</b> (<b>Qcow2CompressionType</b>, <i>optional</i>) -- The image cluster compression method (default: zlib, since 5.1)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsQed (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for qed.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- File name of the backing file if a backing file should be used</li> <li><b>backing-fmt</b> (<b>BlockdevDriver</b>, <i>optional</i>) -- Name of the block driver to use for the backing file</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- Cluster size in bytes (default: 65536)</li> <li><b>table-size</b> (<b>int</b>, <i>optional</i>) -- L1/L2 table size (in clusters)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsRbd (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for rbd/Ceph.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsRbd</b>) -- Where to store the new image file. This location cannot point to a snapshot.</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>cluster-size</b> (<b>int</b>, <i>optional</i>) -- RBD object size</li> <li><b>encrypt</b> (<b>RbdEncryptionCreateOptions</b>, <i>optional</i>) -- Image encryption options. (Since 6.1)</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVmdkSubformat (Since: 4.0)</b></dt> 
<dd>Subformat options for VMDK images</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>monolithicSparse</b> -- Single file image with sparse cluster allocation</li> <li><b>monolithicFlat</b> -- Single flat data image and a descriptor file</li> <li><b>twoGbMaxExtentSparse</b> -- Data is split into 2GB (per virtual LBA) sparse extent files, in addition to a descriptor file</li> <li><b>twoGbMaxExtentFlat</b> -- Data is split into 2GB (per virtual LBA) flat extent files, in addition to a descriptor file</li> <li><b>streamOptimized</b> -- Single file image sparse cluster allocation, optimized for streaming over network.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVmdkAdapterType (Since: 4.0)</b></dt> 
<dd>Adapter type info for VMDK images</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ide</b> -- Not documented</li> <li><b>buslogic</b> -- Not documented</li> <li><b>lsilogic</b> -- Not documented</li> <li><b>legacyESX</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVmdk (Since: 4.0)</b></dt> 
<dd>Driver specific image creation options for VMDK.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Where to store the new image file. This refers to the image file for monolithcSparse and streamOptimized format, or the descriptor file for other formats.</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>extents</b> (<b>[</b><b>BlockdevRef</b><b>]</b>, <i>optional</i>) -- Where to store the data extents. Required for monolithcFlat, twoGbMaxExtentSparse and twoGbMaxExtentFlat formats. For monolithicFlat, only one entry is required; for twoGbMaxExtent* formats, the number of entries required is calculated as extent_number = virtual_size / 2GB. Providing more extents than will be used is an error.</li> <li><b>subformat</b> (<b>BlockdevVmdkSubformat</b>, <i>optional</i>) -- The subformat of the VMDK image. Default: &quot;monolithicSparse&quot;.</li> <li><b>backing-file</b> (<b>string</b>, <i>optional</i>) -- The path of backing file. Default: no backing file is used.</li> <li><b>adapter-type</b> (<b>BlockdevVmdkAdapterType</b>, <i>optional</i>) -- The adapter type used to fill in the descriptor. Default: ide.</li> <li><b>hwversion</b> (<b>string</b>, <i>optional</i>) -- Hardware version. The meaningful options are &quot;4&quot; or &quot;6&quot;. Default: &quot;4&quot;.</li> <li><b>toolsversion</b> (<b>string</b>, <i>optional</i>) -- VMware guest tools version. Default: &quot;2147483647&quot; (Since 6.2)</li> <li><b>zeroed-grain</b> (<b>boolean</b>, <i>optional</i>) -- Whether to enable zeroed-grain feature for sparse subformats. Default: false.</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsSsh (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for SSH.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>location</b> (<b>BlockdevOptionsSsh</b>) -- Where to store the new image file</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVdi (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for VDI.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>preallocation</b> (<b>PreallocMode</b>, <i>optional</i>) -- Preallocation mode for the new image (default: off; allowed values: off, metadata)</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVhdxSubformat (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>dynamic</b> -- Growing image file</li> <li><b>fixed</b> -- Preallocated fixed-size image file</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVhdx (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for vhdx.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>log-size</b> (<b>int</b>, <i>optional</i>) -- Log size in bytes, must be a multiple of 1 MB (default: 1 MB)</li> <li><b>block-size</b> (<b>int</b>, <i>optional</i>) -- Block size in bytes, must be a multiple of 1 MB and not larger than 256 MB (default: automatically choose a block size depending on the image size)</li> <li><b>subformat</b> (<b>BlockdevVhdxSubformat</b>, <i>optional</i>) -- vhdx subformat (default: dynamic)</li> <li><b>block-state-zero</b> (<b>boolean</b>, <i>optional</i>) -- Force use of payload blocks of type 'ZERO'. Non-standard, but default. Do not set to 'off' when using 'qemu-img convert' with subformat=dynamic.</li>
</ul>
<dl> 
<dt><b>Enum BlockdevVpcSubformat (Since: 2.12)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>dynamic</b> -- Growing image file</li> <li><b>fixed</b> -- Preallocated fixed-size image file</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptionsVpc (Since: 2.12)</b></dt> 
<dd>Driver specific image creation options for vpc (VHD).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>BlockdevRef</b>) -- Node to create the image format on</li> <li><b>size</b> (<b>int</b>) -- Size of the virtual disk in bytes</li> <li><b>subformat</b> (<b>BlockdevVpcSubformat</b>, <i>optional</i>) -- vhdx subformat (default: dynamic)</li> <li><b>force-size</b> (<b>boolean</b>, <i>optional</i>) -- Force use of the exact byte size instead of rounding to the next size that can be represented in CHS geometry (default: false)</li>
</ul>
<dl> 
<dt><b>Object BlockdevCreateOptions (Since: 2.12)</b></dt> 
<dd>Options for creating an image format on a given node.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- block driver to create the image format</li> <li>When <b>driver</b> is <b>file</b>: The members of <b>BlockdevCreateOptionsFile</b>.</li> <li>When <b>driver</b> is <b>gluster</b>: The members of <b>BlockdevCreateOptionsGluster</b>.</li> <li>When <b>driver</b> is <b>luks</b>: The members of <b>BlockdevCreateOptionsLUKS</b>.</li> <li>When <b>driver</b> is <b>nfs</b>: The members of <b>BlockdevCreateOptionsNfs</b>.</li> <li>When <b>driver</b> is <b>parallels</b>: The members of <b>BlockdevCreateOptionsParallels</b>.</li> <li>When <b>driver</b> is <b>qcow</b>: The members of <b>BlockdevCreateOptionsQcow</b>.</li> <li>When <b>driver</b> is <b>qcow2</b>: The members of <b>BlockdevCreateOptionsQcow2</b>.</li> <li>When <b>driver</b> is <b>qed</b>: The members of <b>BlockdevCreateOptionsQed</b>.</li> <li>When <b>driver</b> is <b>rbd</b>: The members of <b>BlockdevCreateOptionsRbd</b>.</li> <li>When <b>driver</b> is <b>ssh</b>: The members of <b>BlockdevCreateOptionsSsh</b>.</li> <li>When <b>driver</b> is <b>vdi</b>: The members of <b>BlockdevCreateOptionsVdi</b>.</li> <li>When <b>driver</b> is <b>vhdx</b>: The members of <b>BlockdevCreateOptionsVhdx</b>.</li> <li>When <b>driver</b> is <b>vmdk</b>: The members of <b>BlockdevCreateOptionsVmdk</b>.</li> <li>When <b>driver</b> is <b>vpc</b>: The members of <b>BlockdevCreateOptionsVpc</b>.</li>
</ul>
<dl> 
<dt><b>Command blockdev-create (Since: 3.0)</b></dt> 
<dd>Starts a job to create an image format on a given node. The job is automatically finalized, but a manual <b>job-dismiss</b> is required.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- Identifier for the newly created job.</li> <li><b>options</b> (<b>BlockdevCreateOptions</b>) -- Options for the image creation.</li>
</ul>
<dl> 
<dt><b>Object BlockdevAmendOptionsLUKS (Since: 5.1)</b></dt> 
<dd>Driver specific image amend options for LUKS.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>QCryptoBlockAmendOptionsLUKS</b>.</dd>
</dl>
<dl> 
<dt><b>Object BlockdevAmendOptionsQcow2 (Since: 5.1)</b></dt> 
<dd>Driver specific image amend options for qcow2. For now, only encryption options can be amended</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>encrypt</b> (<b>QCryptoBlockAmendOptions</b>, <i>optional</i>) -- Encryption options to be amended</dd>
</dl>
<dl> 
<dt><b>Object BlockdevAmendOptions (Since: 5.1)</b></dt> 
<dd>Options for amending an image format</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>BlockdevDriver</b>) -- Block driver of the node to amend.</li> <li>When <b>driver</b> is <b>luks</b>: The members of <b>BlockdevAmendOptionsLUKS</b>.</li> <li>When <b>driver</b> is <b>qcow2</b>: The members of <b>BlockdevAmendOptionsQcow2</b>.</li>
</ul>
<dl> 
<dt><b>Command x-blockdev-amend (Since: 5.1)</b></dt> 
<dd>This command is unstable/experimental. <p>Starts a job to amend format specific options of an existing open block device. The job is automatically finalized, but a manual <b>job-dismiss</b> is required.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- Identifier for the newly created job.</li> <li><b>node-name</b> (<b>string</b>) -- Name of the block node to work on</li> <li><b>options</b> (<b>BlockdevAmendOptions</b>) -- Options (driver specific)</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- Allow unsafe operations, format specific. For luks that allows erase of the last active keyslot (permanent loss of data), and replacement of an active keyslot (possible loss of data if IO error happens)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
<dl> 
<dt><b>Enum BlockErrorAction (Since: 2.1)</b></dt> 
<dd>An enumeration of action that has been taken when a DISK I/O occurs</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>ignore</b> -- error has been ignored</li> <li><b>report</b> -- error has been reported to the device</li> <li><b>stop</b> -- error caused VM to be stopped</li>
</ul>
<dl> 
<dt><b>Event BLOCK_IMAGE_CORRUPTED (Since: 1.7)</b></dt> 
<dd>Emitted when a disk image is being marked corrupt. The image can be identified by its device or node name. The 'device' field is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- device name. This is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- node name (Since: 2.4)</li> <li><b>msg</b> (<b>string</b>) -- informative message for human consumption, such as the kind of corruption being detected. It should not be parsed by machine as it is not guaranteed to be stable</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- if the corruption resulted from an image access, this is the host's access offset into the image</li> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- if the corruption resulted from an image access, this is the access size</li> <li><b>fatal</b> (<b>boolean</b>) -- if set, the image is marked corrupt and therefore unusable after this event and must be repaired (Since 2.2; before, every <b>BLOCK_IMAGE_CORRUPTED</b> event was fatal)</li>
</ul>
<p><b>Note:</b></p> <p>If action is &quot;stop&quot;, a <b>STOP</b> event will eventually follow the <b>BLOCK_IO_ERROR</b> event.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_IMAGE_CORRUPTED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;&quot;, &quot;node-name&quot;: &quot;drive&quot;, &quot;fatal&quot;: false,
               &quot;msg&quot;: &quot;L2 table offset 0x2a2a2a00 unaligned (L1 index: 0)&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1648243240, &quot;microseconds&quot;: 906060 } }
</pre>
<dl> 
<dt><b>Event BLOCK_IO_ERROR (Since: 0.13)</b></dt> 
<dd>Emitted when a disk I/O error occurs</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qom-path</b> (<b>string</b>) -- path to the device object in the QOM tree (since 9.2)</li> <li><b>device</b> (<b>string</b>) -- device name. This is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</li> <li><b>node-name</b> (<b>string</b>, <i>optional</i>) -- node name. Note that errors may be reported for the root node that is directly attached to a guest device rather than for the node where the error occurred. The node name is not present if the drive is empty. (Since: 2.8)</li> <li><b>operation</b> (<b>IoOperationType</b>) -- I/O operation</li> <li><b>action</b> (<b>BlockErrorAction</b>) -- action that has been taken</li> <li><b>nospace</b> (<b>boolean</b>, <i>optional</i>) -- true if I/O error was caused due to a no-space condition. This key is only present if query-block's io-status is present, please see <b>query-block</b> documentation for more information (since: 2.2)</li> <li><b>reason</b> (<b>string</b>) -- human readable string describing the error cause. (This field is a debugging aid for humans, it should not be parsed by applications) (since: 2.2)</li>
</ul>
<p><b>Note:</b></p> <p>If action is &quot;stop&quot;, a <b>STOP</b> event will eventually follow the <b>BLOCK_IO_ERROR</b> event.</p><p><b>Note:</b></p> <p>This event is rate-limited, except if action is &quot;stop&quot;.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_IO_ERROR&quot;,
     &quot;data&quot;: { &quot;qom-path&quot;: &quot;/machine/unattached/device[0]&quot;,
               &quot;device&quot;: &quot;ide0-hd1&quot;,
               &quot;node-name&quot;: &quot;#block212&quot;,
               &quot;operation&quot;: &quot;write&quot;,
               &quot;action&quot;: &quot;stop&quot;,
               &quot;reason&quot;: &quot;No space left on device&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_COMPLETED (Since: 1.1)</b></dt> 
<dd>Emitted when a block job has completed</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- maximum progress value</li> <li><b>offset</b> (<b>int</b>) -- current progress value. On success this is equal to len. On failure this is less than len</li> <li><b>speed</b> (<b>int</b>) -- rate limit, bytes per second</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- error message. Only present on failure. This field contains a human-readable error message. There are no semantics other than that streaming has failed and clients should not try to interpret the error string</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_COMPLETED&quot;,
     &quot;data&quot;: { &quot;type&quot;: &quot;stream&quot;, &quot;device&quot;: &quot;virtio-disk0&quot;,
               &quot;len&quot;: 10737418240, &quot;offset&quot;: 10737418240,
               &quot;speed&quot;: 0 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267061043, &quot;microseconds&quot;: 959568 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_CANCELLED (Since: 1.1)</b></dt> 
<dd>Emitted when a block job has been cancelled</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- maximum progress value</li> <li><b>offset</b> (<b>int</b>) -- current progress value. On success this is equal to len. On failure this is less than len</li> <li><b>speed</b> (<b>int</b>) -- rate limit, bytes per second</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_CANCELLED&quot;,
     &quot;data&quot;: { &quot;type&quot;: &quot;stream&quot;, &quot;device&quot;: &quot;virtio-disk0&quot;,
               &quot;len&quot;: 10737418240, &quot;offset&quot;: 134217728,
               &quot;speed&quot;: 0 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267061043, &quot;microseconds&quot;: 959568 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_ERROR (Since: 1.3)</b></dt> 
<dd>Emitted when a block job encounters an error</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>operation</b> (<b>IoOperationType</b>) -- I/O operation</li> <li><b>action</b> (<b>BlockErrorAction</b>) -- action that has been taken</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_ERROR&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;ide0-hd1&quot;,
               &quot;operation&quot;: &quot;write&quot;,
               &quot;action&quot;: &quot;stop&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_READY (Since: 1.3)</b></dt> 
<dd>Emitted when a block job is ready to complete</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>device</b> (<b>string</b>) -- The job identifier. Originally the device name but other values are allowed since QEMU 2.7</li> <li><b>len</b> (<b>int</b>) -- maximum progress value</li> <li><b>offset</b> (<b>int</b>) -- current progress value. On success this is equal to len. On failure this is less than len</li> <li><b>speed</b> (<b>int</b>) -- rate limit, bytes per second</li>
</ul>
<p><b>Note:</b></p> <p>The &quot;ready to complete&quot; status is always reset by a <b>BLOCK_JOB_ERROR</b> event.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_READY&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;drive0&quot;, &quot;type&quot;: &quot;mirror&quot;, &quot;speed&quot;: 0,
               &quot;len&quot;: 2097152, &quot;offset&quot;: 2097152 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event BLOCK_JOB_PENDING (Since: 2.12)</b></dt> 
<dd>Emitted when a block job is awaiting explicit authorization to finalize graph changes via <b>job-finalize</b>. If this job is part of a transaction, it will not emit this event until the transaction has converged first.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>JobType</b>) -- job type</li> <li><b>id</b> (<b>string</b>) -- The job identifier.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BLOCK_JOB_PENDING&quot;,
     &quot;data&quot;: { &quot;type&quot;: &quot;mirror&quot;, &quot;id&quot;: &quot;backup_1&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Enum PreallocMode (Since: 2.2)</b></dt> 
<dd>Preallocation mode of QEMU image file</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- no preallocation</li> <li><b>metadata</b> -- preallocate only for metadata</li> <li><b>falloc</b> -- like <b>full</b> preallocation but allocate disk space by posix_fallocate() rather than writing data.</li> <li><b>full</b> -- preallocate all data by writing it to the device to ensure disk space is really available. This data may or may not be zero, depending on the image format and storage. <b>full</b> preallocation also sets up metadata correctly.</li>
</ul>
<dl> 
<dt><b>Event BLOCK_WRITE_THRESHOLD (Since: 2.3)</b></dt> 
<dd>Emitted when writes on block device reaches or exceeds the configured write threshold. For thin-provisioned devices, this means the device should be extended to avoid pausing for disk exhaustion. The event is one shot. Once triggered, it needs to be re-registered with another <b>block-set-write-threshold</b> command.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- graph node name on which the threshold was exceeded.</li> <li><b>amount-exceeded</b> (<b>int</b>) -- amount of data which exceeded the threshold, in bytes.</li> <li><b>write-threshold</b> (<b>int</b>) -- last configured threshold, in bytes.</li>
</ul>
<dl> 
<dt><b>Command block-set-write-threshold (Since: 2.3)</b></dt> 
<dd>Change the write threshold for a block drive. An event will be delivered if a write to this block drive crosses the configured threshold. The threshold is an offset, thus must be non-negative. Default is no write threshold. Setting the threshold to zero disables it. <p>This is useful to transparently resize thin-provisioned drives without the guest OS noticing.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- graph node name on which the threshold must be set.</li> <li><b>write-threshold</b> (<b>int</b>) -- configured threshold for the block device, bytes. Use 0 to disable the threshold.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-set-write-threshold&quot;,
     &quot;arguments&quot;: { &quot;node-name&quot;: &quot;mydev&quot;,
                    &quot;write-threshold&quot;: 17179869184 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command x-blockdev-change (Since: 2.7)</b></dt> 
<dd>This command is unstable/experimental. <p>Dynamically reconfigure the block driver state graph.</p> <p>Currently only supports adding and deleting quorum children. A child will be added at the end of the list of children. Its contents <i>must</i> be consistent with the other childrens' contents. Deleting a child that is not last in the list of children is problematic, because it &quot;renumbers&quot; the children following it.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>parent</b> (<b>string</b>) -- the id or name of the parent node.</li> <li><b>child</b> (<b>string</b>, <i>optional</i>) -- the name of a child to be deleted. Mutually exclusive with <b>node</b>.</li> <li><b>node</b> (<b>string</b>, <i>optional</i>) -- the name of the node to be added. Mutually exclusive with <b>child</b>.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
 <dl> 
<dt>Example: Add a new node to a quorum</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
      &quot;arguments&quot;: {
          &quot;driver&quot;: &quot;raw&quot;,
          &quot;node-name&quot;: &quot;new_node&quot;,
          &quot;file&quot;: { &quot;driver&quot;: &quot;file&quot;,
                    &quot;filename&quot;: &quot;test.raw&quot; } } }
 &lt;- { &quot;return&quot;: {} }
 -&gt; { &quot;execute&quot;: &quot;x-blockdev-change&quot;,
      &quot;arguments&quot;: { &quot;parent&quot;: &quot;disk1&quot;,
                     &quot;node&quot;: &quot;new_node&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Delete a quorum's node</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-blockdev-change&quot;,
      &quot;arguments&quot;: { &quot;parent&quot;: &quot;disk1&quot;,
                     &quot;child&quot;: &quot;children.1&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command x-blockdev-set-iothread (Since: 2.12)</b></dt> 
<dd>This command is unstable/experimental. <p>Move <b>node</b> and its children into the <b>iothread</b>. If <b>iothread</b> is null then move <b>node</b> and its children into the main loop.</p> <p>The node must not be attached to a BlockBackend.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- the name of the block driver node</li> <li><b>iothread</b> (<b>StrOrNull</b>) -- the name of the IOThread object or null for the main loop</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- true if the node and its children should be moved when a BlockBackend is already attached</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental and intended for test cases that need control over IOThreads only.</dd>
</dl>
 <dl> 
<dt>Example: Move a node into an IOThread</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-blockdev-set-iothread&quot;,
      &quot;arguments&quot;: { &quot;node-name&quot;: &quot;disk1&quot;,
                     &quot;iothread&quot;: &quot;iothread0&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Move a node into the main loop</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-blockdev-set-iothread&quot;,
      &quot;arguments&quot;: { &quot;node-name&quot;: &quot;disk1&quot;,
                     &quot;iothread&quot;: null } }
 &lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum QuorumOpType (Since: 2.6)</b></dt> 
<dd>An enumeration of the quorum operation types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>read</b> -- read operation</li> <li><b>write</b> -- write operation</li> <li><b>flush</b> -- flush operation</li>
</ul>
<dl> 
<dt><b>Event QUORUM_FAILURE (Since: 2.0)</b></dt> 
<dd>Emitted by the Quorum block driver if it fails to establish a quorum</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>reference</b> (<b>string</b>) -- device name if defined else node name</li> <li><b>sector-num</b> (<b>int</b>) -- number of the first sector of the failed read operation</li> <li><b>sectors-count</b> (<b>int</b>) -- failed read operation sector count</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;QUORUM_FAILURE&quot;,
     &quot;data&quot;: { &quot;reference&quot;: &quot;usr1&quot;, &quot;sector-num&quot;: 345435, &quot;sectors-count&quot;: 5 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1344522075, &quot;microseconds&quot;: 745528 } }
</pre>
<dl> 
<dt><b>Event QUORUM_REPORT_BAD (Since: 2.0)</b></dt> 
<dd>Emitted to report a corruption of a Quorum file</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>QuorumOpType</b>) -- quorum operation type (Since 2.6)</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- error message. Only present on failure. This field contains a human-readable error message. There are no semantics other than that the block layer reported an error and clients should not try to interpret the error string.</li> <li><b>node-name</b> (<b>string</b>) -- the graph node name of the block driver state</li> <li><b>sector-num</b> (<b>int</b>) -- number of the first sector of the failed read operation</li> <li><b>sectors-count</b> (<b>int</b>) -- failed read operation sector count</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example: Read operation</dt> 

</dl> 
<pre> &lt;- { &quot;event&quot;: &quot;QUORUM_REPORT_BAD&quot;,
      &quot;data&quot;: { &quot;node-name&quot;: &quot;node0&quot;, &quot;sector-num&quot;: 345435, &quot;sectors-count&quot;: 5,
                &quot;type&quot;: &quot;read&quot; },
      &quot;timestamp&quot;: { &quot;seconds&quot;: 1344522075, &quot;microseconds&quot;: 745528 } }
</pre>
 <dl> 
<dt>Example: Flush operation</dt> 

</dl> 
<pre> &lt;- { &quot;event&quot;: &quot;QUORUM_REPORT_BAD&quot;,
      &quot;data&quot;: { &quot;node-name&quot;: &quot;node0&quot;, &quot;sector-num&quot;: 0, &quot;sectors-count&quot;: 2097120,
                &quot;type&quot;: &quot;flush&quot;, &quot;error&quot;: &quot;Broken pipe&quot; },
      &quot;timestamp&quot;: { &quot;seconds&quot;: 1456406829, &quot;microseconds&quot;: 291763 } }
</pre>
<dl> 
<dt><b>Object BlockdevSnapshotInternal (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node to generate the snapshot from</li> <li><b>name</b> (<b>string</b>) -- the name of the internal snapshot to be created</li>
</ul>
<dl> 
<dt><b>Command blockdev-snapshot-internal-sync (Since: 1.7)</b></dt> 
<dd>Synchronously take an internal snapshot of a block device, when the format of the image used supports it. If the name is an empty string, or a snapshot with name already exists, the operation will fail.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockdevSnapshotInternal</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>device</b> is not a valid block device, GenericError</li> <li>If any snapshot matching <b>name</b> exists, or <b>name</b> is empty, GenericError</li> <li>If the format of the image used does not support it, GenericError</li>
</ul>

<p><b>Note:</b></p> <p>Only some image formats such as qcow2 and rbd support internal snapshots.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot-internal-sync&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;name&quot;: &quot;snapshot0&quot; }
   }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-snapshot-delete-internal-sync (Since: 1.7)</b></dt> 
<dd>Synchronously delete an internal snapshot of a block device, when the format of the image used support it. The snapshot is identified by name or id or both. One of the name or id is required. Return <b>SnapshotInfo</b> for the successfully deleted snapshot.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the device name or node-name of a root node to delete the snapshot from</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- optional the snapshot's ID to be deleted</li> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- optional the snapshot's name to be deleted</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>SnapshotInfo</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If <b>device</b> is not a valid block device, GenericError</li> <li>If snapshot not found, GenericError</li> <li>If the format of the image used does not support it, GenericError</li> <li>If <b>id</b> and <b>name</b> are both not specified, GenericError</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-snapshot-delete-internal-sync&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;ide-hd0&quot;,
                    &quot;name&quot;: &quot;snapshot0&quot; }
   }
&lt;- { &quot;return&quot;: {
                   &quot;id&quot;: &quot;1&quot;,
                   &quot;name&quot;: &quot;snapshot0&quot;,
                   &quot;vm-state-size&quot;: 0,
                   &quot;date-sec&quot;: 1000012,
                   &quot;date-nsec&quot;: 10,
                   &quot;vm-clock-sec&quot;: 100,
                   &quot;vm-clock-nsec&quot;: 20,
                   &quot;icount&quot;: 220414
     }
   }
</pre>
<dl> 
<dt><b>Object DummyBlockCoreForceArrays (Since: 8.0)</b></dt> 
<dd>Not used by QMP; hack to let us use BlockGraphInfoList internally</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unused-block-graph-info</b> (<b>[</b><b>BlockGraphInfo</b><b>]</b>) -- Not documented</dd>
</dl>
<h3>Additional block stuff (VM related)</h3> <dl> 
<dt><b>Enum BiosAtaTranslation (Since: 2.0)</b></dt> 
<dd>Policy that BIOS should use to interpret cylinder/head/sector addresses. Note that Bochs BIOS and SeaBIOS will not actually translate logical CHS to physical; instead, they will use logical block addressing.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>auto</b> -- If cylinder/heads/sizes are passed, choose between none and LBA depending on the size of the disk. If they are not passed, choose none if QEMU can guess that the disk had 16 or fewer heads, large if QEMU can guess that the disk had 131072 or fewer tracks across all heads (i.e. cylinders*heads&lt;131072), otherwise LBA.</li> <li><b>none</b> -- The physical disk geometry is equal to the logical geometry.</li> <li><b>lba</b> -- Assume 63 sectors per track and one of 16, 32, 64, 128 or 255 heads (if fewer than 255 are enough to cover the whole disk with 1024 cylinders/head). The number of cylinders/head is then computed based on the number of sectors and heads.</li> <li><b>large</b> -- The number of cylinders per head is scaled down to 1024 by correspondingly scaling up the number of heads.</li> <li><b>rechs</b> -- Same as <b>large</b>, but first convert a 16-head geometry to 15-head, by proportionally scaling up the number of cylinders/head.</li>
</ul>
<dl> 
<dt><b>Enum FloppyDriveType (Since: 2.6)</b></dt> 
<dd>Type of floppy drive to be emulated by the Floppy Disk Controller.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>144</b> -- 1.44MB 3.5&quot; drive</li> <li><b>288</b> -- 2.88MB 3.5&quot; drive</li> <li><b>120</b> -- 1.2MB 5.25&quot; drive</li> <li><b>none</b> -- No drive connected</li> <li><b>auto</b> -- Automatically determined by inserted media at boot</li>
</ul>
<dl> 
<dt><b>Object PRManagerInfo (Since: 3.0)</b></dt> 
<dd>Information about a persistent reservation manager</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the identifier of the persistent reservation manager</li> <li><b>connected</b> (<b>boolean</b>) -- true if the persistent reservation manager is connected to the underlying storage or helper</li>
</ul>
<dl> 
<dt><b>Command query-pr-managers (Since: 3.0)</b></dt> 
<dd>Return a list of information about each persistent reservation manager.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>PRManagerInfo</b><b>]</b> -- a list of manager info for each persistent reservation manager</dd>
</dl>
<dl> 
<dt><b>Command eject (Since: 0.14)</b></dt> 
<dd>Ejects the medium from a removable drive.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- Block device name</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- The name or QOM path of the guest device (since: 2.8)</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- If true, eject regardless of whether the drive is locked. If not specified, the default value is false.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>device</b> is deprecated. Use <b>id</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

<p><b>Note:</b></p> <p>Ejecting a device with no media results in success.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;eject&quot;, &quot;arguments&quot;: { &quot;id&quot;: &quot;ide1-0-1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-open-tray (Since: 2.5)</b></dt> 
<dd>Opens a block device's tray. If there is a block driver state tree inserted as a medium, it will become inaccessible to the guest (but it will remain associated to the block device, so closing the tray will make it accessible again). <p>If the tray was already open before, this will be a no-op.</p> <p>Once the tray opens, a <b>DEVICE_TRAY_MOVED</b> event is emitted. There are cases in which no such event will be generated, these include:</p> </dd>
</dl> <ul> <li>if the guest has locked the tray, <b>force</b> is false and the guest does not respond to the eject request</li> <li>if the BlockBackend denoted by <b>device</b> does not have a guest device attached to it</li> <li>if the guest device does not have an actual tray</li>
</ul>

<dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- Block device name</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- The name or QOM path of the guest device (since: 2.8)</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- if false (the default), an eject request will be sent to the guest if it has locked the tray (and the tray will not be opened immediately); if true, the tray will be opened regardless of whether it is locked</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>device</b> is deprecated. Use <b>id</b> instead.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-open-tray&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot; } }
&lt;- { &quot;timestamp&quot;: { &quot;seconds&quot;: 1418751016,
                    &quot;microseconds&quot;: 716996 },
     &quot;event&quot;: &quot;DEVICE_TRAY_MOVED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;ide1-cd0&quot;,
               &quot;id&quot;: &quot;ide0-1-0&quot;,
               &quot;tray-open&quot;: true } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-close-tray (Since: 2.5)</b></dt> 
<dd>Closes a block device's tray. If there is a block driver state tree associated with the block device (which is currently ejected), that tree will be loaded as the medium. <p>If the tray was already closed before, this will be a no-op.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- Block device name</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- The name or QOM path of the guest device (since: 2.8)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>device</b> is deprecated. Use <b>id</b> instead.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-close-tray&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot; } }
&lt;- { &quot;timestamp&quot;: { &quot;seconds&quot;: 1418751345,
                    &quot;microseconds&quot;: 272147 },
     &quot;event&quot;: &quot;DEVICE_TRAY_MOVED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;ide1-cd0&quot;,
               &quot;id&quot;: &quot;ide0-1-0&quot;,
               &quot;tray-open&quot;: false } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-remove-medium (Since: 2.12)</b></dt> 
<dd>Removes a medium (a block driver state tree) from a block device. That block device's tray must currently be open (unless there is no attached guest device). <p>If the tray is open and there is no medium inserted, this will be a no-op.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- The name or QOM path of the guest device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-remove-medium&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot; } }
&lt;- { &quot;error&quot;: { &quot;class&quot;: &quot;GenericError&quot;,
                &quot;desc&quot;: &quot;Tray of device 'ide0-1-0' is not open&quot; } }
-&gt; { &quot;execute&quot;: &quot;blockdev-open-tray&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot; } }
&lt;- { &quot;timestamp&quot;: { &quot;seconds&quot;: 1418751627,
                    &quot;microseconds&quot;: 549958 },
     &quot;event&quot;: &quot;DEVICE_TRAY_MOVED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;ide1-cd0&quot;,
               &quot;id&quot;: &quot;ide0-1-0&quot;,
               &quot;tray-open&quot;: true } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;blockdev-remove-medium&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command blockdev-insert-medium (Since: 2.12)</b></dt> 
<dd>Inserts a medium (a block driver state tree) into a block device. That block device's tray must currently be open (unless there is no attached guest device) and there must be no medium inserted already.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The name or QOM path of the guest device</li> <li><b>node-name</b> (<b>string</b>) -- name of a node in the block driver state graph</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;blockdev-add&quot;,
     &quot;arguments&quot;: {
         &quot;node-name&quot;: &quot;node0&quot;,
         &quot;driver&quot;: &quot;raw&quot;,
         &quot;file&quot;: { &quot;driver&quot;: &quot;file&quot;,
                   &quot;filename&quot;: &quot;fedora.iso&quot; } } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;blockdev-insert-medium&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot;,
                    &quot;node-name&quot;: &quot;node0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum BlockdevChangeReadOnlyMode (Since: 2.3)</b></dt> 
<dd>Specifies the new read-only mode of a block device subject to the <b>blockdev-change-medium</b> command.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>retain</b> -- Retains the current read-only mode</li> <li><b>read-only</b> -- Makes the device read-only</li> <li><b>read-write</b> -- Makes the device writable</li>
</ul>
<dl> 
<dt><b>Command blockdev-change-medium (Since: 2.5)</b></dt> 
<dd>Changes the medium inserted into a block device by ejecting the current medium and loading a new image file which is inserted as the new medium (this command combines <b>blockdev-open-tray</b>, <b>blockdev-remove-medium</b>, <b>blockdev-insert-medium</b> and <b>blockdev-close-tray</b>).</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- Block device name</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- The name or QOM path of the guest device (since: 2.8)</li> <li><b>filename</b> (<b>string</b>) -- filename of the new image to be loaded</li> <li><b>format</b> (<b>string</b>, <i>optional</i>) -- format to open the new image with (defaults to the probed format)</li> <li><b>read-only-mode</b> (<b>BlockdevChangeReadOnlyMode</b>, <i>optional</i>) -- change the read-only mode of the device; defaults to 'retain'</li> <li><b>force</b> (<b>boolean</b>, <i>optional</i>) -- if false (the default), an eject request through <b>blockdev-open-tray</b> will be sent to the guest if it has locked the tray (and the tray will not be opened immediately); if true, the tray will be opened regardless of whether it is locked. (since 7.1)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>device</b> is deprecated. Use <b>id</b> instead.</dd>
</dl>
 <dl> 
<dt>Example: Change a removable medium</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;blockdev-change-medium&quot;,
      &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot;,
                     &quot;filename&quot;: &quot;/srv/images/Fedora-12-x86_64-DVD.iso&quot;,
                     &quot;format&quot;: &quot;raw&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Load a read-only medium into a writable drive</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;blockdev-change-medium&quot;,
      &quot;arguments&quot;: { &quot;id&quot;: &quot;floppyA&quot;,
                     &quot;filename&quot;: &quot;/srv/images/ro.img&quot;,
                     &quot;format&quot;: &quot;raw&quot;,
                     &quot;read-only-mode&quot;: &quot;retain&quot; } }
 &lt;- { &quot;error&quot;:
      { &quot;class&quot;: &quot;GenericError&quot;,
        &quot;desc&quot;: &quot;Could not open '/srv/images/ro.img': Permission denied&quot; } }
 -&gt; { &quot;execute&quot;: &quot;blockdev-change-medium&quot;,
      &quot;arguments&quot;: { &quot;id&quot;: &quot;floppyA&quot;,
                     &quot;filename&quot;: &quot;/srv/images/ro.img&quot;,
                     &quot;format&quot;: &quot;raw&quot;,
                     &quot;read-only-mode&quot;: &quot;read-only&quot; } }
 &lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event DEVICE_TRAY_MOVED (Since: 1.1)</b></dt> 
<dd>Emitted whenever the tray of a removable device is moved by the guest or by HMP/QMP commands</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- Block device name. This is always present for compatibility reasons, but it can be empty (&quot;&quot;) if the image does not have a device name associated.</li> <li><b>id</b> (<b>string</b>) -- The name or QOM path of the guest device (since 2.8)</li> <li><b>tray-open</b> (<b>boolean</b>) -- true if the tray has been opened or false if it has been closed</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;DEVICE_TRAY_MOVED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;ide1-cd0&quot;,
               &quot;id&quot;: &quot;/machine/unattached/device[22]&quot;,
               &quot;tray-open&quot;: true
     },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event PR_MANAGER_STATUS_CHANGED (Since: 3.0)</b></dt> 
<dd>Emitted whenever the connected status of a persistent reservation manager changes.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The id of the PR manager object</li> <li><b>connected</b> (<b>boolean</b>) -- true if the PR manager is connected to a backend</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;PR_MANAGER_STATUS_CHANGED&quot;,
     &quot;data&quot;: { &quot;id&quot;: &quot;pr-helper0&quot;,
               &quot;connected&quot;: true
     },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1519840375, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Command block_set_io_throttle (Since: 1.1)</b></dt> 
<dd>Change I/O throttle limits for a block drive. <p>Since QEMU 2.4, each device with I/O limits is member of a throttle group.</p> <p>If two or more devices are members of the same group, the limits will apply to the combined I/O of the whole group in a round-robin fashion. Therefore, setting new I/O limits to a device will affect the whole group.</p> <p>The name of the group can be specified using the 'group' parameter. If the parameter is unset, it is assumed to be the current group of that device. If it's not in any group yet, the name of the device will be used as the name for its group.</p> <p>The 'group' parameter can also be used to move a device to a different group. In this case the limits specified in the parameters will be applied to the new group only.</p> <p>I/O limits can be disabled by setting all of them to 0. In this case the device will be removed from its group and the rest of its members will not be affected. The 'group' parameter is ignored.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockIOThrottle</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>device</b> is not a valid block device, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block_set_io_throttle&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;virtio-blk-pci0/virtio-backend&quot;,
                    &quot;bps&quot;: 0,
                    &quot;bps_rd&quot;: 0,
                    &quot;bps_wr&quot;: 0,
                    &quot;iops&quot;: 512,
                    &quot;iops_rd&quot;: 0,
                    &quot;iops_wr&quot;: 0,
                    &quot;bps_max&quot;: 0,
                    &quot;bps_rd_max&quot;: 0,
                    &quot;bps_wr_max&quot;: 0,
                    &quot;iops_max&quot;: 0,
                    &quot;iops_rd_max&quot;: 0,
                    &quot;iops_wr_max&quot;: 0,
                    &quot;bps_max_length&quot;: 0,
                    &quot;iops_size&quot;: 0 } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block_set_io_throttle&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;ide0-1-0&quot;,
                    &quot;bps&quot;: 1000000,
                    &quot;bps_rd&quot;: 0,
                    &quot;bps_wr&quot;: 0,
                    &quot;iops&quot;: 0,
                    &quot;iops_rd&quot;: 0,
                    &quot;iops_wr&quot;: 0,
                    &quot;bps_max&quot;: 8000000,
                    &quot;bps_rd_max&quot;: 0,
                    &quot;bps_wr_max&quot;: 0,
                    &quot;iops_max&quot;: 0,
                    &quot;iops_rd_max&quot;: 0,
                    &quot;iops_wr_max&quot;: 0,
                    &quot;bps_max_length&quot;: 60,
                    &quot;iops_size&quot;: 0 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command block-latency-histogram-set (Since: 4.0)</b></dt> 
<dd>Manage read, write and flush latency histograms for the device. <p>If only <b>id</b> parameter is specified, remove all present latency histograms for the device. Otherwise, add/reset some of (or all) latency histograms.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The name or QOM path of the guest device.</li> <li><b>boundaries</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of interval boundary values (see description in <b>BlockLatencyHistogramInfo</b> definition). If specified, all latency histograms are removed, and empty ones created for all io types with intervals corresponding to <b>boundaries</b> (except for io types, for which specific boundaries are set through the following parameters).</li> <li><b>boundaries-read</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of interval boundary values for read latency histogram. If specified, old read latency histogram is removed, and empty one created with intervals corresponding to <b>boundaries-read</b>. The parameter has higher priority then <b>boundaries</b>.</li> <li><b>boundaries-write</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of interval boundary values for write latency histogram.</li> <li><b>boundaries-zap</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of interval boundary values for zone append write latency histogram.</li> <li><b>boundaries-flush</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of interval boundary values for flush latency histogram.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>if device is not found or any boundary arrays are invalid.</dd>
</dl>

 <dl> 
<dt>Example:</dt> 
<dd> <p>Set new histograms for all io types with intervals [0, 10), [10, 50), [50, 100), [100, +inf):</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-latency-histogram-set&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;drive0&quot;,
                    &quot;boundaries&quot;: [10, 50, 100] } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Set new histogram only for write, other histograms will remain not changed (or not created):</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-latency-histogram-set&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;drive0&quot;,
                    &quot;boundaries-write&quot;: [10, 50, 100] } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Set new histograms with the following intervals:</p> </dd>
</dl> <ul> <li>read, flush: [0, 10), [10, 50), [50, 100), [100, +inf)</li> <li>write: [0, 1000), [1000, 5000), [5000, +inf)</li>
</ul>
 
<pre>-&gt; { &quot;execute&quot;: &quot;block-latency-histogram-set&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;drive0&quot;,
                    &quot;boundaries&quot;: [10, 50, 100],
                    &quot;boundaries-write&quot;: [1000, 5000] } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Remove all latency histograms:</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;block-latency-histogram-set&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;drive0&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h3>Block device exports</h3> <dl> 
<dt><b>Object NbdServerOptionsBase</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>handshake-max-seconds</b> (<b>int</b>, <i>optional</i>) -- Time limit, in seconds, at which a client that has not completed the negotiation handshake will be disconnected, or 0 for no limit (since 10.0; default: 10).</li> <li><b>tls-creds</b> (<b>string</b>, <i>optional</i>) -- ID of the TLS credentials object (since 2.6).</li> <li><b>tls-authz</b> (<b>string</b>, <i>optional</i>) -- ID of the QAuthZ authorization object used to validate the client's x509 distinguished name. This object is is only resolved at time of use, so can be deleted and recreated on the fly while the NBD server is active. If missing, it will default to denying access (since 4.0).</li> <li><b>max-connections</b> (<b>int</b>, <i>optional</i>) -- The maximum number of connections to allow at the same time, 0 for unlimited. Setting this to 1 also stops the server from advertising multiple client support (since 5.2; default: 100).</li>
</ul>
<dl> 
<dt><b>Object NbdServerOptions</b></dt> 
<dd>Keep this type consistent with the <b>NbdServerOptionsLegacy</b> type. The only intended difference is using <b>SocketAddress</b> instead of <b>SocketAddressLegacy</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddress</b>) -- Address on which to listen (since 4.2).</li> <li>The members of <b>NbdServerOptionsBase</b>.</li>
</ul>
<dl> 
<dt><b>Object NbdServerOptionsLegacy</b></dt> 
<dd>Keep this type consistent with the <b>NbdServerOptions</b> type. The only intended difference is using <b>SocketAddressLegacy</b> instead of <b>SocketAddress</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddressLegacy</b>) -- Address on which to listen (since 1.3).</li> <li>The members of <b>NbdServerOptionsBase</b>.</li>
</ul>
<dl> 
<dt><b>Command nbd-server-start (Since: 1.3)</b></dt> 
<dd>Start an NBD server listening on the given host and port. Block devices can then be exported using <b>nbd-server-add</b>. The NBD server will present them as named exports; for example, another QEMU instance could refer to them as &quot;nbd:HOST:PORT:exportname=NAME&quot;.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>NbdServerOptionsLegacy</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>if the server is already running</dd>
</dl>

<dl> 
<dt><b>Object BlockExportOptionsNbdBase (Since: 5.0)</b></dt> 
<dd>An NBD block export (common options shared between <b>nbd-server-add</b> and the NBD branch of <b>block-export-add</b>).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- Export name. If unspecified, the <b>device</b> parameter is used as the export name. (Since 2.12)</li> <li><b>description</b> (<b>string</b>, <i>optional</i>) -- Free-form description of the export, up to 4096 bytes. (Since 5.0)</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsNbd (Since: 5.2)</b></dt> 
<dd>An NBD block export (distinct options used in the NBD branch of <b>block-export-add</b>).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bitmaps</b> (<b>[</b><b>BlockDirtyBitmapOrStr</b><b>]</b>, <i>optional</i>) -- Also export each of the named dirty bitmaps reachable from <b>device</b>, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:dirty-bitmap:BITMAP&quot; to inspect each bitmap. Since 7.1 bitmap may be specified by node/name pair.</li> <li><b>allocation-depth</b> (<b>boolean</b>, <i>optional</i>) -- Also export the allocation depth map for <b>device</b>, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:allocation-depth&quot; to inspect allocation details. (since 5.2)</li> <li>The members of <b>BlockExportOptionsNbdBase</b>.</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsVhostUserBlk (Since: 5.2)</b></dt> 
<dd>A vhost-user-blk block export.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddress</b>) -- The vhost-user socket on which to listen. Both 'unix' and 'fd' <b>SocketAddress</b> types are supported. Passed fds must be UNIX domain sockets.</li> <li><b>logical-block-size</b> (<b>int</b>, <i>optional</i>) -- Logical block size in bytes. Defaults to 512 bytes.</li> <li><b>num-queues</b> (<b>int</b>, <i>optional</i>) -- Number of request virtqueues. Must be greater than 0. Defaults to 1.</li>
</ul>
<dl> 
<dt><b>Enum FuseExportAllowOther (Since: 6.1)</b></dt> 
<dd>Possible allow_other modes for FUSE exports.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- Do not pass allow_other as a mount option.</li> <li><b>on</b> -- Pass allow_other as a mount option.</li> <li><b>auto</b> -- Try mounting with allow_other first, and if that fails, retry without allow_other.</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsFuse (Since: 6.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_FUSE</b> <p>Options for exporting a block graph node on some (file) mountpoint as a raw image.</p> <p>Multi-threading note: The FUSE export supports multi-threading. Currently, requests are distributed across these threads in a round-robin fashion, i.e. independently of the CPU core from which a request originates.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mountpoint</b> (<b>string</b>) -- Path on which to export the block device via FUSE. This must point to an existing regular file.</li> <li><b>growable</b> (<b>boolean</b>, <i>optional</i>) -- Whether writes beyond the EOF should grow the block node accordingly. (default: false)</li> <li><b>allow-other</b> (<b>FuseExportAllowOther</b>, <i>optional</i>) -- If this is off, only QEMU's user is allowed access to this export. That cannot be changed even with chmod or chown. Enabling this option will allow other users access to the export with the FUSE mount option &quot;allow_other&quot;. Note that using allow_other as a non-root user requires user_allow_other to be enabled in the global fuse.conf configuration file. In auto mode (the default), the FUSE export driver will first attempt to mount the export with allow_other, and if that fails, try again without. (since 6.1; default: auto)</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptionsVduseBlk (Since: 7.1)</b></dt> 
<dd>A vduse-blk block export.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of VDUSE device (must be unique across the host).</li> <li><b>num-queues</b> (<b>int</b>, <i>optional</i>) -- the number of virtqueues. Defaults to 1.</li> <li><b>queue-size</b> (<b>int</b>, <i>optional</i>) -- the size of virtqueue. Defaults to 256.</li> <li><b>logical-block-size</b> (<b>int</b>, <i>optional</i>) -- Logical block size in bytes. Range [512, PAGE_SIZE] and must be power of 2. Defaults to 512 bytes.</li> <li><b>serial</b> (<b>string</b>, <i>optional</i>) -- the serial number of virtio block device. Defaults to empty string.</li>
</ul>
<dl> 
<dt><b>Object NbdServerAddOptions (Since: 5.0)</b></dt> 
<dd>An NBD block export, per legacy <b>nbd-server-add</b> command.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The device name or node name of the node to be exported</li> <li><b>writable</b> (<b>boolean</b>, <i>optional</i>) -- Whether clients should be able to write to the device via the NBD connection (default false).</li> <li><b>bitmap</b> (<b>string</b>, <i>optional</i>) -- Also export a single dirty bitmap reachable from <b>device</b>, so the NBD client can use NBD_OPT_SET_META_CONTEXT with the metadata context name &quot;qemu:dirty-bitmap:BITMAP&quot; to inspect the bitmap (since 4.0).</li> <li>The members of <b>BlockExportOptionsNbdBase</b>.</li>
</ul>
<dl> 
<dt><b>Command nbd-server-add (Since: 1.3)</b></dt> 
<dd>This command is deprecated. <p>Export a block node to QEMU's embedded NBD server.</p> <p>The export name will be used as the id for the resulting block export.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>NbdServerAddOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>block-export-add</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the server is not running</li> <li>if an export with the same name already exists</li>
</ul>

<dl> 
<dt><b>Enum BlockExportRemoveMode (Since: 2.12)</b></dt> 
<dd>Mode for removing a block export.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>safe</b> -- Remove export if there are no existing connections, fail otherwise.</li> <li><b>hard</b> -- Drop all connections immediately and remove export.</li>
</ul>
<dl> 
<dt><b>Command nbd-server-remove (Since: 2.12)</b></dt> 
<dd>This command is deprecated. <p>Remove NBD export by name.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Block export id.</li> <li><b>mode</b> (<b>BlockExportRemoveMode</b>, <i>optional</i>) -- Mode of command operation. See <b>BlockExportRemoveMode</b> description. Default is 'safe'.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- This command is deprecated. Use <b>block-export-del</b> instead.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the server is not running</li> <li>if export is not found</li> <li>if mode is 'safe' and there are existing connections</li>
</ul>

<dl> 
<dt><b>Command nbd-server-stop (Since: 1.3)</b></dt> 
<dd>Stop QEMU's embedded NBD server, and unregister all devices previously added via <b>nbd-server-add</b>.</dd>
</dl><dl> 
<dt><b>Enum BlockExportType (Since: 4.2)</b></dt> 
<dd>An enumeration of block export types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>nbd</b> -- NBD export</li> <li><b>vhost-user-blk</b> -- vhost-user-blk export (since 5.2)</li> <li><b>fuse</b> -- FUSE export (since: 6.0)</li> <li><b>vduse-blk</b> -- vduse-blk export (since 7.1)</li>
</ul>
<dl> 
<dt><b>Object BlockExportOptions (Since: 4.2)</b></dt> 
<dd>Describes a block export, i.e. how single node should be exported on an external interface.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>BlockExportType</b>) -- Block export type</li> <li><b>id</b> (<b>string</b>) -- A unique identifier for the block export (across all export types)</li> <li><b>node-name</b> (<b>string</b>) -- The node name of the block node to be exported (since: 5.2)</li> <li><b>writable</b> (<b>boolean</b>, <i>optional</i>) -- True if clients should be able to write to the export (default false)</li> <li><b>writethrough</b> (<b>boolean</b>, <i>optional</i>) -- If true, caches are flushed after every write request to the export before completion is signalled. (since: 5.2; default: false)</li> <li><b>iothread</b> (<b>BlockExportIothreads</b>, <i>optional</i>) -- The name(s) of one or more iothread object(s) where the export will run. The default is to use the thread currently associated with the block node. (since: 5.2; multi-threading since 10.1)</li> <li><b>fixed-iothread</b> (<b>boolean</b>, <i>optional</i>) -- True prevents the block node from being moved to another thread while the export is active. If true and <b>iothread</b> is given, export creation fails if the block node cannot be moved to the iothread. Must not be true when giving multiple iothreads for <b>iothread</b>. The default is false. (since: 5.2)</li> <li><b>allow-inactive</b> (<b>boolean</b>, <i>optional</i>) -- If true, the export allows the exported node to be inactive. If it is created for an inactive block node, the node remains inactive. If the export type doesn't support running on an inactive node, an error is returned. If false, inactive block nodes are automatically activated before creating the export and trying to inactivate them later fails. (since: 10.0; default: false)</li> <li>When <b>type</b> is <b>nbd</b>: The members of <b>BlockExportOptionsNbd</b>.</li> <li>When <b>type</b> is <b>vhost-user-blk</b>: The members of <b>BlockExportOptionsVhostUserBlk</b>.</li> <li>When <b>type</b> is <b>fuse</b>: The members of <b>BlockExportOptionsFuse</b>.</li> <li>When <b>type</b> is <b>vduse-blk</b>: The members of <b>BlockExportOptionsVduseBlk</b>.</li>
</ul>
<dl> 
<dt><b>Alternate BlockExportIothreads (Since: 10.1)</b></dt> 
<dd>Specify a single or multiple I/O threads in which to run a block export's I/O.</dd>
</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>single</b> (<b>string</b>) -- Run the export's I/O in the given single I/O thread.</li> <li><b>multi</b> (<b>[</b><b>string</b><b>]</b>) -- Use multi-threading across the given set of I/O threads, which must not be empty. Note: Passing a single I/O thread via this variant is still treated as multi-threading, which is different from using the <b>single</b> variant. In particular, even if there only is a single I/O thread in the set, export types that do not support multi-threading will generally reject this variant, and BlockExportOptions.fixed-iothread is always incompatible with it.</li>
</ul>
<dl> 
<dt><b>Command block-export-add (Since: 5.2)</b></dt> 
<dd>Creates a new block export.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>BlockExportOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Command block-export-del (Since: 5.2)</b></dt> 
<dd>Request to remove a block export. This drops the user's reference to the export, but the export may still stay around after this command returns until the shutdown of the export has completed.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- Block export id.</li> <li><b>mode</b> (<b>BlockExportRemoveMode</b>, <i>optional</i>) -- Mode of command operation. See <b>BlockExportRemoveMode</b> description. Default is 'safe'.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the export is not found</li> <li>if <b>mode</b> is 'safe' and the export is still in use (e.g. by existing client connections)</li>
</ul>

<dl> 
<dt><b>Event BLOCK_EXPORT_DELETED (Since: 5.2)</b></dt> 
<dd>Emitted when a block export is removed and its id can be reused.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- Block export id.</dd>
</dl>
<dl> 
<dt><b>Object BlockExportInfo (Since: 5.2)</b></dt> 
<dd>Information about a single block export.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The unique identifier for the block export</li> <li><b>type</b> (<b>BlockExportType</b>) -- The block export type</li> <li><b>node-name</b> (<b>string</b>) -- The node name of the block node that is exported</li> <li><b>shutting-down</b> (<b>boolean</b>) -- True if the export is shutting down (e.g. after a <b>block-export-del</b> command, but before the shutdown has completed)</li>
</ul>
<dl> 
<dt><b>Command query-block-exports (Since: 5.2)</b></dt> 

</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>BlockExportInfo</b><b>]</b> -- A list describing all block exports</dd>
</dl>
<h2>CHARACTER DEVICES</h2> <dl> 
<dt><b>Object ChardevInfo (Since: 0.14)</b></dt> 
<dd>Information about a character device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>label</b> (<b>string</b>) -- the label of the character device</li> <li><b>filename</b> (<b>string</b>) -- the filename of the character device</li> <li><b>frontend-open</b> (<b>boolean</b>) -- shows whether the frontend device attached to this backend (e.g. with the chardev=... option) is in open or closed state (since 2.1)</li>
</ul>
<p><b>Note:</b></p> <p><b>filename</b> is encoded using the QEMU command line character device encoding. See the QEMU man page for details.</p><dl> 
<dt><b>Command query-chardev (Since: 0.14)</b></dt> 
<dd>Return information about current character devices.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ChardevInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-chardev&quot; }
&lt;- {
      &quot;return&quot;: [
         {
            &quot;label&quot;: &quot;charchannel0&quot;,
            &quot;filename&quot;: &quot;unix:/var/lib/libvirt/qemu/seabios.rhel6.agent,server=on&quot;,
            &quot;frontend-open&quot;: false
         },
         {
            &quot;label&quot;: &quot;charmonitor&quot;,
            &quot;filename&quot;: &quot;unix:/var/lib/libvirt/qemu/seabios.rhel6.monitor,server=on&quot;,
            &quot;frontend-open&quot;: true
         },
         {
            &quot;label&quot;: &quot;charserial0&quot;,
            &quot;filename&quot;: &quot;pty:/dev/pts/2&quot;,
            &quot;frontend-open&quot;: true
         }
      ]
   }
</pre>
<dl> 
<dt><b>Object ChardevBackendInfo (Since: 2.0)</b></dt> 
<dd>Information about a character device backend</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- The backend name</dd>
</dl>
<dl> 
<dt><b>Command query-chardev-backends (Since: 2.0)</b></dt> 
<dd>Return information about character device backends.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ChardevBackendInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-chardev-backends&quot; }
&lt;- {
      &quot;return&quot;:[
         {
            &quot;name&quot;:&quot;udp&quot;
         },
         {
            &quot;name&quot;:&quot;tcp&quot;
         },
         {
            &quot;name&quot;:&quot;unix&quot;
         },
         {
            &quot;name&quot;:&quot;spiceport&quot;
         }
      ]
   }
</pre>
<dl> 
<dt><b>Enum DataFormat (Since: 1.4)</b></dt> 
<dd>An enumeration of data format.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>utf8</b> -- Data is a UTF-8 string (RFC 3629)</li> <li><b>base64</b> -- Data is Base64 encoded binary (RFC 3548)</li>
</ul>
<dl> 
<dt><b>Command ringbuf-write (Since: 1.4)</b></dt> 
<dd>Write to a ring buffer character device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the ring buffer character device name</li> <li><b>data</b> (<b>string</b>) -- data to write</li> <li><b>format</b> (<b>DataFormat</b>, <i>optional</i>) -- <p>data encoding (default 'utf8').</p> </li>
</ul> <ul> <li>base64: data must be base64 encoded text. Its binary decoding gets written.</li> <li>utf8: data's UTF-8 encoding is written</li> <li>data itself is always Unicode regardless of format, like any other string.</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;ringbuf-write&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;foo&quot;,
                    &quot;data&quot;: &quot;abcdefgh&quot;,
                    &quot;format&quot;: &quot;utf8&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command ringbuf-read (Since: 1.4)</b></dt> 
<dd>Read from a ring buffer character device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- the ring buffer character device name</li> <li><b>size</b> (<b>int</b>) -- how many bytes to read at most</li> <li><b>format</b> (<b>DataFormat</b>, <i>optional</i>) -- <p>data encoding (default 'utf8').</p> </li>
</ul> <ul> <li>base64: the data read is returned in base64 encoding.</li> <li>utf8: the data read is interpreted as UTF-8. Bug: can screw up when the buffer contains invalid UTF-8 sequences, NUL characters, after the ring buffer lost data, and when reading stops because the size limit is reached.</li> <li>The return value is always Unicode regardless of format, like any other string.</li>
</ul>

<dl> 
<dt><b>Return</b></dt> 
<dd><b>string</b> -- data read from the device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;ringbuf-read&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;foo&quot;,
                    &quot;size&quot;: 1000,
                    &quot;format&quot;: &quot;utf8&quot; } }
&lt;- { &quot;return&quot;: &quot;abcdefgh&quot; }
</pre>
<dl> 
<dt><b>Object ChardevCommon (Since: 2.6)</b></dt> 
<dd>Configuration shared across all chardev backends</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>logfile</b> (<b>string</b>, <i>optional</i>) -- The name of a logfile to save output</li> <li><b>logappend</b> (<b>boolean</b>, <i>optional</i>) -- true to append instead of truncate (default to false to truncate)</li> <li><b>logtimestamp</b> (<b>boolean</b>, <i>optional</i>) -- true to insert timestamps into logfile (default false) (since 11.0)</li>
</ul>
<dl> 
<dt><b>Object ChardevFile (Since: 1.4)</b></dt> 
<dd>Configuration info for file chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>string</b>, <i>optional</i>) -- The name of the input file</li> <li><b>out</b> (<b>string</b>) -- The name of the output file</li> <li><b>append</b> (<b>boolean</b>, <i>optional</i>) -- Open the file in append mode (default false to truncate) (Since 2.6)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevHostdev (Since: 1.4)</b></dt> 
<dd>Configuration info for device and pipe chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>) -- The name of the special file for the device, i.e. /dev/ttyS0 on Unix or COM1: on Windows</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevSocket (Since: 1.4)</b></dt> 
<dd>Configuration info for (stream) socket chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddressLegacy</b>) -- socket address to listen on (server=true) or connect to (server=false)</li> <li><b>tls-creds</b> (<b>string</b>, <i>optional</i>) -- the ID of the TLS credentials object (since 2.6)</li> <li><b>tls-authz</b> (<b>string</b>, <i>optional</i>) -- the ID of the QAuthZ authorization object against which the client's x509 distinguished name will be validated. This object is only resolved at time of use, so can be deleted and recreated on the fly while the chardev server is active. If missing, it will default to denying access (since 4.0)</li> <li><b>server</b> (<b>boolean</b>, <i>optional</i>) -- create server socket (default: true)</li> <li><b>wait</b> (<b>boolean</b>, <i>optional</i>) -- wait for incoming connection on server sockets (default: false). Silently ignored with server: false. This use is deprecated.</li> <li><b>nodelay</b> (<b>boolean</b>, <i>optional</i>) -- set TCP_NODELAY socket option (default: false)</li> <li><b>telnet</b> (<b>boolean</b>, <i>optional</i>) -- enable telnet protocol on server sockets (default: false)</li> <li><b>tn3270</b> (<b>boolean</b>, <i>optional</i>) -- enable tn3270 protocol on server sockets (default: false) (Since: 2.10)</li> <li><b>websocket</b> (<b>boolean</b>, <i>optional</i>) -- enable websocket protocol on server sockets (default: false) (Since: 3.1)</li> <li><b>reconnect-ms</b> (<b>int</b>, <i>optional</i>) -- For a client socket, if a socket is disconnected, then attempt a reconnect after the given number of milliseconds. Setting this to zero disables this function. (default: 0) (Since: 9.2)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevUdp (Since: 1.5)</b></dt> 
<dd>Configuration info for datagram socket chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>remote</b> (<b>SocketAddressLegacy</b>) -- remote address</li> <li><b>local</b> (<b>SocketAddressLegacy</b>, <i>optional</i>) -- local address</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevMux (Since: 1.5)</b></dt> 
<dd>Configuration info for mux chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- name of the base chardev.</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevHub (Since: 10.0)</b></dt> 
<dd>Configuration info for hub chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardevs</b> (<b>[</b><b>string</b><b>]</b>) -- IDs to be added to this hub (maximum 4 devices).</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevStdio (Since: 1.5)</b></dt> 
<dd>Configuration info for stdio chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>signal</b> (<b>boolean</b>, <i>optional</i>) -- Allow signals (such as SIGINT triggered by ^C) be delivered to QEMU. Default: true.</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevSpiceChannel (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Configuration info for spice vm channel chardevs.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>string</b>) -- kind of channel (for example vdagent).</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevSpicePort (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Configuration info for spice port chardevs.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fqdn</b> (<b>string</b>) -- name of the channel (see docs/spice-port-fqdn.txt)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevDBus (Since: 7.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_DBUS_DISPLAY</b> <p>Configuration info for DBus chardevs.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- name of the channel (following docs/spice-port-fqdn.txt)</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevVC (Since: 1.5)</b></dt> 
<dd>Configuration info for virtual console chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>width</b> (<b>int</b>, <i>optional</i>) -- console width, in pixels</li> <li><b>height</b> (<b>int</b>, <i>optional</i>) -- console height, in pixels</li> <li><b>cols</b> (<b>int</b>, <i>optional</i>) -- console width, in chars</li> <li><b>rows</b> (<b>int</b>, <i>optional</i>) -- console height, in chars</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<p><b>Note:</b></p> <p>The options are only effective when the VNC or SDL graphical display backend is active. They are ignored with the GTK, Spice, VNC and D-Bus display backends.</p><dl> 
<dt><b>Object ChardevRingbuf (Since: 1.5)</b></dt> 
<dd>Configuration info for ring buffer chardevs.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- ring buffer size, must be power of two, default is 65536</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevQemuVDAgent (Since: 6.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE_PROTOCOL</b> <p>Configuration info for QEMU vdagent implementation.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mouse</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable mouse, default is enabled.</li> <li><b>clipboard</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable clipboard, default is disabled.</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevPty (Since: 9.2)</b></dt> 
<dd>Configuration info for pty implementation.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>, <i>optional</i>) -- optional path to create a symbolic link that points to the allocated PTY</li> <li>The members of <b>ChardevCommon</b>.</li>
</ul>
<dl> 
<dt><b>Enum ChardevBackendKind (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>file</b> -- regular files</li> <li><b>serial</b> -- serial host device</li> <li><b>parallel</b> -- parallel host device</li> <li><b>pipe</b> -- pipes (since 1.5)</li> <li><b>socket</b> -- stream socket</li> <li><b>udp</b> -- datagram socket (since 1.5)</li> <li><b>pty</b> -- pseudo-terminal</li> <li><b>null</b> -- provides no input, throws away output</li> <li><b>mux</b> -- (since 1.5)</li> <li><b>hub</b> -- (since 10.0)</li> <li><b>msmouse</b> -- emulated Microsoft serial mouse (since 1.5)</li> <li><b>wctablet</b> -- emulated Wacom Penpartner serial tablet (since 2.9)</li> <li><b>braille</b> -- Baum Braille device (since 1.5)</li> <li><b>testdev</b> -- device for test-suite control (since 2.2)</li> <li><b>stdio</b> -- standard I/O (since 1.5)</li> <li><b>console</b> -- Windows console (since 1.5)</li> <li><b>spicevmc</b> -- spice vm channel (since 1.5)</li> <li><b>spiceport</b> -- Spice port channel (since 1.5)</li> <li><b>qemu-vdagent</b> -- Spice vdagent (since 6.1)</li> <li><b>dbus</b> -- D-Bus channel (since 7.0)</li> <li><b>vc</b> -- virtual console (since 1.5)</li> <li><b>ringbuf</b> -- memory ring buffer (since 1.6)</li> <li><b>memory</b> -- synonym for <b>ringbuf</b> (since 1.5)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>memory</b> is deprecated. Use <b>ringbuf</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object ChardevFileWrapper (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevFile</b>) -- Configuration info for file chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevHostdevWrapper (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevHostdev</b>) -- Configuration info for device and pipe chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevSocketWrapper (Since: 1.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevSocket</b>) -- Configuration info for (stream) socket chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevUdpWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevUdp</b>) -- Configuration info for datagram socket chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevCommonWrapper (Since: 2.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevCommon</b>) -- Configuration shared across all chardev backends</dd>
</dl>
<dl> 
<dt><b>Object ChardevMuxWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevMux</b>) -- Configuration info for mux chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevHubWrapper (Since: 10.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevHub</b>) -- Configuration info for hub chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevStdioWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevStdio</b>) -- Configuration info for stdio chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevSpiceChannelWrapper (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevSpiceChannel</b>) -- Configuration info for spice vm channel chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevSpicePortWrapper (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevSpicePort</b>) -- Configuration info for spice port chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevQemuVDAgentWrapper (Since: 6.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE_PROTOCOL</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevQemuVDAgent</b>) -- Configuration info for QEMU vdagent implementation</dd>
</dl>
<dl> 
<dt><b>Object ChardevDBusWrapper (Since: 7.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_DBUS_DISPLAY</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevDBus</b>) -- Configuration info for DBus chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevVCWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevVC</b>) -- Configuration info for virtual console chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevRingbufWrapper (Since: 1.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevRingbuf</b>) -- Configuration info for ring buffer chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevPtyWrapper (Since: 9.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>ChardevPty</b>) -- Configuration info for pty chardevs</dd>
</dl>
<dl> 
<dt><b>Object ChardevBackend (Since: 1.4)</b></dt> 
<dd>Configuration info for the new chardev backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>ChardevBackendKind</b>) -- backend type</li> <li>When <b>type</b> is <b>file</b>: The members of <b>ChardevFileWrapper</b>.</li> <li>When <b>type</b> is <b>serial</b>: The members of <b>ChardevHostdevWrapper</b>.</li> <li>When <b>type</b> is <b>parallel</b>: The members of <b>ChardevHostdevWrapper</b>.</li> <li>When <b>type</b> is <b>pipe</b>: The members of <b>ChardevHostdevWrapper</b>.</li> <li>When <b>type</b> is <b>socket</b>: The members of <b>ChardevSocketWrapper</b>.</li> <li>When <b>type</b> is <b>udp</b>: The members of <b>ChardevUdpWrapper</b>.</li> <li>When <b>type</b> is <b>pty</b>: The members of <b>ChardevPtyWrapper</b>.</li> <li>When <b>type</b> is <b>null</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>mux</b>: The members of <b>ChardevMuxWrapper</b>.</li> <li>When <b>type</b> is <b>hub</b>: The members of <b>ChardevHubWrapper</b>.</li> <li>When <b>type</b> is <b>msmouse</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>wctablet</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>braille</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>testdev</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>stdio</b>: The members of <b>ChardevStdioWrapper</b>.</li> <li>When <b>type</b> is <b>console</b>: The members of <b>ChardevCommonWrapper</b>.</li> <li>When <b>type</b> is <b>spicevmc</b>: The members of <b>ChardevSpiceChannelWrapper</b>.</li> <li>When <b>type</b> is <b>spiceport</b>: The members of <b>ChardevSpicePortWrapper</b>.</li> <li>When <b>type</b> is <b>qemu-vdagent</b>: The members of <b>ChardevQemuVDAgentWrapper</b>.</li> <li>When <b>type</b> is <b>dbus</b>: The members of <b>ChardevDBusWrapper</b>.</li> <li>When <b>type</b> is <b>vc</b>: The members of <b>ChardevVCWrapper</b>.</li> <li>When <b>type</b> is <b>ringbuf</b>: The members of <b>ChardevRingbufWrapper</b>.</li> <li>When <b>type</b> is <b>memory</b>: The members of <b>ChardevRingbufWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object ChardevReturn (Since: 1.4)</b></dt> 
<dd>Return info about the chardev backend just created.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>pty</b> (<b>string</b>, <i>optional</i>) -- name of the slave pseudoterminal device, present if and only if a chardev of type 'pty' was created</dd>
</dl>
<dl> 
<dt><b>Command chardev-add (Since: 1.4)</b></dt> 
<dd>Add a character device backend</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the chardev's ID, must be unique</li> <li><b>backend</b> (<b>ChardevBackend</b>) -- backend type and parameters</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>ChardevReturn</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-add&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;foo&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;null&quot;, &quot;data&quot; : {} } } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-add&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;bar&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;file&quot;,
                                   &quot;data&quot; : { &quot;out&quot; : &quot;/tmp/bar.log&quot; } } } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-add&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;baz&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;pty&quot;, &quot;data&quot; : {} } } }
&lt;- { &quot;return&quot;: { &quot;pty&quot; : &quot;/dev/pty/42&quot; } }
</pre>
<dl> 
<dt><b>Command chardev-change (Since: 2.10)</b></dt> 
<dd>Change a character device backend</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the chardev's ID, must exist</li> <li><b>backend</b> (<b>ChardevBackend</b>) -- new backend type and parameters</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>ChardevReturn</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;chardev-change&quot;,
     &quot;arguments&quot; : { &quot;id&quot; : &quot;baz&quot;,
                     &quot;backend&quot; : { &quot;type&quot; : &quot;pty&quot;, &quot;data&quot; : {} } } }
&lt;- { &quot;return&quot;: { &quot;pty&quot; : &quot;/dev/pty/42&quot; } }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; {&quot;execute&quot; : &quot;chardev-change&quot;,
    &quot;arguments&quot; : {
        &quot;id&quot; : &quot;charchannel2&quot;,
        &quot;backend&quot; : {
            &quot;type&quot; : &quot;socket&quot;,
            &quot;data&quot; : {
                &quot;addr&quot; : {
                    &quot;type&quot; : &quot;unix&quot; ,
                    &quot;data&quot; : {
                        &quot;path&quot; : &quot;/tmp/charchannel2.socket&quot;
                    }
                 },
                 &quot;server&quot; : true,
                 &quot;wait&quot; : false }}}}
&lt;- {&quot;return&quot;: {}}
</pre>
<dl> 
<dt><b>Command chardev-remove (Since: 1.4)</b></dt> 
<dd>Remove a character device backend</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the chardev's ID, must exist and not be in use</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;chardev-remove&quot;, &quot;arguments&quot;: { &quot;id&quot; : &quot;foo&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command chardev-send-break (Since: 2.10)</b></dt> 
<dd>Send a break to a character device</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the chardev's ID, must exist</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;chardev-send-break&quot;, &quot;arguments&quot;: { &quot;id&quot; : &quot;foo&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event VSERPORT_CHANGE (Since: 2.1)</b></dt> 
<dd>Emitted when the guest opens or closes a virtio-serial port.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- device identifier of the virtio-serial port</li> <li><b>open</b> (<b>boolean</b>) -- true if the guest has opened the virtio-serial port</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;VSERPORT_CHANGE&quot;,
     &quot;data&quot;: { &quot;id&quot;: &quot;channel0&quot;, &quot;open&quot;: true },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1401385907, &quot;microseconds&quot;: 422329 } }
</pre>
<h2>DUMP GUEST MEMORY</h2> <dl> 
<dt><b>Enum DumpGuestMemoryFormat (Since: 2.0)</b></dt> 
<dd>An enumeration of guest-memory-dump's format.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>elf</b> -- elf format</li> <li><b>kdump-zlib</b> -- makedumpfile flattened, kdump-compressed format with zlib compression</li> <li><b>kdump-lzo</b> -- makedumpfile flattened, kdump-compressed format with lzo compression</li> <li><b>kdump-snappy</b> -- makedumpfile flattened, kdump-compressed format with snappy compression</li> <li><b>kdump-raw-zlib</b> -- raw assembled kdump-compressed format with zlib compression (since 8.2)</li> <li><b>kdump-raw-lzo</b> -- raw assembled kdump-compressed format with lzo compression (since 8.2)</li> <li><b>kdump-raw-snappy</b> -- raw assembled kdump-compressed format with snappy compression (since 8.2)</li> <li><b>win-dmp</b> -- Windows full crashdump format, can be used instead of ELF converting (since 2.13)</li>
</ul>
<dl> 
<dt><b>Command dump-guest-memory (Since: 1.2)</b></dt> 
<dd>Dump guest's memory to vmcore. It is a synchronous operation that can take very long depending on the amount of guest memory.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>paging</b> (<b>boolean</b>) -- <p>if true, do paging to get guest's memory mapping. This allows using gdb to process the core file.</p> <p><b>Important</b>: this option can make QEMU allocate several gigabytes of RAM. This can happen for a large guest, or a malicious guest pretending to be large.</p> <p>Also, paging=true has the following limitations:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The guest may be in a catastrophic state or can have corrupted memory, which cannot be trusted</dd> 
<dt>2.</dt> 
<dd>The guest can be in real-mode even if paging is enabled. For example, the guest uses ACPI to sleep, and ACPI sleep state goes in real-mode</dd> 
<dt>3.</dt> 
<dd>Currently only supported on i386 and x86_64.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd><b>protocol</b> (<b>string</b>) -- <p>the filename or file descriptor of the vmcore. The supported protocols are:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>file: the protocol starts with &quot;file:&quot;, and the following string is the file's path.</dd> 
<dt>2.</dt> 
<dd>fd: the protocol starts with &quot;fd:&quot;, and the following string is the fd's name.</dd>
</dl>

<ul> <li><b>detach</b> (<b>boolean</b>, <i>optional</i>) -- if true, QMP will return immediately rather than waiting for the dump to finish. The user can track progress using <b>query-dump</b>. (since 2.6).</li> <li><b>begin</b> (<b>int</b>, <i>optional</i>) -- if specified, the starting physical address.</li> <li><b>length</b> (<b>int</b>, <i>optional</i>) -- if specified, the memory size, in bytes. If you don't want to dump all guest's memory, please specify the start <b>begin</b> and <b>length</b></li> <li><b>format</b> (<b>DumpGuestMemoryFormat</b>, <i>optional</i>) -- if specified, the format of guest memory dump. But non-elf format is conflict with paging and filter, ie. <b>paging</b>, <b>begin</b> and <b>length</b> is not allowed to be specified with non-elf <b>format</b> at the same time (since 2.0)</li>
</ul>
<p><b>Note:</b></p> <p>All boolean arguments default to false.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;dump-guest-memory&quot;,
     &quot;arguments&quot;: { &quot;paging&quot;: false, &quot;protocol&quot;: &quot;fd:dump&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum DumpStatus (Since: 2.6)</b></dt> 
<dd>Describe the status of a long-running background guest memory dump.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- no <b>dump-guest-memory</b> has started yet.</li> <li><b>active</b> -- there is one dump running in background.</li> <li><b>completed</b> -- the last dump has finished successfully.</li> <li><b>failed</b> -- the last dump has failed.</li>
</ul>
<dl> 
<dt><b>Object DumpQueryResult (Since: 2.6)</b></dt> 
<dd>The result format for <b>query-dump</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>status</b> (<b>DumpStatus</b>) -- enum of <b>DumpStatus</b>, which shows current dump status</li> <li><b>completed</b> (<b>int</b>) -- bytes written in latest dump (uncompressed)</li> <li><b>total</b> (<b>int</b>) -- total bytes to be written in latest dump (uncompressed)</li>
</ul>
<dl> 
<dt><b>Command query-dump (Since: 2.6)</b></dt> 
<dd>Query latest dump status.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>DumpQueryResult</b> -- An object showing the dump status.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-dump&quot; }
&lt;- { &quot;return&quot;: { &quot;status&quot;: &quot;active&quot;, &quot;completed&quot;: 1024000,
                 &quot;total&quot;: 2048000 } }
</pre>
<dl> 
<dt><b>Event DUMP_COMPLETED (Since: 2.6)</b></dt> 
<dd>Emitted when background dump has completed</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>result</b> (<b>DumpQueryResult</b>) -- final dump status</li> <li><b>error</b> (<b>string</b>, <i>optional</i>) -- human-readable error string that provides hint on why dump failed. Only presents on failure. The user should not try to interpret the error string.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;DUMP_COMPLETED&quot;,
     &quot;data&quot;: { &quot;result&quot;: { &quot;total&quot;: 1090650112, &quot;status&quot;: &quot;completed&quot;,
                           &quot;completed&quot;: 1090650112 } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1648244171, &quot;microseconds&quot;: 950316 } }
</pre>
<dl> 
<dt><b>Object DumpGuestMemoryCapability (Since: 2.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>formats</b> (<b>[</b><b>DumpGuestMemoryFormat</b><b>]</b>) -- the available formats for <b>dump-guest-memory</b></dd>
</dl>
<dl> 
<dt><b>Command query-dump-guest-memory-capability (Since: 2.0)</b></dt> 
<dd>Return the available formats for <b>dump-guest-memory</b></dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>DumpGuestMemoryCapability</b> -- An object listing available formats for <b>dump-guest-memory</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-dump-guest-memory-capability&quot; }
&lt;- { &quot;return&quot;: { &quot;formats&quot;:
                 [&quot;elf&quot;, &quot;kdump-zlib&quot;, &quot;kdump-lzo&quot;, &quot;kdump-snappy&quot;] } }
</pre>
<h2>NET DEVICES</h2> <dl> 
<dt><b>Command set_link (Since: 0.14)</b></dt> 
<dd>Sets the link status of a virtual network adapter.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the device name of the virtual network adapter</li> <li><b>up</b> (<b>boolean</b>) -- true to set the link status to be up</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>name</b> is not a valid network device, DeviceNotFound</dd>
</dl>

<p><b>Note:</b></p> <p>Not all network adapters support setting link status. This command will succeed even if the network adapter does not support link status notification.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;set_link&quot;,
     &quot;arguments&quot;: { &quot;name&quot;: &quot;e1000.0&quot;, &quot;up&quot;: false } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command netdev_add (Since: 0.14)</b></dt> 
<dd>Add a network backend. <p>Additional arguments depend on the type.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>Netdev</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>type</b> is not a valid network backend, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;netdev_add&quot;,
     &quot;arguments&quot;: { &quot;type&quot;: &quot;user&quot;, &quot;id&quot;: &quot;netdev1&quot;,
                    &quot;dnssearch&quot;: [ { &quot;str&quot;: &quot;example.org&quot; } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command netdev_del (Since: 0.14)</b></dt> 
<dd>Remove a network backend.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the name of the network backend to remove</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>id</b> is not a valid network backend, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;netdev_del&quot;, &quot;arguments&quot;: { &quot;id&quot;: &quot;netdev1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object NetLegacyNicOptions (Since: 1.2)</b></dt> 
<dd>Create a new Network Interface Card.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>netdev</b> (<b>string</b>, <i>optional</i>) -- id of -netdev to connect to</li> <li><b>macaddr</b> (<b>string</b>, <i>optional</i>) -- MAC address</li> <li><b>model</b> (<b>string</b>, <i>optional</i>) -- device model (e1000, rtl8139, virtio etc.)</li> <li><b>addr</b> (<b>string</b>, <i>optional</i>) -- PCI device address</li> <li><b>vectors</b> (<b>int</b>, <i>optional</i>) -- number of MSI-x vectors, 0 to disable MSI-X</li>
</ul>
<dl> 
<dt><b>Object String (Since: 1.2)</b></dt> 
<dd>A fat type wrapping 'str', to be embedded in lists.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>str</b> (<b>string</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object NetDevPasstOptions (Since: 10.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_PASST</b> <p>Unprivileged user-mode network connectivity using passt</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>, <i>optional</i>) -- Filename of the passt program to run (by default 'passt', and use PATH)</li> <li><b>quiet</b> (<b>boolean</b>, <i>optional</i>) -- don't print informational messages (default, passed as '--quiet')</li> <li><b>vhost-user</b> (<b>boolean</b>, <i>optional</i>) -- enable vhost-user</li> <li><b>mtu</b> (<b>int</b>, <i>optional</i>) -- assign MTU via DHCP/NDP</li> <li><b>address</b> (<b>string</b>, <i>optional</i>) -- IPv4 or IPv6 address</li> <li><b>netmask</b> (<b>string</b>, <i>optional</i>) -- IPv4 mask</li> <li><b>mac</b> (<b>string</b>, <i>optional</i>) -- source MAC address</li> <li><b>gateway</b> (<b>string</b>, <i>optional</i>) -- IPv4 or IPv6 address as gateway</li> <li><b>interface</b> (<b>string</b>, <i>optional</i>) -- interface for addresses and routes</li> <li><b>outbound</b> (<b>string</b>, <i>optional</i>) -- bind to address as outbound source</li> <li><b>outbound-if4</b> (<b>string</b>, <i>optional</i>) -- bind to outbound interface for IPv4</li> <li><b>outbound-if6</b> (<b>string</b>, <i>optional</i>) -- bind to outbound interface for IPv6</li> <li><b>dns</b> (<b>string</b>, <i>optional</i>) -- IPv4 or IPv6 address as DNS</li> <li><b>search</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- search domains</li> <li><b>fqdn</b> (<b>string</b>, <i>optional</i>) -- FQDN to configure client with</li> <li><b>dhcp-dns</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable DNS list in DHCP/DHCPv6/NDP</li> <li><b>dhcp-search</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable list in DHCP/DHCPv6/NDP</li> <li><b>map-host-loopback</b> (<b>string</b>, <i>optional</i>) -- addresse to refer to host</li> <li><b>map-guest-addr</b> (<b>string</b>, <i>optional</i>) -- addr to translate to guest's address</li> <li><b>dns-forward</b> (<b>string</b>, <i>optional</i>) -- forward DNS queries sent to</li> <li><b>dns-host</b> (<b>string</b>, <i>optional</i>) -- host nameserver to direct queries to</li> <li><b>tcp</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable TCP</li> <li><b>udp</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable UDP</li> <li><b>icmp</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable ICMP</li> <li><b>dhcp</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable DHCP</li> <li><b>ndp</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable NDP</li> <li><b>dhcpv6</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable DHCPv6</li> <li><b>ra</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable route advertisements</li> <li><b>freebind</b> (<b>boolean</b>, <i>optional</i>) -- bind to any address for forwarding</li> <li><b>ipv4</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable IPv4</li> <li><b>ipv6</b> (<b>boolean</b>, <i>optional</i>) -- enable/disable IPv6</li> <li><b>tcp-ports</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- TCP ports to forward</li> <li><b>udp-ports</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- UDP ports to forward</li> <li><b>param</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- parameter to pass to passt command</li>
</ul>
<dl> 
<dt><b>Object NetdevUserOptions (Since: 1.2)</b></dt> 
<dd>Use the user mode network stack which requires no administrator privilege to run.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>hostname</b> (<b>string</b>, <i>optional</i>) -- client hostname reported by the builtin DHCP server</li> <li><b>restrict</b> (<b>boolean</b>, <i>optional</i>) -- isolate the guest from the host</li> <li><b>ipv4</b> (<b>boolean</b>, <i>optional</i>) -- whether to support IPv4, default true for enabled (since 2.6)</li> <li><b>ipv6</b> (<b>boolean</b>, <i>optional</i>) -- whether to support IPv6, default true for enabled (since 2.6)</li> <li><b>ip</b> (<b>string</b>, <i>optional</i>) -- legacy parameter, use net= instead</li> <li><b>net</b> (<b>string</b>, <i>optional</i>) -- IP network address that the guest will see, in the form addr[/netmask] The netmask is optional, and can be either in the form a.b.c.d or as a number of valid top-most bits. Default is 10.0.2.0/24.</li> <li><b>host</b> (<b>string</b>, <i>optional</i>) -- guest-visible address of the host</li> <li><b>tftp</b> (<b>string</b>, <i>optional</i>) -- root directory of the built-in TFTP server</li> <li><b>bootfile</b> (<b>string</b>, <i>optional</i>) -- BOOTP filename, for use with tftp=</li> <li><b>dhcpstart</b> (<b>string</b>, <i>optional</i>) -- the first of the 16 IPs the built-in DHCP server can assign</li> <li><b>dns</b> (<b>string</b>, <i>optional</i>) -- guest-visible address of the virtual nameserver</li> <li><b>dnssearch</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- list of DNS suffixes to search, passed as DHCP option to the guest</li> <li><b>domainname</b> (<b>string</b>, <i>optional</i>) -- guest-visible domain name of the virtual nameserver (since 3.0)</li> <li><b>ipv6-prefix</b> (<b>string</b>, <i>optional</i>) -- IPv6 network prefix (default is fec0::). The network prefix is given in the usual hexadecimal IPv6 address notation. (since 2.6)</li> <li><b>ipv6-prefixlen</b> (<b>int</b>, <i>optional</i>) -- IPv6 network prefix length (default is 64) (since 2.6)</li> <li><b>ipv6-host</b> (<b>string</b>, <i>optional</i>) -- guest-visible IPv6 address of the host (since 2.6)</li> <li><b>ipv6-dns</b> (<b>string</b>, <i>optional</i>) -- guest-visible IPv6 address of the virtual nameserver (since 2.6)</li> <li><b>smb</b> (<b>string</b>, <i>optional</i>) -- root directory of the built-in SMB server</li> <li><b>smbserver</b> (<b>string</b>, <i>optional</i>) -- IP address of the built-in SMB server</li> <li><b>hostfwd</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- redirect incoming TCP, UDP or UNIX host connections to guest endpoints</li> <li><b>guestfwd</b> (<b>[</b><b>String</b><b>]</b>, <i>optional</i>) -- forward guest TCP connections</li> <li><b>tftp-server-name</b> (<b>string</b>, <i>optional</i>) -- RFC2132 &quot;TFTP server name&quot; string (Since 3.1)</li>
</ul>
<dl> 
<dt><b>Object NetdevTapOptions (Since: 1.2)</b></dt> 
<dd>Used to configure a host TAP network interface backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>ifname</b> (<b>string</b>, <i>optional</i>) -- interface name</li> <li><b>fd</b> (<b>string</b>, <i>optional</i>) -- file descriptor of an already opened tap</li> <li><b>fds</b> (<b>string</b>, <i>optional</i>) -- multiple file descriptors of already opened multiqueue capable tap</li> <li><b>script</b> (<b>string</b>, <i>optional</i>) -- script to initialize the interface</li> <li><b>downscript</b> (<b>string</b>, <i>optional</i>) -- script to shut down the interface</li> <li><b>br</b> (<b>string</b>, <i>optional</i>) -- bridge name (since 2.8)</li> <li><b>helper</b> (<b>string</b>, <i>optional</i>) -- command to execute to configure bridge</li> <li><b>sndbuf</b> (<b>int</b>, <i>optional</i>) -- send buffer limit. Understands [TGMKkb] suffixes.</li> <li><b>vnet_hdr</b> (<b>boolean</b>, <i>optional</i>) -- enable the IFF_VNET_HDR flag on the tap interface</li> <li><b>vhost</b> (<b>boolean</b>, <i>optional</i>) -- enable vhost-net network accelerator</li> <li><b>vhostfd</b> (<b>string</b>, <i>optional</i>) -- file descriptor of an already opened vhost net device</li> <li><b>vhostfds</b> (<b>string</b>, <i>optional</i>) -- file descriptors of multiple already opened vhost net devices</li> <li><b>vhostforce</b> (<b>boolean</b>, <i>optional</i>) -- vhost on for non-MSIX virtio guests</li> <li><b>queues</b> (<b>int</b>, <i>optional</i>) -- number of queues to be created for multiqueue capable tap</li> <li><b>poll-us</b> (<b>int</b>, <i>optional</i>) -- maximum number of microseconds that could be spent on busy polling for tap (since 2.7)</li>
</ul>
<dl> 
<dt><b>Object NetdevSocketOptions (Since: 1.2)</b></dt> 
<dd>Socket netdevs are used to establish a network connection to another QEMU virtual machine via a TCP socket.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fd</b> (<b>string</b>, <i>optional</i>) -- file descriptor of an already opened socket</li> <li><b>listen</b> (<b>string</b>, <i>optional</i>) -- port number, and optional hostname, to listen on</li> <li><b>connect</b> (<b>string</b>, <i>optional</i>) -- port number, and optional hostname, to connect to</li> <li><b>mcast</b> (<b>string</b>, <i>optional</i>) -- UDP multicast address and port number</li> <li><b>localaddr</b> (<b>string</b>, <i>optional</i>) -- source address and port for multicast and udp packets</li> <li><b>udp</b> (<b>string</b>, <i>optional</i>) -- UDP unicast address and port number</li>
</ul>
<dl> 
<dt><b>Object NetdevL2TPv3Options (Since: 2.1)</b></dt> 
<dd>Configure an Ethernet over L2TPv3 tunnel.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>src</b> (<b>string</b>) -- source address</li> <li><b>dst</b> (<b>string</b>) -- destination address</li> <li><b>srcport</b> (<b>string</b>, <i>optional</i>) -- source port - mandatory for udp, optional for ip</li> <li><b>dstport</b> (<b>string</b>, <i>optional</i>) -- destination port - mandatory for udp, optional for ip</li> <li><b>ipv6</b> (<b>boolean</b>, <i>optional</i>) -- force the use of ipv6</li> <li><b>udp</b> (<b>boolean</b>, <i>optional</i>) -- use the udp version of l2tpv3 encapsulation</li> <li><b>cookie64</b> (<b>boolean</b>, <i>optional</i>) -- use 64 bit cookies</li> <li><b>counter</b> (<b>boolean</b>, <i>optional</i>) -- have sequence counter</li> <li><b>pincounter</b> (<b>boolean</b>, <i>optional</i>) -- pin sequence counter to zero - workaround for buggy implementations or networks with packet reorder</li> <li><b>txcookie</b> (<b>int</b>, <i>optional</i>) -- 32 or 64 bit transmit cookie</li> <li><b>rxcookie</b> (<b>int</b>, <i>optional</i>) -- 32 or 64 bit receive cookie</li> <li><b>txsession</b> (<b>int</b>) -- 32 bit transmit session</li> <li><b>rxsession</b> (<b>int</b>, <i>optional</i>) -- 32 bit receive session - if not specified set to the same value as transmit</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- additional offset - allows the insertion of additional application-specific data before the packet payload</li>
</ul>
<dl> 
<dt><b>Object NetdevVdeOptions (Since: 1.2)</b></dt> 
<dd>Connect to a vde switch running on the host.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sock</b> (<b>string</b>, <i>optional</i>) -- socket path</li> <li><b>port</b> (<b>int</b>, <i>optional</i>) -- port number</li> <li><b>group</b> (<b>string</b>, <i>optional</i>) -- group owner of socket</li> <li><b>mode</b> (<b>int</b>, <i>optional</i>) -- permissions for socket</li>
</ul>
<dl> 
<dt><b>Object NetdevBridgeOptions (Since: 1.2)</b></dt> 
<dd>Connect a host TAP network interface to a host bridge device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>br</b> (<b>string</b>, <i>optional</i>) -- bridge name</li> <li><b>helper</b> (<b>string</b>, <i>optional</i>) -- command to execute to configure bridge</li>
</ul>
<dl> 
<dt><b>Object NetdevHubPortOptions (Since: 1.2)</b></dt> 
<dd>Connect two or more net clients through a software hub.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>hubid</b> (<b>int</b>) -- hub identifier number</li> <li><b>netdev</b> (<b>string</b>, <i>optional</i>) -- used to connect hub to a netdev instead of a device (since 2.12)</li>
</ul>
<dl> 
<dt><b>Object NetdevNetmapOptions (Since: 2.0)</b></dt> 
<dd>Connect a client to a netmap-enabled NIC or to a VALE switch port</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>ifname</b> (<b>string</b>) -- Either the name of an existing network interface supported by netmap, or the name of a VALE port (created on the fly). A VALE port name is in the form 'valeXXX:YYY', where XXX and YYY are non-negative integers. XXX identifies a switch and YYY identifies a port of the switch. VALE ports having the same XXX are therefore connected to the same switch.</li> <li><b>devname</b> (<b>string</b>, <i>optional</i>) -- path of the netmap device (default: '/dev/netmap').</li>
</ul>
<dl> 
<dt><b>Enum AFXDPMode (Since: 8.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_AF_XDP</b> <p>Attach mode for a default XDP program</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>skb</b> -- generic mode, no driver support necessary</li> <li><b>native</b> -- DRV mode, program is attached to a driver, packets are passed to the socket without allocation of skb.</li>
</ul>
<dl> 
<dt><b>Object NetdevAFXDPOptions (Since: 8.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_AF_XDP</b> <p>AF_XDP network backend</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>ifname</b> (<b>string</b>) -- The name of an existing network interface.</li> <li><b>mode</b> (<b>AFXDPMode</b>, <i>optional</i>) -- Attach mode for a default XDP program. If not specified, then 'native' will be tried first, then 'skb'.</li> <li><b>force-copy</b> (<b>boolean</b>, <i>optional</i>) -- Force XDP copy mode even if device supports zero-copy. (default: false)</li> <li><b>queues</b> (<b>int</b>, <i>optional</i>) -- number of queues to be used for multiqueue interfaces (default: 1).</li> <li><b>start-queue</b> (<b>int</b>, <i>optional</i>) -- Use <b>queues</b> starting from this queue number (default: 0).</li> <li><b>inhibit</b> (<b>boolean</b>, <i>optional</i>) -- Don't load a default XDP program, use one already loaded to the interface (default: false). Requires <b>sock-fds</b> or <b>map-path</b>.</li> <li><b>sock-fds</b> (<b>string</b>, <i>optional</i>) -- A colon (:) separated list of file descriptors for already open but not bound AF_XDP sockets in the queue order. One fd per queue. These descriptors should already be added into XDP socket map for corresponding queues. <b>sock-fds</b> and <b>map-path</b> are mutually exclusive. Requires <b>inhibit</b>.</li> <li><b>map-path</b> (<b>string</b>, <i>optional</i>) -- The path to a pinned xsk map to push file descriptors for bound AF_XDP sockets into. <b>map-path</b> and <b>sock-fds</b> are mutually exclusive. Requires <b>inhibit</b>. (Since 10.1)</li> <li><b>map-start-index</b> (<b>int</b>, <i>optional</i>) -- Use <b>map-path</b> to insert xsk sockets starting from this index number (default: 0). Requires <b>map-path</b>. (Since 10.1)</li>
</ul>
<dl> 
<dt><b>Object NetdevVhostUserOptions (Since: 2.1)</b></dt> 
<dd>Vhost-user network backend</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- name of a unix socket chardev</li> <li><b>vhostforce</b> (<b>boolean</b>, <i>optional</i>) -- vhost on for non-MSIX virtio guests (default: false).</li> <li><b>queues</b> (<b>int</b>, <i>optional</i>) -- number of queues to be created for multiqueue vhost-user (default: 1) (Since 2.5)</li>
</ul>
<dl> 
<dt><b>Object NetdevVhostVDPAOptions (Since: 5.1)</b></dt> 
<dd>Vhost-vdpa network backend <p>vDPA device is a device that uses a datapath which complies with the virtio specifications with a vendor specific control path.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>vhostdev</b> (<b>string</b>, <i>optional</i>) -- path of vhost-vdpa device (default:'/dev/vhost-vdpa-0')</li> <li><b>vhostfd</b> (<b>string</b>, <i>optional</i>) -- file descriptor of an already opened vhost vdpa device</li> <li><b>queues</b> (<b>int</b>, <i>optional</i>) -- number of queues to be created for multiqueue vhost-vdpa (default: 1)</li> <li><b>x-svq</b> (<b>boolean</b>, <i>optional</i>) -- Start device with (experimental) shadow virtqueue. (Since 7.1) (default: false)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Member <b>x-svq</b> is experimental.</dd>
</dl>
<dl> 
<dt><b>Object NetdevVmnetHostOptions (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VMNET</b> <p>vmnet (host mode) network backend.</p> <p>Allows the vmnet interface to communicate with other vmnet interfaces that are in host mode and also with the host.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>start-address</b> (<b>string</b>, <i>optional</i>) -- The starting IPv4 address to use for the interface. Must be in the private IP range (RFC 1918). Must be specified along with <b>end-address</b> and <b>subnet-mask</b>. This address is used as the gateway address. The subsequent address up to and including end-address are placed in the DHCP pool.</li> <li><b>end-address</b> (<b>string</b>, <i>optional</i>) -- The DHCP IPv4 range end address to use for the interface. Must be in the private IP range (RFC 1918). Must be specified along with <b>start-address</b> and <b>subnet-mask</b>.</li> <li><b>subnet-mask</b> (<b>string</b>, <i>optional</i>) -- The IPv4 subnet mask to use on the interface. Must be specified along with <b>start-address</b> and <b>subnet-mask</b>.</li> <li><b>isolated</b> (<b>boolean</b>, <i>optional</i>) -- Enable isolation for this interface. Interface isolation ensures that vmnet interface is not able to communicate with any other vmnet interfaces. Only communication with host is allowed. Requires at least macOS Big Sur 11.0.</li> <li><b>net-uuid</b> (<b>string</b>, <i>optional</i>) -- The identifier (UUID) to uniquely identify the isolated network vmnet interface should be added to. If set, no DHCP service is provided for this interface and network communication is allowed only with other interfaces added to this network identified by the UUID. Requires at least macOS Big Sur 11.0.</li>
</ul>
<dl> 
<dt><b>Object NetdevVmnetSharedOptions (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VMNET</b> <p>vmnet (shared mode) network backend.</p> <p>Allows traffic originating from the vmnet interface to reach the Internet through a network address translator (NAT). The vmnet interface can communicate with the host and with other shared mode interfaces on the same subnet. If no DHCP settings, subnet mask and IPv6 prefix specified, the interface can communicate with any of other interfaces in shared mode.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>start-address</b> (<b>string</b>, <i>optional</i>) -- The starting IPv4 address to use for the interface. Must be in the private IP range (RFC 1918). Must be specified along with <b>end-address</b> and <b>subnet-mask</b>. This address is used as the gateway address. The subsequent address up to and including end-address are placed in the DHCP pool.</li> <li><b>end-address</b> (<b>string</b>, <i>optional</i>) -- The DHCP IPv4 range end address to use for the interface. Must be in the private IP range (RFC 1918). Must be specified along with <b>start-address</b> and <b>subnet-mask</b>.</li> <li><b>subnet-mask</b> (<b>string</b>, <i>optional</i>) -- The IPv4 subnet mask to use on the interface. Must be specified along with <b>start-address</b> and <b>subnet-mask</b>.</li> <li><b>isolated</b> (<b>boolean</b>, <i>optional</i>) -- Enable isolation for this interface. Interface isolation ensures that vmnet interface is not able to communicate with any other vmnet interfaces. Only communication with host is allowed. Requires at least macOS Big Sur 11.0.</li> <li><b>nat66-prefix</b> (<b>string</b>, <i>optional</i>) -- The IPv6 prefix to use into guest network. Must be a unique local address i.e. start with fd00::/8 and have length of 64.</li>
</ul>
<dl> 
<dt><b>Object NetdevVmnetBridgedOptions (Since: 7.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VMNET</b> <p>vmnet (bridged mode) network backend.</p> <p>Bridges the vmnet interface with a physical network interface.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>ifname</b> (<b>string</b>) -- The name of the physical interface to be bridged.</li> <li><b>isolated</b> (<b>boolean</b>, <i>optional</i>) -- Enable isolation for this interface. Interface isolation ensures that vmnet interface is not able to communicate with any other vmnet interfaces. Only communication with host is allowed. Requires at least macOS Big Sur 11.0.</li>
</ul>
<dl> 
<dt><b>Object NetdevStreamOptions (Since: 7.2)</b></dt> 
<dd>Configuration info for stream socket netdev</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>SocketAddress</b>) -- socket address to listen on (server=true) or connect to (server=false)</li> <li><b>server</b> (<b>boolean</b>, <i>optional</i>) -- create server socket (default: false)</li> <li><b>reconnect-ms</b> (<b>int</b>, <i>optional</i>) -- For a client socket, if a socket is disconnected, then attempt a reconnect after the given number of milliseconds. Setting this to zero disables this function. (default: 0) (Since: 9.2)</li>
</ul>
<p>Only <b>SocketAddress</b> types 'unix', 'inet' and 'fd' are supported.</p><dl> 
<dt><b>Object NetdevDgramOptions (Since: 7.2)</b></dt> 
<dd>Configuration info for datagram socket netdev.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>remote</b> (<b>SocketAddress</b>, <i>optional</i>) -- remote address</li> <li><b>local</b> (<b>SocketAddress</b>, <i>optional</i>) -- local address</li>
</ul>
<p>Only <b>SocketAddress</b> types 'unix', 'inet' and 'fd' are supported.</p>
<p>If remote address is present and it's a multicast address, local address is optional. Otherwise local address is required and remote address is optional.</p> <h2>Valid parameters combination table</h2>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">remote</td> <td style="border-right-style: solid;">local</td> <td>okay?</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">absent</td> <td style="border-right-style: solid;">absent</td> <td>no</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">absent</td> <td style="border-right-style: solid;">not fd</td> <td>no</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">absent</td> <td style="border-right-style: solid;">fd</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">multicast</td> <td style="border-right-style: solid;">absent</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">multicast</td> <td style="border-right-style: solid;">present</td> <td>yes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">not multicast</td> <td style="border-right-style: solid;">absent</td> <td>no</td> </tr> <tr> <td style="border-right-style: solid;">not multicast</td> <td style="border-right-style: solid;">present</td> <td>yes</td> </tr>
</table><dl> 
<dt><b>Enum NetClientDriver (Since: 2.7)</b></dt> 
<dd>Available netdev drivers.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>l2tpv3</b> -- since 2.1</li> <li><b>vhost-vdpa</b> -- since 5.1</li> <li><b>vmnet-host</b> -- since 7.1</li> <li><b>vmnet-shared</b> -- since 7.1</li> <li><b>vmnet-bridged</b> -- since 7.1</li> <li><b>stream</b> -- since 7.2</li> <li><b>dgram</b> -- since 7.2</li> <li><b>af-xdp</b> -- since 8.2</li> <li><b>passt</b> -- since 10.1</li> <li><b>none</b> -- Not documented</li> <li><b>nic</b> -- Not documented</li> <li><b>user</b> -- Not documented</li> <li><b>tap</b> -- Not documented</li> <li><b>socket</b> -- Not documented</li> <li><b>vde</b> -- Not documented</li> <li><b>bridge</b> -- Not documented</li> <li><b>hubport</b> -- Not documented</li> <li><b>netmap</b> -- Not documented</li> <li><b>vhost-user</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object Netdev (Since: 1.2)</b></dt> 
<dd>Captures the configuration of a network device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- identifier for monitor commands.</li> <li><b>type</b> (<b>NetClientDriver</b>) -- Specify the driver used for interpreting remaining arguments.</li> <li>When <b>type</b> is <b>nic</b>: The members of <b>NetLegacyNicOptions</b>.</li> <li>When <b>type</b> is <b>passt</b>: The members of <b>NetDevPasstOptions</b>.</li> <li>When <b>type</b> is <b>user</b>: The members of <b>NetdevUserOptions</b>.</li> <li>When <b>type</b> is <b>tap</b>: The members of <b>NetdevTapOptions</b>.</li> <li>When <b>type</b> is <b>l2tpv3</b>: The members of <b>NetdevL2TPv3Options</b>.</li> <li>When <b>type</b> is <b>socket</b>: The members of <b>NetdevSocketOptions</b>.</li> <li>When <b>type</b> is <b>stream</b>: The members of <b>NetdevStreamOptions</b>.</li> <li>When <b>type</b> is <b>dgram</b>: The members of <b>NetdevDgramOptions</b>.</li> <li>When <b>type</b> is <b>vde</b>: The members of <b>NetdevVdeOptions</b>.</li> <li>When <b>type</b> is <b>bridge</b>: The members of <b>NetdevBridgeOptions</b>.</li> <li>When <b>type</b> is <b>hubport</b>: The members of <b>NetdevHubPortOptions</b>.</li> <li>When <b>type</b> is <b>netmap</b>: The members of <b>NetdevNetmapOptions</b>.</li> <li>When <b>type</b> is <b>af-xdp</b>: The members of <b>NetdevAFXDPOptions</b>.</li> <li>When <b>type</b> is <b>vhost-user</b>: The members of <b>NetdevVhostUserOptions</b>.</li> <li>When <b>type</b> is <b>vhost-vdpa</b>: The members of <b>NetdevVhostVDPAOptions</b>.</li> <li>When <b>type</b> is <b>vmnet-host</b>: The members of <b>NetdevVmnetHostOptions</b>.</li> <li>When <b>type</b> is <b>vmnet-shared</b>: The members of <b>NetdevVmnetSharedOptions</b>.</li> <li>When <b>type</b> is <b>vmnet-bridged</b>: The members of <b>NetdevVmnetBridgedOptions</b>.</li>
</ul>
<dl> 
<dt><b>Enum RxState (Since: 1.6)</b></dt> 
<dd>Packets receiving state</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>normal</b> -- filter assigned packets according to the mac-table</li> <li><b>none</b> -- don't receive any assigned packet</li> <li><b>all</b> -- receive all assigned packets</li>
</ul>
<dl> 
<dt><b>Object RxFilterInfo (Since: 1.6)</b></dt> 
<dd>Rx-filter information for a NIC.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- net client name</li> <li><b>promiscuous</b> (<b>boolean</b>) -- whether promiscuous mode is enabled</li> <li><b>multicast</b> (<b>RxState</b>) -- multicast receive state</li> <li><b>unicast</b> (<b>RxState</b>) -- unicast receive state</li> <li><b>vlan</b> (<b>RxState</b>) -- vlan receive state (Since 2.0)</li> <li><b>broadcast-allowed</b> (<b>boolean</b>) -- whether to receive broadcast</li> <li><b>multicast-overflow</b> (<b>boolean</b>) -- multicast table is overflowed or not</li> <li><b>unicast-overflow</b> (<b>boolean</b>) -- unicast table is overflowed or not</li> <li><b>main-mac</b> (<b>string</b>) -- the main macaddr string</li> <li><b>vlan-table</b> (<b>[</b><b>int</b><b>]</b>) -- a list of active vlan id</li> <li><b>unicast-table</b> (<b>[</b><b>string</b><b>]</b>) -- a list of unicast macaddr string</li> <li><b>multicast-table</b> (<b>[</b><b>string</b><b>]</b>) -- a list of multicast macaddr string</li>
</ul>
<dl> 
<dt><b>Command query-rx-filter (Since: 1.6)</b></dt> 
<dd>Return rx-filter information for all NICs (or for the given NIC).</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>, <i>optional</i>) -- net client name</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>RxFilterInfo</b><b>]</b> -- list of info for all NICs (or for the given NIC).</dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if the given <b>name</b> doesn't exist</li> <li>if the given NIC doesn't support rx-filter querying</li> <li>if the given net client isn't a NIC</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-rx-filter&quot;, &quot;arguments&quot;: { &quot;name&quot;: &quot;vnet0&quot; } }
&lt;- { &quot;return&quot;: [
        {
            &quot;promiscuous&quot;: true,
            &quot;name&quot;: &quot;vnet0&quot;,
            &quot;main-mac&quot;: &quot;52:54:00:12:34:56&quot;,
            &quot;unicast&quot;: &quot;normal&quot;,
            &quot;vlan&quot;: &quot;normal&quot;,
            &quot;vlan-table&quot;: [
                4,
                0
            ],
            &quot;unicast-table&quot;: [
            ],
            &quot;multicast&quot;: &quot;normal&quot;,
            &quot;multicast-overflow&quot;: false,
            &quot;unicast-overflow&quot;: false,
            &quot;multicast-table&quot;: [
                &quot;01:00:5e:00:00:01&quot;,
                &quot;33:33:00:00:00:01&quot;,
                &quot;33:33:ff:12:34:56&quot;
            ],
            &quot;broadcast-allowed&quot;: false
        }
      ]
   }
</pre>
<dl> 
<dt><b>Event NIC_RX_FILTER_CHANGED (Since: 1.6)</b></dt> 
<dd>Emitted once until the <b>query-rx-filter</b> command is executed, the first event will always be emitted</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- net client name</li> <li><b>path</b> (<b>string</b>) -- device path</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;NIC_RX_FILTER_CHANGED&quot;,
     &quot;data&quot;: { &quot;name&quot;: &quot;vnet0&quot;,
               &quot;path&quot;: &quot;/machine/peripheral/vnet0/virtio-backend&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1368697518, &quot;microseconds&quot;: 326866 } }
</pre>
<dl> 
<dt><b>Object AnnounceParameters (Since: 4.0)</b></dt> 
<dd>Parameters for self-announce timers</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>initial</b> (<b>int</b>) -- Initial delay (in ms) before sending the first GARP/RARP announcement</li> <li><b>max</b> (<b>int</b>) -- Maximum delay (in ms) between GARP/RARP announcement packets</li> <li><b>rounds</b> (<b>int</b>) -- Number of self-announcement attempts</li> <li><b>step</b> (<b>int</b>) -- Delay increase (in ms) after each self-announcement attempt</li> <li><b>interfaces</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- An optional list of interface names, which restricts the announcement to the listed interfaces. (Since 4.1)</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- A name to be used to identify an instance of announce-timers and to allow it to modified later. Not for use as part of the migration parameters. (Since 4.1)</li>
</ul>
<dl> 
<dt><b>Command announce-self (Since: 4.0)</b></dt> 
<dd>Trigger generation of broadcast RARP frames to update network switches. This can be useful when network bonds fail-over the active slave.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>AnnounceParameters</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;announce-self&quot;,
     &quot;arguments&quot;: {
         &quot;initial&quot;: 50, &quot;max&quot;: 550, &quot;rounds&quot;: 10, &quot;step&quot;: 50,
         &quot;interfaces&quot;: [&quot;vn2&quot;, &quot;vn3&quot;], &quot;id&quot;: &quot;bob&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event FAILOVER_NEGOTIATED (Since: 4.2)</b></dt> 
<dd>Emitted when VIRTIO_NET_F_STANDBY was enabled during feature negotiation. Failover primary devices which were hidden (not hotplugged when requested) before will now be hotplugged by the virtio-net standby device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device-id</b> (<b>string</b>) -- QEMU device id of the unplugged device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;FAILOVER_NEGOTIATED&quot;,
     &quot;data&quot;: { &quot;device-id&quot;: &quot;net1&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1368697518, &quot;microseconds&quot;: 326866 } }
</pre>
<dl> 
<dt><b>Event NETDEV_STREAM_CONNECTED (Since: 7.2)</b></dt> 
<dd>Emitted when the netdev stream backend is connected</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>netdev-id</b> (<b>string</b>) -- QEMU netdev id that is connected</li> <li><b>addr</b> (<b>SocketAddress</b>) -- The destination address</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;NETDEV_STREAM_CONNECTED&quot;,
     &quot;data&quot;: { &quot;netdev-id&quot;: &quot;netdev0&quot;,
               &quot;addr&quot;: { &quot;port&quot;: &quot;47666&quot;, &quot;ipv6&quot;: true,
                         &quot;host&quot;: &quot;::1&quot;, &quot;type&quot;: &quot;inet&quot; } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1666269863, &quot;microseconds&quot;: 311222 } }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;NETDEV_STREAM_CONNECTED&quot;,
     &quot;data&quot;: { &quot;netdev-id&quot;: &quot;netdev0&quot;,
               &quot;addr&quot;: { &quot;path&quot;: &quot;/tmp/qemu0&quot;, &quot;type&quot;: &quot;unix&quot; } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1666269706, &quot;microseconds&quot;: 413651 } }
</pre>
<dl> 
<dt><b>Event NETDEV_STREAM_DISCONNECTED (Since: 7.2)</b></dt> 
<dd>Emitted when the netdev stream backend is disconnected</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>netdev-id</b> (<b>string</b>) -- QEMU netdev id that is disconnected</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;NETDEV_STREAM_DISCONNECTED&quot;,
     &quot;data&quot;: {&quot;netdev-id&quot;: &quot;netdev0&quot;},
     &quot;timestamp&quot;: {&quot;seconds&quot;: 1663330937, &quot;microseconds&quot;: 526695} }
</pre>
<dl> 
<dt><b>Event NETDEV_VHOST_USER_CONNECTED (Since: 10.0)</b></dt> 
<dd>Emitted when the vhost-user chardev is connected</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>netdev-id</b> (<b>string</b>) -- QEMU netdev id that is connected</li> <li><b>chardev-id</b> (<b>string</b>) -- The character device id used by the QEMU netdev</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 1739538638, &quot;microseconds&quot;: 354181 },
     &quot;event&quot;: &quot;NETDEV_VHOST_USER_CONNECTED&quot;,
     &quot;data&quot;: { &quot;netdev-id&quot;: &quot;netdev0&quot;, &quot;chardev-id&quot;: &quot;chr0&quot; } }
</pre>
<dl> 
<dt><b>Event NETDEV_VHOST_USER_DISCONNECTED (Since: 10.0)</b></dt> 
<dd>Emitted when the vhost-user chardev is disconnected</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>netdev-id</b> (<b>string</b>) -- QEMU netdev id that is disconnected</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: { &quot;seconds&quot;: 1739538634, &quot;microseconds&quot;: 920450 },
     &quot;event&quot;: &quot;NETDEV_VHOST_USER_DISCONNECTED&quot;,
     &quot;data&quot;: { &quot;netdev-id&quot;: &quot;netdev0&quot; } }
</pre>
<h2>EBPF OBJECTS</h2>
<p>eBPF object is an ELF binary that contains the eBPF program and eBPF map description(BTF). Overall, eBPF object should contain the program and enough metadata to create/load eBPF with libbpf. As the eBPF maps/program should correspond to QEMU, the eBPF can't be used from different QEMU build.</p>
<p>Currently, there is a possible eBPF for receive-side scaling (RSS).</p> <dl> 
<dt><b>Object EbpfObject (Since: 9.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_EBPF</b> <p>An eBPF ELF object.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>object</b> (<b>string</b>) -- the eBPF object encoded in base64</dd>
</dl>
<dl> 
<dt><b>Enum EbpfProgramID (Since: 9.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_EBPF</b> <p>The eBPF programs that can be gotten with <b>request-ebpf</b>.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>rss</b> -- Receive side scaling, technology that allows steering traffic between queues by calculation hash. Users may set up indirection table and hash/packet types configurations. Used with virtio-net.</dd>
</dl>
<dl> 
<dt><b>Command request-ebpf (Since: 9.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_EBPF</b> <p>Retrieve an eBPF object that can be loaded with libbpf. Management applications (e.g. libvirt) may load it and pass file descriptors to QEMU, so they can run running QEMU without BPF capabilities.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>EbpfProgramID</b>) -- The ID of the program to return.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>EbpfObject</b> -- eBPF object encoded in base64.</dd>
</dl>
<h2>ROCKER SWITCH DEVICE</h2> <dl> 
<dt><b>Object RockerSwitch (Since: 2.4)</b></dt> 
<dd>Rocker switch information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- switch name</li> <li><b>id</b> (<b>int</b>) -- switch ID</li> <li><b>ports</b> (<b>int</b>) -- number of front-panel ports</li>
</ul>
<dl> 
<dt><b>Command query-rocker (Since: 2.4)</b></dt> 
<dd>Return rocker switch information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- switch name</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>RockerSwitch</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-rocker&quot;, &quot;arguments&quot;: { &quot;name&quot;: &quot;sw1&quot; } }
&lt;- { &quot;return&quot;: {&quot;name&quot;: &quot;sw1&quot;, &quot;ports&quot;: 2, &quot;id&quot;: 1327446905938}}
</pre>
<dl> 
<dt><b>Enum RockerPortDuplex (Since: 2.4)</b></dt> 
<dd>An enumeration of port duplex states.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>half</b> -- half duplex</li> <li><b>full</b> -- full duplex</li>
</ul>
<dl> 
<dt><b>Enum RockerPortAutoneg (Since: 2.4)</b></dt> 
<dd>An enumeration of port autoneg states.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- autoneg is off</li> <li><b>on</b> -- autoneg is on</li>
</ul>
<dl> 
<dt><b>Object RockerPort (Since: 2.4)</b></dt> 
<dd>Rocker switch port information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- port name</li> <li><b>enabled</b> (<b>boolean</b>) -- port is enabled for I/O</li> <li><b>link-up</b> (<b>boolean</b>) -- physical link is UP on port</li> <li><b>speed</b> (<b>int</b>) -- port link speed in Mbps</li> <li><b>duplex</b> (<b>RockerPortDuplex</b>) -- port link duplex</li> <li><b>autoneg</b> (<b>RockerPortAutoneg</b>) -- port link autoneg</li>
</ul>
<dl> 
<dt><b>Command query-rocker-ports (Since: 2.4)</b></dt> 
<dd>Return rocker switch port information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- port name</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>RockerPort</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-rocker-ports&quot;, &quot;arguments&quot;: { &quot;name&quot;: &quot;sw1&quot; } }
&lt;- { &quot;return&quot;: [ {&quot;duplex&quot;: &quot;full&quot;, &quot;enabled&quot;: true, &quot;name&quot;: &quot;sw1.1&quot;,
                  &quot;autoneg&quot;: &quot;off&quot;, &quot;link-up&quot;: true, &quot;speed&quot;: 10000},
                 {&quot;duplex&quot;: &quot;full&quot;, &quot;enabled&quot;: true, &quot;name&quot;: &quot;sw1.2&quot;,
                  &quot;autoneg&quot;: &quot;off&quot;, &quot;link-up&quot;: true, &quot;speed&quot;: 10000}
   ]}
</pre>
<dl> 
<dt><b>Object RockerOfDpaFlowKey (Since: 2.4)</b></dt> 
<dd>Rocker switch OF-DPA flow key</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>priority</b> (<b>int</b>) -- key priority, 0 being lowest priority</li> <li><b>tbl-id</b> (<b>int</b>) -- flow table ID</li> <li><b>in-pport</b> (<b>int</b>, <i>optional</i>) -- physical input port</li> <li><b>tunnel-id</b> (<b>int</b>, <i>optional</i>) -- tunnel ID</li> <li><b>vlan-id</b> (<b>int</b>, <i>optional</i>) -- VLAN ID</li> <li><b>eth-type</b> (<b>int</b>, <i>optional</i>) -- Ethernet header type</li> <li><b>eth-src</b> (<b>string</b>, <i>optional</i>) -- Ethernet header source MAC address</li> <li><b>eth-dst</b> (<b>string</b>, <i>optional</i>) -- Ethernet header destination MAC address</li> <li><b>ip-proto</b> (<b>int</b>, <i>optional</i>) -- IP Header protocol field</li> <li><b>ip-tos</b> (<b>int</b>, <i>optional</i>) -- IP header TOS field</li> <li><b>ip-dst</b> (<b>string</b>, <i>optional</i>) -- IP header destination address</li>
</ul>
<p><b>Note:</b></p> <p>Optional members may or may not appear in the flow key depending if they're relevant to the flow key.</p><dl> 
<dt><b>Object RockerOfDpaFlowMask (Since: 2.4)</b></dt> 
<dd>Rocker switch OF-DPA flow mask</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in-pport</b> (<b>int</b>, <i>optional</i>) -- physical input port</li> <li><b>tunnel-id</b> (<b>int</b>, <i>optional</i>) -- tunnel ID</li> <li><b>vlan-id</b> (<b>int</b>, <i>optional</i>) -- VLAN ID</li> <li><b>eth-src</b> (<b>string</b>, <i>optional</i>) -- Ethernet header source MAC address</li> <li><b>eth-dst</b> (<b>string</b>, <i>optional</i>) -- Ethernet header destination MAC address</li> <li><b>ip-proto</b> (<b>int</b>, <i>optional</i>) -- IP Header protocol field</li> <li><b>ip-tos</b> (<b>int</b>, <i>optional</i>) -- IP header TOS field</li>
</ul>
<p><b>Note:</b></p> <p>Optional members may or may not appear in the flow mask depending if they're relevant to the flow mask.</p><dl> 
<dt><b>Object RockerOfDpaFlowAction (Since: 2.4)</b></dt> 
<dd>Rocker switch OF-DPA flow action</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>goto-tbl</b> (<b>int</b>, <i>optional</i>) -- next table ID</li> <li><b>group-id</b> (<b>int</b>, <i>optional</i>) -- group ID</li> <li><b>tunnel-lport</b> (<b>int</b>, <i>optional</i>) -- tunnel logical port ID</li> <li><b>vlan-id</b> (<b>int</b>, <i>optional</i>) -- VLAN ID</li> <li><b>new-vlan-id</b> (<b>int</b>, <i>optional</i>) -- new VLAN ID</li> <li><b>out-pport</b> (<b>int</b>, <i>optional</i>) -- physical output port</li>
</ul>
<p><b>Note:</b></p> <p>Optional members may or may not appear in the flow action depending if they're relevant to the flow action.</p><dl> 
<dt><b>Object RockerOfDpaFlow (Since: 2.4)</b></dt> 
<dd>Rocker switch OF-DPA flow</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cookie</b> (<b>int</b>) -- flow unique cookie ID</li> <li><b>hits</b> (<b>int</b>) -- count of matches (hits) on flow</li> <li><b>key</b> (<b>RockerOfDpaFlowKey</b>) -- flow key</li> <li><b>mask</b> (<b>RockerOfDpaFlowMask</b>) -- flow mask</li> <li><b>action</b> (<b>RockerOfDpaFlowAction</b>) -- flow action</li>
</ul>
<dl> 
<dt><b>Command query-rocker-of-dpa-flows (Since: 2.4)</b></dt> 
<dd>Return rocker OF-DPA flow information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- switch name</li> <li><b>tbl-id</b> (<b>int</b>, <i>optional</i>) -- flow table ID. If tbl-id is not specified, returns flow information for all tables.</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>RockerOfDpaFlow</b><b>]</b> -- rocker OF-DPA flow information</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-rocker-of-dpa-flows&quot;,
     &quot;arguments&quot;: { &quot;name&quot;: &quot;sw1&quot; } }
&lt;- { &quot;return&quot;: [ {&quot;key&quot;: {&quot;in-pport&quot;: 0, &quot;priority&quot;: 1, &quot;tbl-id&quot;: 0},
                  &quot;hits&quot;: 138,
                  &quot;cookie&quot;: 0,
                  &quot;action&quot;: {&quot;goto-tbl&quot;: 10},
                  &quot;mask&quot;: {&quot;in-pport&quot;: 4294901760}
                 },
                 ...
   ]}
</pre>
<dl> 
<dt><b>Object RockerOfDpaGroup (Since: 2.4)</b></dt> 
<dd>Rocker switch OF-DPA group</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>int</b>) -- group unique ID</li> <li><b>type</b> (<b>int</b>) -- group type</li> <li><b>vlan-id</b> (<b>int</b>, <i>optional</i>) -- VLAN ID</li> <li><b>pport</b> (<b>int</b>, <i>optional</i>) -- physical port number</li> <li><b>index</b> (<b>int</b>, <i>optional</i>) -- group index, unique with group type</li> <li><b>out-pport</b> (<b>int</b>, <i>optional</i>) -- output physical port number</li> <li><b>group-id</b> (<b>int</b>, <i>optional</i>) -- next group ID</li> <li><b>set-vlan-id</b> (<b>int</b>, <i>optional</i>) -- VLAN ID to set</li> <li><b>pop-vlan</b> (<b>int</b>, <i>optional</i>) -- pop VLAN headr from packet</li> <li><b>group-ids</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of next group IDs</li> <li><b>set-eth-src</b> (<b>string</b>, <i>optional</i>) -- set source MAC address in Ethernet header</li> <li><b>set-eth-dst</b> (<b>string</b>, <i>optional</i>) -- set destination MAC address in Ethernet header</li> <li><b>ttl-check</b> (<b>int</b>, <i>optional</i>) -- perform TTL check</li>
</ul>
<p><b>Note:</b></p> <p>Optional members may or may not appear in the group depending if they're relevant to the group type.</p><dl> 
<dt><b>Command query-rocker-of-dpa-groups (Since: 2.4)</b></dt> 
<dd>Return rocker OF-DPA group information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- switch name</li> <li><b>type</b> (<b>int</b>, <i>optional</i>) -- group type. If type is not specified, returns group information for all group types.</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>RockerOfDpaGroup</b><b>]</b> -- rocker OF-DPA group information</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-rocker-of-dpa-groups&quot;,
     &quot;arguments&quot;: { &quot;name&quot;: &quot;sw1&quot; } }
&lt;- { &quot;return&quot;: [ {&quot;type&quot;: 0, &quot;out-pport&quot;: 2,
                  &quot;pport&quot;: 2, &quot;vlan-id&quot;: 3841,
                  &quot;pop-vlan&quot;: 1, &quot;id&quot;: 251723778},
                 {&quot;type&quot;: 0, &quot;out-pport&quot;: 0,
                  &quot;pport&quot;: 0, &quot;vlan-id&quot;: 3841,
                  &quot;pop-vlan&quot;: 1, &quot;id&quot;: 251723776},
                 {&quot;type&quot;: 0, &quot;out-pport&quot;: 1,
                  &quot;pport&quot;: 1, &quot;vlan-id&quot;: 3840,
                  &quot;pop-vlan&quot;: 1, &quot;id&quot;: 251658241},
                 {&quot;type&quot;: 0, &quot;out-pport&quot;: 0,
                  &quot;pport&quot;: 0, &quot;vlan-id&quot;: 3840,
                  &quot;pop-vlan&quot;: 1, &quot;id&quot;: 251658240}
   ]}
</pre>
<h2>TPM (TRUSTED PLATFORM MODULE) DEVICES</h2> <dl> 
<dt><b>Enum TpmModel (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>An enumeration of TPM models</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>tpm-tis</b> -- TPM TIS model</li> <li><b>tpm-crb</b> -- TPM CRB model (since 2.12)</li> <li><b>tpm-spapr</b> -- TPM SPAPR model (since 5.0)</li>
</ul>
<dl> 
<dt><b>Command query-tpm-models (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>Return a list of supported TPM models</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>TpmModel</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-tpm-models&quot; }
&lt;- { &quot;return&quot;: [ &quot;tpm-tis&quot;, &quot;tpm-crb&quot;, &quot;tpm-spapr&quot; ] }
</pre>
<dl> 
<dt><b>Enum TpmType (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>An enumeration of TPM types</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>passthrough</b> -- TPM passthrough type</li> <li><b>emulator</b> -- Software Emulator TPM type (since 2.11)</li>
</ul>
<dl> 
<dt><b>Command query-tpm-types (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>Return a list of supported TPM types</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>TpmType</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-tpm-types&quot; }
&lt;- { &quot;return&quot;: [ &quot;passthrough&quot;, &quot;emulator&quot; ] }
</pre>
<dl> 
<dt><b>Object TPMPassthroughOptions (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>Information about the TPM passthrough type</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>, <i>optional</i>) -- string describing the path used for accessing the TPM device</li> <li><b>cancel-path</b> (<b>string</b>, <i>optional</i>) -- string showing the TPM's sysfs cancel file for cancellation of TPM commands while they are executing</li>
</ul>
<dl> 
<dt><b>Object TPMEmulatorOptions (Since: 2.11)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>Information about the TPM emulator type</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>chardev</b> (<b>string</b>) -- Name of a unix socket chardev</dd>
</dl>
<dl> 
<dt><b>Object TPMPassthroughOptionsWrapper (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>TPMPassthroughOptions</b>) -- Information about the TPM passthrough type</dd>
</dl>
<dl> 
<dt><b>Object TPMEmulatorOptionsWrapper (Since: 2.11)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b>.INDENT 7.0</dd> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>TPMEmulatorOptions</b>) -- Information about the TPM emulator type</dd>
</dl>
<dl> 
<dt><b>Object TpmTypeOptions (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>A union referencing different TPM backend types' configuration options</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>TpmType</b>) -- .INDENT 2.0</li> <li>'passthrough' The configuration options for the TPM passthrough type</li> <li>'emulator' The configuration options for TPM emulator backend type</li>
</ul>

<ul> <li>When <b>type</b> is <b>passthrough</b>: The members of <b>TPMPassthroughOptionsWrapper</b>.</li> <li>When <b>type</b> is <b>emulator</b>: The members of <b>TPMEmulatorOptionsWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object TPMInfo (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>Information about the TPM</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- The Id of the TPM</li> <li><b>model</b> (<b>TpmModel</b>) -- The TPM frontend model</li> <li><b>options</b> (<b>TpmTypeOptions</b>) -- The TPM (backend) type configuration options</li>
</ul>
<dl> 
<dt><b>Command query-tpm (Since: 1.5)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_TPM</b> <p>Return information about the TPM device</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>TPMInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-tpm&quot; }
&lt;- { &quot;return&quot;:
     [
       { &quot;model&quot;: &quot;tpm-tis&quot;,
         &quot;options&quot;:
           { &quot;type&quot;: &quot;passthrough&quot;,
             &quot;data&quot;:
               { &quot;cancel-path&quot;: &quot;/sys/class/misc/tpm0/device/cancel&quot;,
                 &quot;path&quot;: &quot;/dev/tpm0&quot;
               }
           },
         &quot;id&quot;: &quot;tpm0&quot;
       }
     ]
   }
</pre>
<h2>REMOTE DESKTOP</h2> <dl> 
<dt><b>Enum DisplayProtocol (Since: 7.0)</b></dt> 
<dd>Display protocols which support changing password options.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>vnc</b> -- Not documented</li> <li><b>spice</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum SetPasswordAction (Since: 7.0)</b></dt> 
<dd>An action to take on changing a password on a connection with active clients.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>keep</b> -- maintain existing clients</li> <li><b>fail</b> -- fail the command if clients are connected</li> <li><b>disconnect</b> -- disconnect existing clients</li>
</ul>
<dl> 
<dt><b>Object SetPasswordOptions (Since: 7.0)</b></dt> 
<dd>Options for <b>set_password</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>protocol</b> (<b>DisplayProtocol</b>) -- .INDENT 2.0</li> <li>'vnc' to modify the VNC server password</li> <li>'spice' to modify the Spice server password</li>
</ul>

<ul> <li><b>password</b> (<b>string</b>) -- the new password</li> <li><b>connected</b> (<b>SetPasswordAction</b>, <i>optional</i>) -- How to handle existing clients when changing the password. If nothing is specified, defaults to 'keep'. For VNC, only 'keep' is currently implemented.</li> <li>When <b>protocol</b> is <b>vnc</b>: The members of <b>SetPasswordOptionsVnc</b>.</li>
</ul>
<dl> 
<dt><b>Object SetPasswordOptionsVnc (Since: 7.0)</b></dt> 
<dd>Options for <b>set_password</b> specific to the VNC protocol.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>display</b> (<b>string</b>, <i>optional</i>) -- The id of the display where the password should be changed. Defaults to the first.</dd>
</dl>
<dl> 
<dt><b>Command set_password (Since: 0.14)</b></dt> 
<dd>Set the password of a remote display server.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>SetPasswordOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If Spice is not enabled, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;set_password&quot;, &quot;arguments&quot;: { &quot;protocol&quot;: &quot;vnc&quot;,
                                               &quot;password&quot;: &quot;secret&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object ExpirePasswordOptions (Since: 7.0)</b></dt> 
<dd>General options for <b>expire_password</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>protocol</b> (<b>DisplayProtocol</b>) -- .INDENT 2.0</li> <li>'vnc' to modify the VNC server expiration</li> <li>'spice' to modify the Spice server expiration</li>
</ul>

<dl> 
<dt>•</dt> 
<dd><b>time</b> (<b>string</b>) -- <p>when to expire the password.</p> </dd>
</dl> <ul> <li>'now' to expire the password immediately</li> <li>'never' to cancel password expiration</li> <li>'+INT' where INT is the number of seconds from now (integer)</li> <li>'INT' where INT is the absolute time in seconds</li>
</ul>

<dl> 
<dt>•</dt> 
<dd>When <b>protocol</b> is <b>vnc</b>: The members of <b>ExpirePasswordOptionsVnc</b>.</dd>
</dl>
<p><b>Note:</b></p> <p>Time is relative to the server and currently there is no way to coordinate server time with client time. It is not recommended to use the absolute time version of the <b>time</b> parameter unless you're sure you are on the same machine as the QEMU instance.</p><dl> 
<dt><b>Object ExpirePasswordOptionsVnc (Since: 7.0)</b></dt> 
<dd>Options for <b>expire_password</b> specific to the VNC protocol.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>display</b> (<b>string</b>, <i>optional</i>) -- The id of the display where the expiration should be changed. Defaults to the first.</dd>
</dl>
<dl> 
<dt><b>Command expire_password (Since: 0.14)</b></dt> 
<dd>Expire the password of a remote display server.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>ExpirePasswordOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>protocol</b> is 'spice' and Spice is not active, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;expire_password&quot;, &quot;arguments&quot;: { &quot;protocol&quot;: &quot;vnc&quot;,
                                                  &quot;time&quot;: &quot;+60&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum ImageFormat (Since: 7.1)</b></dt> 
<dd>Supported image format types.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>png</b> -- PNG format</li> <li><b>ppm</b> -- PPM format</li>
</ul>
<dl> 
<dt><b>Command screendump (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_PIXMAN</b> <p>Capture the contents of a screen and write it to a file.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- the path of a new file to store the image</li> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- ID of the display device that should be dumped. If this parameter is missing, the primary display will be used. (Since 2.12)</li> <li><b>head</b> (<b>int</b>, <i>optional</i>) -- head to use in case the device supports multiple heads. If this parameter is missing, head #0 will be used. Also note that the head can only be specified in conjunction with the device ID. (Since 2.12)</li> <li><b>format</b> (<b>ImageFormat</b>, <i>optional</i>) -- image format for <b>screendump</b>. (default: ppm) (Since 7.1)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;screendump&quot;,
     &quot;arguments&quot;: { &quot;filename&quot;: &quot;/tmp/image&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h3>Spice</h3> <dl> 
<dt><b>Object SpiceBasicInfo (Since: 2.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>The basic information for SPICE network connection</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>host</b> (<b>string</b>) -- IP address</li> <li><b>port</b> (<b>string</b>) -- port number</li> <li><b>family</b> (<b>NetworkAddressFamily</b>) -- address family</li>
</ul>
<dl> 
<dt><b>Object SpiceServerInfo (Since: 2.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Information about a SPICE server</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>auth</b> (<b>string</b>, <i>optional</i>) -- authentication method</li> <li>The members of <b>SpiceBasicInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object SpiceChannel (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Information about a SPICE client channel.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>connection-id</b> (<b>int</b>) -- SPICE connection id number. All channels with the same id belong to the same SPICE session.</li> <li><b>channel-type</b> (<b>int</b>) -- SPICE channel type number. &quot;1&quot; is the main control channel, filter for this one if you want to track spice sessions only</li> <li><b>channel-id</b> (<b>int</b>) -- SPICE channel ID number. Usually &quot;0&quot;, might be different when multiple channels of the same type exist, such as multiple display channels in a multihead setup</li> <li><b>tls</b> (<b>boolean</b>) -- true if the channel is encrypted, false otherwise.</li> <li>The members of <b>SpiceBasicInfo</b>.</li>
</ul>
<dl> 
<dt><b>Enum SpiceQueryMouseMode (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>An enumeration of Spice mouse states.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>client</b> -- Mouse cursor position is determined by the client.</li> <li><b>server</b> -- Mouse cursor position is determined by the server.</li> <li><b>unknown</b> -- No information is available about mouse mode used by the spice server.</li>
</ul>
<dl> 
<dt><b>Object SpiceInfo (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Information about the SPICE session.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>enabled</b> (<b>boolean</b>) -- true if the SPICE server is enabled, false otherwise</li> <li><b>migrated</b> (<b>boolean</b>) -- true if the last guest migration completed and spice migration had completed as well, false otherwise (since 1.4)</li> <li><b>host</b> (<b>string</b>, <i>optional</i>) -- The hostname the SPICE server is bound to. This depends on the name resolution on the host and may be an IP address.</li> <li><b>port</b> (<b>int</b>, <i>optional</i>) -- The SPICE server's port number.</li> <li><b>compiled-version</b> (<b>string</b>, <i>optional</i>) -- SPICE server version.</li> <li><b>tls-port</b> (<b>int</b>, <i>optional</i>) -- The SPICE server's TLS port number.</li> <li><b>auth</b> (<b>string</b>, <i>optional</i>) -- <p>the current authentication type used by the server</p> </li>
</ul> <ul> <li>'none' if no authentication is being used</li> <li>'spice' uses SASL or direct TLS authentication, depending on command line options</li>
</ul>

<ul> <li><b>mouse-mode</b> (<b>SpiceQueryMouseMode</b>) -- The mode in which the mouse cursor is displayed currently. Can be determined by the client or the server, or unknown if spice server doesn't provide this information. (since: 1.1)</li> <li><b>channels</b> (<b>[</b><b>SpiceChannel</b><b>]</b>, <i>optional</i>) -- a list of <b>SpiceChannel</b> for each active spice channel</li>
</ul>
<dl> 
<dt><b>Command query-spice (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Return information about the current SPICE server</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>SpiceInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-spice&quot; }
&lt;- { &quot;return&quot;: {
         &quot;enabled&quot;: true,
         &quot;auth&quot;: &quot;spice&quot;,
         &quot;port&quot;: 5920,
         &quot;migrated&quot;:false,
         &quot;tls-port&quot;: 5921,
         &quot;host&quot;: &quot;0.0.0.0&quot;,
         &quot;mouse-mode&quot;:&quot;client&quot;,
         &quot;channels&quot;: [
            {
               &quot;port&quot;: &quot;54924&quot;,
               &quot;family&quot;: &quot;ipv4&quot;,
               &quot;channel-type&quot;: 1,
               &quot;connection-id&quot;: 1804289383,
               &quot;host&quot;: &quot;127.0.0.1&quot;,
               &quot;channel-id&quot;: 0,
               &quot;tls&quot;: true
            },
            {
               &quot;port&quot;: &quot;36710&quot;,
               &quot;family&quot;: &quot;ipv4&quot;,
               &quot;channel-type&quot;: 4,
               &quot;connection-id&quot;: 1804289383,
               &quot;host&quot;: &quot;127.0.0.1&quot;,
               &quot;channel-id&quot;: 0,
               &quot;tls&quot;: false
            },
            ...
         ]
      }
   }
</pre>
<dl> 
<dt><b>Event SPICE_CONNECTED (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Emitted when a SPICE client establishes a connection</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>SpiceBasicInfo</b>) -- server information</li> <li><b>client</b> (<b>SpiceBasicInfo</b>) -- client information</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 1290688046, &quot;microseconds&quot;: 388707},
     &quot;event&quot;: &quot;SPICE_CONNECTED&quot;,
     &quot;data&quot;: {
       &quot;server&quot;: { &quot;port&quot;: &quot;5920&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;host&quot;: &quot;127.0.0.1&quot;},
       &quot;client&quot;: {&quot;port&quot;: &quot;52873&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;host&quot;: &quot;127.0.0.1&quot;}
   }}
</pre>
<dl> 
<dt><b>Event SPICE_INITIALIZED (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Emitted after initial handshake and authentication takes place (if any) and the SPICE channel is up and running</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>SpiceServerInfo</b>) -- server information</li> <li><b>client</b> (<b>SpiceChannel</b>) -- client information</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 1290688046, &quot;microseconds&quot;: 417172},
     &quot;event&quot;: &quot;SPICE_INITIALIZED&quot;,
     &quot;data&quot;: {&quot;server&quot;: {&quot;auth&quot;: &quot;spice&quot;, &quot;port&quot;: &quot;5921&quot;,
                         &quot;family&quot;: &quot;ipv4&quot;, &quot;host&quot;: &quot;127.0.0.1&quot;},
              &quot;client&quot;: {&quot;port&quot;: &quot;49004&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;channel-type&quot;: 3,
                         &quot;connection-id&quot;: 1804289383, &quot;host&quot;: &quot;127.0.0.1&quot;,
                         &quot;channel-id&quot;: 0, &quot;tls&quot;: true}
   }}
</pre>
<dl> 
<dt><b>Event SPICE_DISCONNECTED (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Emitted when the SPICE connection is closed</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>SpiceBasicInfo</b>) -- server information</li> <li><b>client</b> (<b>SpiceBasicInfo</b>) -- client information</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 1290688046, &quot;microseconds&quot;: 388707},
     &quot;event&quot;: &quot;SPICE_DISCONNECTED&quot;,
     &quot;data&quot;: {
       &quot;server&quot;: { &quot;port&quot;: &quot;5920&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;host&quot;: &quot;127.0.0.1&quot;},
       &quot;client&quot;: {&quot;port&quot;: &quot;52873&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;host&quot;: &quot;127.0.0.1&quot;}
   }}
</pre>
<dl> 
<dt><b>Event SPICE_MIGRATE_COMPLETED (Since: 1.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_SPICE</b> <p>Emitted when SPICE migration has completed</p> </dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 1290688046, &quot;microseconds&quot;: 417172},
     &quot;event&quot;: &quot;SPICE_MIGRATE_COMPLETED&quot; }
</pre>
<h3>VNC</h3> <dl> 
<dt><b>Object VncBasicInfo (Since: 2.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>The basic information for vnc network connection</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>host</b> (<b>string</b>) -- IP address</li> <li><b>service</b> (<b>string</b>) -- The service name of the vnc port. This may depend on the host system's service database so symbolic names should not be relied on.</li> <li><b>family</b> (<b>NetworkAddressFamily</b>) -- address family</li> <li><b>websocket</b> (<b>boolean</b>) -- true in case the socket is a websocket (since 2.3).</li>
</ul>
<dl> 
<dt><b>Object VncServerInfo (Since: 2.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>The network connection information for server</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>auth</b> (<b>string</b>, <i>optional</i>) -- authentication method used for the plain (non-websocket) VNC server</li> <li>The members of <b>VncBasicInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object VncClientInfo (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Information about a connected VNC client.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>x509_dname</b> (<b>string</b>, <i>optional</i>) -- If x509 authentication is in use, the Distinguished Name of the client.</li> <li><b>sasl_username</b> (<b>string</b>, <i>optional</i>) -- If SASL authentication is in use, the SASL username used for authentication.</li> <li>The members of <b>VncBasicInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object VncInfo (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Information about the VNC session.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>enabled</b> (<b>boolean</b>) -- true if the VNC server is enabled, false otherwise</li> <li><b>host</b> (<b>string</b>, <i>optional</i>) -- The hostname the VNC server is bound to. This depends on the name resolution on the host and may be an IP address.</li> <li><b>family</b> (<b>NetworkAddressFamily</b>, <i>optional</i>) -- .INDENT 2.0</li> <li>'ipv6' if the host is listening for IPv6 connections</li> <li>'ipv4' if the host is listening for IPv4 connections</li> <li>'unix' if the host is listening on a unix domain socket</li> <li>'unknown' otherwise</li>
</ul>

<ul> <li><b>service</b> (<b>string</b>, <i>optional</i>) -- The service name of the server's port. This may depends on the host system's service database so symbolic names should not be relied on.</li> <li><b>auth</b> (<b>string</b>, <i>optional</i>) -- <p>the current authentication type used by the server</p> </li>
</ul> <ul> <li>'none' if no authentication is being used</li> <li>'vnc' if VNC authentication is being used</li> <li>'vencrypt+plain' if VEncrypt is used with plain text authentication</li> <li>'vencrypt+tls+none' if VEncrypt is used with TLS and no authentication</li> <li>'vencrypt+tls+vnc' if VEncrypt is used with TLS and VNC authentication</li> <li>'vencrypt+tls+plain' if VEncrypt is used with TLS and plain text auth</li> <li>'vencrypt+x509+none' if VEncrypt is used with x509 and no auth</li> <li>'vencrypt+x509+vnc' if VEncrypt is used with x509 and VNC auth</li> <li>'vencrypt+x509+plain' if VEncrypt is used with x509 and plain text auth</li> <li>'vencrypt+tls+sasl' if VEncrypt is used with TLS and SASL auth</li> <li>'vencrypt+x509+sasl' if VEncrypt is used with x509 and SASL auth</li>
</ul>

<dl> 
<dt>•</dt> 
<dd><b>clients</b> (<b>[</b><b>VncClientInfo</b><b>]</b>, <i>optional</i>) -- a list of <b>VncClientInfo</b> of all currently connected clients</dd>
</dl>
<dl> 
<dt><b>Enum VncPrimaryAuth (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>vnc primary authentication method.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Not documented</li> <li><b>vnc</b> -- Not documented</li> <li><b>ra2</b> -- Not documented</li> <li><b>ra2ne</b> -- Not documented</li> <li><b>tight</b> -- Not documented</li> <li><b>ultra</b> -- Not documented</li> <li><b>tls</b> -- Not documented</li> <li><b>vencrypt</b> -- Not documented</li> <li><b>sasl</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum VncVencryptSubAuth (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>vnc sub authentication method with vencrypt.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>plain</b> -- Not documented</li> <li><b>tls-none</b> -- Not documented</li> <li><b>x509-none</b> -- Not documented</li> <li><b>tls-vnc</b> -- Not documented</li> <li><b>x509-vnc</b> -- Not documented</li> <li><b>tls-plain</b> -- Not documented</li> <li><b>x509-plain</b> -- Not documented</li> <li><b>tls-sasl</b> -- Not documented</li> <li><b>x509-sasl</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object VncServerInfo2 (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>The network connection information for server</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>auth</b> (<b>VncPrimaryAuth</b>) -- The current authentication type used by the servers</li> <li><b>vencrypt</b> (<b>VncVencryptSubAuth</b>, <i>optional</i>) -- The vencrypt sub authentication type used by the servers, only specified in case auth == vencrypt.</li> <li>The members of <b>VncBasicInfo</b>.</li>
</ul>
<dl> 
<dt><b>Object VncInfo2 (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Information about a vnc server</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- vnc server name.</li> <li><b>server</b> (<b>[</b><b>VncServerInfo2</b><b>]</b>) -- A list of <b>VncBasicInfo</b> describing all listening sockets. The list can be empty (in case the vnc server is disabled). It also may have multiple entries: normal + websocket, possibly also ipv4 + ipv6 in the future.</li> <li><b>clients</b> (<b>[</b><b>VncClientInfo</b><b>]</b>) -- A list of <b>VncClientInfo</b> of all currently connected clients. The list can be empty, for obvious reasons.</li> <li><b>auth</b> (<b>VncPrimaryAuth</b>) -- The current authentication type used by the non-websockets servers</li> <li><b>vencrypt</b> (<b>VncVencryptSubAuth</b>, <i>optional</i>) -- The vencrypt authentication type used by the servers, only specified in case auth == vencrypt.</li> <li><b>display</b> (<b>string</b>, <i>optional</i>) -- The display device the vnc server is linked to.</li>
</ul>
<dl> 
<dt><b>Command query-vnc (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Return information about the current VNC server</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>VncInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-vnc&quot; }
&lt;- { &quot;return&quot;: {
         &quot;enabled&quot;:true,
         &quot;host&quot;:&quot;0.0.0.0&quot;,
         &quot;service&quot;:&quot;50402&quot;,
         &quot;auth&quot;:&quot;vnc&quot;,
         &quot;family&quot;:&quot;ipv4&quot;,
         &quot;clients&quot;:[
            {
               &quot;host&quot;:&quot;127.0.0.1&quot;,
               &quot;service&quot;:&quot;50401&quot;,
               &quot;family&quot;:&quot;ipv4&quot;,
               &quot;websocket&quot;:false
            }
         ]
      }
   }
</pre>
<dl> 
<dt><b>Command query-vnc-servers (Since: 2.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Return a list of vnc servers. The list can be empty.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>VncInfo2</b><b>]</b></dd>
</dl>
<dl> 
<dt><b>Command change-vnc-password (Since: 1.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Change the VNC server password.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>password</b> (<b>string</b>) -- the new password to use with VNC authentication</dd>
</dl>
<p><b>Note:</b></p> <p>An empty password in this command will set the password to the empty string. Existing clients are unaffected by executing this command.</p><dl> 
<dt><b>Event VNC_CONNECTED (Since: 0.13)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Emitted when a VNC client establishes a connection</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>VncServerInfo</b>) -- server information</li> <li><b>client</b> (<b>VncBasicInfo</b>) -- client information</li>
</ul>
<p><b>Note:</b></p> <p>This event is emitted before any authentication takes place, thus the authentication ID is not provided.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;VNC_CONNECTED&quot;,
     &quot;data&quot;: {
           &quot;server&quot;: { &quot;auth&quot;: &quot;sasl&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;websocket&quot;: false,
                       &quot;service&quot;: &quot;5901&quot;, &quot;host&quot;: &quot;0.0.0.0&quot; },
           &quot;client&quot;: { &quot;family&quot;: &quot;ipv4&quot;, &quot;service&quot;: &quot;58425&quot;,
                       &quot;host&quot;: &quot;127.0.0.1&quot;, &quot;websocket&quot;: false } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1262976601, &quot;microseconds&quot;: 975795 } }
</pre>
<dl> 
<dt><b>Event VNC_INITIALIZED (Since: 0.13)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Emitted after authentication takes place (if any) and the VNC session is made active</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>VncServerInfo</b>) -- server information</li> <li><b>client</b> (<b>VncClientInfo</b>) -- client information</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;-  { &quot;event&quot;: &quot;VNC_INITIALIZED&quot;,
      &quot;data&quot;: {
           &quot;server&quot;: { &quot;auth&quot;: &quot;sasl&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;websocket&quot;: false,
                       &quot;service&quot;: &quot;5901&quot;, &quot;host&quot;: &quot;0.0.0.0&quot;},
           &quot;client&quot;: { &quot;family&quot;: &quot;ipv4&quot;, &quot;service&quot;: &quot;46089&quot;, &quot;websocket&quot;: false,
                       &quot;host&quot;: &quot;127.0.0.1&quot;, &quot;sasl_username&quot;: &quot;luiz&quot; } },
      &quot;timestamp&quot;: { &quot;seconds&quot;: 1263475302, &quot;microseconds&quot;: 150772 } }
</pre>
<dl> 
<dt><b>Event VNC_DISCONNECTED (Since: 0.13)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VNC</b> <p>Emitted when the connection is closed</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server</b> (<b>VncServerInfo</b>) -- server information</li> <li><b>client</b> (<b>VncClientInfo</b>) -- client information</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;VNC_DISCONNECTED&quot;,
     &quot;data&quot;: {
           &quot;server&quot;: { &quot;auth&quot;: &quot;sasl&quot;, &quot;family&quot;: &quot;ipv4&quot;, &quot;websocket&quot;: false,
                       &quot;service&quot;: &quot;5901&quot;, &quot;host&quot;: &quot;0.0.0.0&quot; },
           &quot;client&quot;: { &quot;family&quot;: &quot;ipv4&quot;, &quot;service&quot;: &quot;58425&quot;, &quot;websocket&quot;: false,
                       &quot;host&quot;: &quot;127.0.0.1&quot;, &quot;sasl_username&quot;: &quot;luiz&quot; } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1262976601, &quot;microseconds&quot;: 975795 } }
</pre>
<h2>INPUT</h2> <dl> 
<dt><b>Object MouseInfo (Since: 0.14)</b></dt> 
<dd>Information about a mouse device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the mouse device</li> <li><b>index</b> (<b>int</b>) -- the index of the mouse device</li> <li><b>current</b> (<b>boolean</b>) -- true if this device is currently receiving mouse events</li> <li><b>absolute</b> (<b>boolean</b>) -- true if this device supports absolute coordinates as input</li>
</ul>
<dl> 
<dt><b>Command query-mice (Since: 0.14)</b></dt> 
<dd>Return information about each active mouse device</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>MouseInfo</b><b>]</b> -- a list of info for each device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-mice&quot; }
&lt;- { &quot;return&quot;: [
         {
            &quot;name&quot;:&quot;QEMU Microsoft Mouse&quot;,
            &quot;index&quot;:0,
            &quot;current&quot;:false,
            &quot;absolute&quot;:false
         },
         {
            &quot;name&quot;:&quot;QEMU PS/2 Mouse&quot;,
            &quot;index&quot;:1,
            &quot;current&quot;:true,
            &quot;absolute&quot;:true
         }
      ]
   }
</pre>
<dl> 
<dt><b>Enum QKeyCode (Since: 1.3)</b></dt> 
<dd>An enumeration of key name. <p>This is used by the <b>send-key</b> command.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unmapped</b> -- since 2.0</li> <li><b>pause</b> -- since 2.0</li> <li><b>ro</b> -- since 2.4</li> <li><b>kp_comma</b> -- since 2.4</li> <li><b>kp_equals</b> -- since 2.6</li> <li><b>power</b> -- since 2.6</li> <li><b>hiragana</b> -- since 2.9</li> <li><b>henkan</b> -- since 2.9</li> <li><b>yen</b> -- since 2.9</li> <li><b>sleep</b> -- since 2.10</li> <li><b>wake</b> -- since 2.10</li> <li><b>audionext</b> -- since 2.10</li> <li><b>audioprev</b> -- since 2.10</li> <li><b>audiostop</b> -- since 2.10</li> <li><b>audioplay</b> -- since 2.10</li> <li><b>audiomute</b> -- since 2.10</li> <li><b>volumeup</b> -- since 2.10</li> <li><b>volumedown</b> -- since 2.10</li> <li><b>mediaselect</b> -- since 2.10</li> <li><b>mail</b> -- since 2.10</li> <li><b>calculator</b> -- since 2.10</li> <li><b>computer</b> -- since 2.10</li> <li><b>ac_home</b> -- since 2.10</li> <li><b>ac_back</b> -- since 2.10</li> <li><b>ac_forward</b> -- since 2.10</li> <li><b>ac_refresh</b> -- since 2.10</li> <li><b>ac_bookmarks</b> -- since 2.10</li> <li><b>muhenkan</b> -- since 2.12</li> <li><b>katakanahiragana</b> -- since 2.12</li> <li><b>lang1</b> -- since 6.1</li> <li><b>lang2</b> -- since 6.1</li> <li><b>f13</b> -- since 8.0</li> <li><b>f14</b> -- since 8.0</li> <li><b>f15</b> -- since 8.0</li> <li><b>f16</b> -- since 8.0</li> <li><b>f17</b> -- since 8.0</li> <li><b>f18</b> -- since 8.0</li> <li><b>f19</b> -- since 8.0</li> <li><b>f20</b> -- since 8.0</li> <li><b>f21</b> -- since 8.0</li> <li><b>f22</b> -- since 8.0</li> <li><b>f23</b> -- since 8.0</li> <li><b>f24</b> -- since 8.0</li> <li><b>shift</b> -- Not documented</li> <li><b>shift_r</b> -- Not documented</li> <li><b>alt</b> -- Not documented</li> <li><b>alt_r</b> -- Not documented</li> <li><b>ctrl</b> -- Not documented</li> <li><b>ctrl_r</b> -- Not documented</li> <li><b>menu</b> -- Not documented</li> <li><b>esc</b> -- Not documented</li> <li><b>1</b> -- Not documented</li> <li><b>2</b> -- Not documented</li> <li><b>3</b> -- Not documented</li> <li><b>4</b> -- Not documented</li> <li><b>5</b> -- Not documented</li> <li><b>6</b> -- Not documented</li> <li><b>7</b> -- Not documented</li> <li><b>8</b> -- Not documented</li> <li><b>9</b> -- Not documented</li> <li><b>0</b> -- Not documented</li> <li><b>minus</b> -- Not documented</li> <li><b>equal</b> -- Not documented</li> <li><b>backspace</b> -- Not documented</li> <li><b>tab</b> -- Not documented</li> <li><b>q</b> -- Not documented</li> <li><b>w</b> -- Not documented</li> <li><b>e</b> -- Not documented</li> <li><b>r</b> -- Not documented</li> <li><b>t</b> -- Not documented</li> <li><b>y</b> -- Not documented</li> <li><b>u</b> -- Not documented</li> <li><b>i</b> -- Not documented</li> <li><b>o</b> -- Not documented</li> <li><b>p</b> -- Not documented</li> <li><b>bracket_left</b> -- Not documented</li> <li><b>bracket_right</b> -- Not documented</li> <li><b>ret</b> -- Not documented</li> <li><b>a</b> -- Not documented</li> <li><b>s</b> -- Not documented</li> <li><b>d</b> -- Not documented</li> <li><b>f</b> -- Not documented</li> <li><b>g</b> -- Not documented</li> <li><b>h</b> -- Not documented</li> <li><b>j</b> -- Not documented</li> <li><b>k</b> -- Not documented</li> <li><b>l</b> -- Not documented</li> <li><b>semicolon</b> -- Not documented</li> <li><b>apostrophe</b> -- Not documented</li> <li><b>grave_accent</b> -- Not documented</li> <li><b>backslash</b> -- Not documented</li> <li><b>z</b> -- Not documented</li> <li><b>x</b> -- Not documented</li> <li><b>c</b> -- Not documented</li> <li><b>v</b> -- Not documented</li> <li><b>b</b> -- Not documented</li> <li><b>n</b> -- Not documented</li> <li><b>m</b> -- Not documented</li> <li><b>comma</b> -- Not documented</li> <li><b>dot</b> -- Not documented</li> <li><b>slash</b> -- Not documented</li> <li><b>asterisk</b> -- Not documented</li> <li><b>spc</b> -- Not documented</li> <li><b>caps_lock</b> -- Not documented</li> <li><b>f1</b> -- Not documented</li> <li><b>f2</b> -- Not documented</li> <li><b>f3</b> -- Not documented</li> <li><b>f4</b> -- Not documented</li> <li><b>f5</b> -- Not documented</li> <li><b>f6</b> -- Not documented</li> <li><b>f7</b> -- Not documented</li> <li><b>f8</b> -- Not documented</li> <li><b>f9</b> -- Not documented</li> <li><b>f10</b> -- Not documented</li> <li><b>num_lock</b> -- Not documented</li> <li><b>scroll_lock</b> -- Not documented</li> <li><b>kp_divide</b> -- Not documented</li> <li><b>kp_multiply</b> -- Not documented</li> <li><b>kp_subtract</b> -- Not documented</li> <li><b>kp_add</b> -- Not documented</li> <li><b>kp_enter</b> -- Not documented</li> <li><b>kp_decimal</b> -- Not documented</li> <li><b>sysrq</b> -- Not documented</li> <li><b>kp_0</b> -- Not documented</li> <li><b>kp_1</b> -- Not documented</li> <li><b>kp_2</b> -- Not documented</li> <li><b>kp_3</b> -- Not documented</li> <li><b>kp_4</b> -- Not documented</li> <li><b>kp_5</b> -- Not documented</li> <li><b>kp_6</b> -- Not documented</li> <li><b>kp_7</b> -- Not documented</li> <li><b>kp_8</b> -- Not documented</li> <li><b>kp_9</b> -- Not documented</li> <li><b>less</b> -- Not documented</li> <li><b>f11</b> -- Not documented</li> <li><b>f12</b> -- Not documented</li> <li><b>print</b> -- Not documented</li> <li><b>home</b> -- Not documented</li> <li><b>pgup</b> -- Not documented</li> <li><b>pgdn</b> -- Not documented</li> <li><b>end</b> -- Not documented</li> <li><b>left</b> -- Not documented</li> <li><b>up</b> -- Not documented</li> <li><b>down</b> -- Not documented</li> <li><b>right</b> -- Not documented</li> <li><b>insert</b> -- Not documented</li> <li><b>delete</b> -- Not documented</li> <li><b>stop</b> -- Not documented</li> <li><b>again</b> -- Not documented</li> <li><b>props</b> -- Not documented</li> <li><b>undo</b> -- Not documented</li> <li><b>front</b> -- Not documented</li> <li><b>copy</b> -- Not documented</li> <li><b>open</b> -- Not documented</li> <li><b>paste</b> -- Not documented</li> <li><b>find</b> -- Not documented</li> <li><b>cut</b> -- Not documented</li> <li><b>lf</b> -- Not documented</li> <li><b>help</b> -- Not documented</li> <li><b>meta_l</b> -- Not documented</li> <li><b>meta_r</b> -- Not documented</li> <li><b>compose</b> -- Not documented</li>
</ul>
<p>'sysrq' was mistakenly added to hack around the fact that the ps2 driver was not generating correct scancodes sequences when 'alt+print' was pressed. This flaw is now fixed and the 'sysrq' key serves no further purpose. Any further use of 'sysrq' will be transparently changed to 'print', so they are effectively synonyms.</p><dl> 
<dt><b>Enum KeyValueKind (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>number</b> -- Not documented</li> <li><b>qcode</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object IntWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>int</b>) -- a numeric key code</dd>
</dl>
<dl> 
<dt><b>Object QKeyCodeWrapper (Since: 1.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>QKeyCode</b>) -- An enumeration of key name</dd>
</dl>
<dl> 
<dt><b>Object KeyValue (Since: 1.3)</b></dt> 
<dd>Represents a keyboard key.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>KeyValueKind</b>) -- key encoding</li> <li>When <b>type</b> is <b>number</b>: The members of <b>IntWrapper</b>.</li> <li>When <b>type</b> is <b>qcode</b>: The members of <b>QKeyCodeWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Command send-key (Since: 1.3)</b></dt> 
<dd>Send keys to guest.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>keys</b> (<b>[</b><b>KeyValue</b><b>]</b>) -- An array of <b>KeyValue</b> elements. All <b>KeyValues</b> in this array are simultaneously sent to the guest. A <b>KeyValue</b>.number value is sent directly to the guest, while <b>KeyValue</b>.qcode must be a valid <b>QKeyCode</b> value</li> <li><b>hold-time</b> (<b>int</b>, <i>optional</i>) -- time to delay key up events, milliseconds. Defaults to 100</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If key is unknown or redundant, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;send-key&quot;,
     &quot;arguments&quot;: { &quot;keys&quot;: [ { &quot;type&quot;: &quot;qcode&quot;, &quot;data&quot;: &quot;ctrl&quot; },
                              { &quot;type&quot;: &quot;qcode&quot;, &quot;data&quot;: &quot;alt&quot; },
                              { &quot;type&quot;: &quot;qcode&quot;, &quot;data&quot;: &quot;delete&quot; } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum InputButton (Since: 2.0)</b></dt> 
<dd>Button of a pointer input device (mouse, tablet).</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>side</b> -- front side button of a 5-button mouse (since 2.9)</li> <li><b>extra</b> -- rear side button of a 5-button mouse (since 2.9)</li> <li><b>touch</b> -- screen contact on a multi-touch device (since 8.1)</li> <li><b>left</b> -- Not documented</li> <li><b>middle</b> -- Not documented</li> <li><b>right</b> -- Not documented</li> <li><b>wheel-up</b> -- Not documented</li> <li><b>wheel-down</b> -- Not documented</li> <li><b>wheel-left</b> -- Not documented</li> <li><b>wheel-right</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum InputAxis (Since: 2.0)</b></dt> 
<dd>Position axis of a pointer input device (mouse, tablet).</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>x</b> -- Not documented</li> <li><b>y</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum InputMultiTouchType (Since: 8.1)</b></dt> 
<dd>Type of a multi-touch event.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>begin</b> -- A new touch event sequence has just started.</li> <li><b>update</b> -- A touch event sequence has been updated.</li> <li><b>end</b> -- A touch event sequence has finished.</li> <li><b>cancel</b> -- A touch event sequence has been canceled.</li> <li><b>data</b> -- Absolute position data.</li>
</ul>
<dl> 
<dt><b>Object InputKeyEvent (Since: 2.0)</b></dt> 
<dd>Keyboard input event.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>key</b> (<b>KeyValue</b>) -- Which key this event is for.</li> <li><b>down</b> (<b>boolean</b>) -- True for key-down and false for key-up events.</li>
</ul>
<dl> 
<dt><b>Object InputBtnEvent (Since: 2.0)</b></dt> 
<dd>Pointer button input event.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>button</b> (<b>InputButton</b>) -- Which button this event is for.</li> <li><b>down</b> (<b>boolean</b>) -- True for key-down and false for key-up events.</li>
</ul>
<dl> 
<dt><b>Object InputMoveEvent (Since: 2.0)</b></dt> 
<dd>Pointer motion input event.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>axis</b> (<b>InputAxis</b>) -- Which axis is referenced by <b>value</b>.</li> <li><b>value</b> (<b>int</b>) -- Pointer position. For absolute coordinates the valid range is 0 to 0x7fff.</li>
</ul>
<dl> 
<dt><b>Object InputMultiTouchEvent (Since: 8.1)</b></dt> 
<dd>MultiTouch input event.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>InputMultiTouchType</b>) -- The type of multi-touch event.</li> <li><b>slot</b> (<b>int</b>) -- Which slot has generated the event.</li> <li><b>tracking-id</b> (<b>int</b>) -- ID to correlate this event with previously generated events.</li> <li><b>axis</b> (<b>InputAxis</b>) -- Which axis is referenced by <b>value</b>.</li> <li><b>value</b> (<b>int</b>) -- Contact position.</li>
</ul>
<dl> 
<dt><b>Enum InputEventKind (Since: 2.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>key</b> -- a keyboard input event</li> <li><b>btn</b> -- a pointer button input event</li> <li><b>rel</b> -- a relative pointer motion input event</li> <li><b>abs</b> -- an absolute pointer motion input event</li> <li><b>mtt</b> -- a multi-touch input event</li>
</ul>
<dl> 
<dt><b>Object InputKeyEventWrapper (Since: 2.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>InputKeyEvent</b>) -- Keyboard input event</dd>
</dl>
<dl> 
<dt><b>Object InputBtnEventWrapper (Since: 2.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>InputBtnEvent</b>) -- Pointer button input event</dd>
</dl>
<dl> 
<dt><b>Object InputMoveEventWrapper (Since: 2.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>InputMoveEvent</b>) -- Pointer motion input event</dd>
</dl>
<dl> 
<dt><b>Object InputMultiTouchEventWrapper (Since: 8.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>InputMultiTouchEvent</b>) -- MultiTouch input event</dd>
</dl>
<dl> 
<dt><b>Object InputEvent (Since: 2.0)</b></dt> 
<dd>Input event union.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>InputEventKind</b>) -- the type of input event</li> <li>When <b>type</b> is <b>key</b>: The members of <b>InputKeyEventWrapper</b>.</li> <li>When <b>type</b> is <b>btn</b>: The members of <b>InputBtnEventWrapper</b>.</li> <li>When <b>type</b> is <b>rel</b>: The members of <b>InputMoveEventWrapper</b>.</li> <li>When <b>type</b> is <b>abs</b>: The members of <b>InputMoveEventWrapper</b>.</li> <li>When <b>type</b> is <b>mtt</b>: The members of <b>InputMultiTouchEventWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Command input-send-event (Since: 2.6)</b></dt> 
<dd>Send input event(s) to guest. <p>The <b>device</b> and <b>head</b> parameters can be used to send the input event to specific input devices in case (a) multiple input devices of the same kind are added to the virtual machine and (b) you have configured input routing (see docs/multiseat.txt) for those input devices. The parameters work exactly like the device and head properties of input devices. If <b>device</b> is missing, only devices that have no input routing config are admissible. If <b>device</b> is specified, both input devices with and without input routing config are admissible, but devices with input routing config take precedence.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- display device to send event(s) to.</li> <li><b>head</b> (<b>int</b>, <i>optional</i>) -- head to send event(s) to, in case the display device supports multiple scanouts.</li> <li><b>events</b> (<b>[</b><b>InputEvent</b><b>]</b>) -- List of <b>InputEvent</b> union.</li>
</ul>
<p><b>Note:</b></p> <p>The consoles are visible in the qom tree, under <b>/backend/console[$index]</b>. They have a device link and head property, so it is possible to map which console belongs to which device and display.</p> <dl> 
<dt>Example: Press left mouse button</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;input-send-event&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;video0&quot;,
                    &quot;events&quot;: [ { &quot;type&quot;: &quot;btn&quot;,
                    &quot;data&quot; : { &quot;down&quot;: true, &quot;button&quot;: &quot;left&quot; } } ] } }
 &lt;- { &quot;return&quot;: {} }
 -&gt; { &quot;execute&quot;: &quot;input-send-event&quot;,
     &quot;arguments&quot;: { &quot;device&quot;: &quot;video0&quot;,
                    &quot;events&quot;: [ { &quot;type&quot;: &quot;btn&quot;,
                    &quot;data&quot; : { &quot;down&quot;: false, &quot;button&quot;: &quot;left&quot; } } ] } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Press ctrl-alt-del</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;input-send-event&quot;,
      &quot;arguments&quot;: { &quot;events&quot;: [
         { &quot;type&quot;: &quot;key&quot;, &quot;data&quot; : { &quot;down&quot;: true,
           &quot;key&quot;: {&quot;type&quot;: &quot;qcode&quot;, &quot;data&quot;: &quot;ctrl&quot; } } },
         { &quot;type&quot;: &quot;key&quot;, &quot;data&quot; : { &quot;down&quot;: true,
           &quot;key&quot;: {&quot;type&quot;: &quot;qcode&quot;, &quot;data&quot;: &quot;alt&quot; } } },
         { &quot;type&quot;: &quot;key&quot;, &quot;data&quot; : { &quot;down&quot;: true,
           &quot;key&quot;: {&quot;type&quot;: &quot;qcode&quot;, &quot;data&quot;: &quot;delete&quot; } } } ] } }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Move mouse pointer to absolute coordinates</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;input-send-event&quot; ,
   &quot;arguments&quot;: { &quot;events&quot;: [
                { &quot;type&quot;: &quot;abs&quot;, &quot;data&quot; : { &quot;axis&quot;: &quot;x&quot;, &quot;value&quot; : 20000 } },
                { &quot;type&quot;: &quot;abs&quot;, &quot;data&quot; : { &quot;axis&quot;: &quot;y&quot;, &quot;value&quot; : 400 } } ] } }
 &lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object DisplayGTK (Since: 2.12)</b></dt> 
<dd>GTK display options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>grab-on-hover</b> (<b>boolean</b>, <i>optional</i>) -- Grab keyboard input on mouse hover.</li> <li><b>zoom-to-fit</b> (<b>boolean</b>, <i>optional</i>) -- Zoom guest display to fit into the host window. When turned off the host window will be resized instead. In case the display device can notify the guest on window resizes (virtio-gpu) this will default to &quot;on&quot;, assuming the guest will resize the display to match the window size then. Otherwise it defaults to &quot;off&quot;. (Since 3.1)</li> <li><b>show-tabs</b> (<b>boolean</b>, <i>optional</i>) -- Display the tab bar for switching between the various graphical interfaces (e.g. VGA and virtual console character devices) by default. (Since 7.1)</li> <li><b>show-menubar</b> (<b>boolean</b>, <i>optional</i>) -- Display the main window menubar. Defaults to &quot;on&quot;. (Since 8.0)</li> <li><b>keep-aspect-ratio</b> (<b>boolean</b>, <i>optional</i>) -- Keep width/height aspect ratio of guest content when resizing host window. Defaults to &quot;on&quot;. (Since 10.1)</li> <li><b>scale</b> (<b>number</b>, <i>optional</i>) -- Set preferred scale of the display. Defaults to 1.0. (Since 10.1)</li>
</ul>
<dl> 
<dt><b>Object DisplayEGLHeadless (Since: 3.1)</b></dt> 
<dd>EGL headless display options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>rendernode</b> (<b>string</b>, <i>optional</i>) -- Which DRM render node should be used. Default is the first available node on the host.</dd>
</dl>
<dl> 
<dt><b>Object DisplayDBus (Since: 7.0)</b></dt> 
<dd>DBus display options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>string</b>, <i>optional</i>) -- The D-Bus bus address (default to the session bus).</li> <li><b>rendernode</b> (<b>string</b>, <i>optional</i>) -- Which DRM render node should be used. Default is the first available node on the host.</li> <li><b>p2p</b> (<b>boolean</b>, <i>optional</i>) -- Whether to use peer-to-peer connections (accepted through <b>add_client</b>).</li> <li><b>audiodev</b> (<b>string</b>, <i>optional</i>) -- Use the specified DBus audiodev to export audio.</li>
</ul>
<dl> 
<dt><b>Enum DisplayGLMode (Since: 3.0)</b></dt> 
<dd>Display OpenGL mode.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>off</b> -- Disable OpenGL (default).</li> <li><b>on</b> -- Use OpenGL, pick context type automatically. Would better be named 'auto' but is called 'on' for backward compatibility with bool type.</li> <li><b>core</b> -- Use OpenGL with Core (desktop) Context.</li> <li><b>es</b> -- Use OpenGL with ES (embedded systems) Context.</li>
</ul>
<dl> 
<dt><b>Object DisplayCurses (Since: 4.0)</b></dt> 
<dd>Curses display options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>charset</b> (<b>string</b>, <i>optional</i>) -- Font charset used by guest (default: CP437).</dd>
</dl>
<dl> 
<dt><b>Object DisplayCocoa (Since: 7.0)</b></dt> 
<dd>Cocoa display options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>left-command-key</b> (<b>boolean</b>, <i>optional</i>) -- Enable/disable forwarding of left command key to guest. Allows command-tab window switching on the host without sending this key to the guest when &quot;off&quot;. Defaults to &quot;on&quot;</li> <li><b>full-grab</b> (<b>boolean</b>, <i>optional</i>) -- Capture all key presses, including system combos. This requires accessibility permissions, since it performs a global grab on key events. (default: off) See &lt;https://support.apple.com/en-in/guide/mac-help/mh32356/mac&gt;</li> <li><b>swap-opt-cmd</b> (<b>boolean</b>, <i>optional</i>) -- Swap the Option and Command keys so that their key codes match their position on non-Mac keyboards and you can use Meta/Super and Alt where you expect them. (default: off)</li> <li><b>zoom-to-fit</b> (<b>boolean</b>, <i>optional</i>) -- Zoom guest display to fit into the host window. When turned off the host window will be resized instead. Defaults to &quot;off&quot;. (Since 8.2)</li> <li><b>zoom-interpolation</b> (<b>boolean</b>, <i>optional</i>) -- Apply interpolation to smooth output when zoom-to-fit is enabled. Defaults to &quot;off&quot;. (Since 9.0)</li>
</ul>
<dl> 
<dt><b>Enum HotKeyMod (Since: 7.1)</b></dt> 
<dd>Set of modifier keys that need to be held for shortcut key actions.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>lctrl-lalt</b> -- Not documented</li> <li><b>lshift-lctrl-lalt</b> -- Not documented</li> <li><b>rctrl</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object DisplaySDL (Since: 7.1)</b></dt> 
<dd>SDL2 display options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>grab-mod</b> (<b>HotKeyMod</b>, <i>optional</i>) -- Modifier keys that should be pressed together with the &quot;G&quot; key to release the mouse grab.</dd>
</dl>
<dl> 
<dt><b>Enum DisplayType (Since: 2.12)</b></dt> 
<dd>Display (user interface) type.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>default</b> -- The default user interface, selecting from the first available of gtk, sdl, cocoa, and vnc.</li> <li><b>none</b> -- No user interface or video output display. The guest will still see an emulated graphics card, but its output will not be displayed to the QEMU user.</li> <li><b>gtk</b> -- The GTK user interface.</li> <li><b>sdl</b> -- The SDL user interface.</li> <li><b>egl-headless</b> -- No user interface, offload GL operations to a local DRI device. Graphical display need to be paired with VNC or Spice. (Since 3.1)</li> <li><b>curses</b> -- Display video output via curses. For graphics device models which support a text mode, QEMU can display this output using a curses/ncurses interface. Nothing is displayed when the graphics device is in graphical mode or if the graphics device does not support a text mode. Generally only the VGA device models support text mode.</li> <li><b>cocoa</b> -- The Cocoa user interface.</li> <li><b>spice-app</b> -- Set up a Spice server and run the default associated application to connect to it. The server will redirect the serial console and QEMU monitors. (Since 4.0)</li> <li><b>dbus</b> -- Start a D-Bus service for the display. (Since 7.0)</li>
</ul>
<dl> 
<dt><b>Object DisplayOptions (Since: 2.12)</b></dt> 
<dd>Display (user interface) options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>DisplayType</b>) -- Which <b>DisplayType</b> QEMU should use.</li> <li><b>full-screen</b> (<b>boolean</b>, <i>optional</i>) -- Start user interface in fullscreen mode (default: off).</li> <li><b>window-close</b> (<b>boolean</b>, <i>optional</i>) -- Allow to quit QEMU with window close button (default: on).</li> <li><b>show-cursor</b> (<b>boolean</b>, <i>optional</i>) -- Force showing the mouse cursor (default: off). (since: 5.0)</li> <li><b>gl</b> (<b>DisplayGLMode</b>, <i>optional</i>) -- Enable OpenGL support (default: off).</li> <li>When <b>type</b> is <b>gtk</b>: The members of <b>DisplayGTK</b>.</li> <li>When <b>type</b> is <b>cocoa</b>: The members of <b>DisplayCocoa</b>.</li> <li>When <b>type</b> is <b>curses</b>: The members of <b>DisplayCurses</b>.</li> <li>When <b>type</b> is <b>egl-headless</b>: The members of <b>DisplayEGLHeadless</b>.</li> <li>When <b>type</b> is <b>dbus</b>: The members of <b>DisplayDBus</b>.</li> <li>When <b>type</b> is <b>sdl</b>: The members of <b>DisplaySDL</b>.</li>
</ul>
<dl> 
<dt><b>Command query-display-options (Since: 3.1)</b></dt> 
<dd>Return information about display configuration</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>DisplayOptions</b></dd>
</dl>
<dl> 
<dt><b>Enum DisplayReloadType (Since: 6.0)</b></dt> 
<dd>Available DisplayReload types.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>vnc</b> -- VNC display</dd>
</dl>
<dl> 
<dt><b>Object DisplayReloadOptionsVNC (Since: 6.0)</b></dt> 
<dd>Specify the VNC reload options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>tls-certs</b> (<b>boolean</b>, <i>optional</i>) -- reload tls certs or not.</dd>
</dl>
<dl> 
<dt><b>Object DisplayReloadOptions (Since: 6.0)</b></dt> 
<dd>Options of the display configuration reload.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>DisplayReloadType</b>) -- Specify the display type.</li> <li>When <b>type</b> is <b>vnc</b>: The members of <b>DisplayReloadOptionsVNC</b>.</li>
</ul>
<dl> 
<dt><b>Command display-reload (Since: 6.0)</b></dt> 
<dd>Reload display configuration.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>DisplayReloadOptions</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;display-reload&quot;,
     &quot;arguments&quot;: { &quot;type&quot;: &quot;vnc&quot;, &quot;tls-certs&quot;: true  } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum DisplayUpdateType (Since: 7.1)</b></dt> 
<dd>Available DisplayUpdate types.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>vnc</b> -- VNC display</dd>
</dl>
<dl> 
<dt><b>Object DisplayUpdateOptionsVNC (Since: 7.1)</b></dt> 
<dd>Specify the VNC reload options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>addresses</b> (<b>[</b><b>SocketAddress</b><b>]</b>, <i>optional</i>) -- If specified, change set of addresses to listen for connections. Addresses configured for websockets are not touched.</dd>
</dl>
<dl> 
<dt><b>Object DisplayUpdateOptions (Since: 7.1)</b></dt> 
<dd>Options of the display configuration reload.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>DisplayUpdateType</b>) -- Specify the display type.</li> <li>When <b>type</b> is <b>vnc</b>: The members of <b>DisplayUpdateOptionsVNC</b>.</li>
</ul>
<dl> 
<dt><b>Command display-update (Since: 7.1)</b></dt> 
<dd>Update display configuration.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>DisplayUpdateOptions</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;display-update&quot;,
     &quot;arguments&quot;: { &quot;type&quot;: &quot;vnc&quot;, &quot;addresses&quot;:
                    [ { &quot;type&quot;: &quot;inet&quot;, &quot;host&quot;: &quot;0.0.0.0&quot;,
                        &quot;port&quot;: &quot;5901&quot; } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command client_migrate_info (Since: 0.14)</b></dt> 
<dd>Set migration information for remote display. This makes the server ask the client to automatically reconnect using the new parameters once migration finished successfully. Only implemented for SPICE.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>protocol</b> (<b>string</b>) -- must be &quot;spice&quot;</li> <li><b>hostname</b> (<b>string</b>) -- migration target hostname</li> <li><b>port</b> (<b>int</b>, <i>optional</i>) -- spice tcp port for plaintext channels</li> <li><b>tls-port</b> (<b>int</b>, <i>optional</i>) -- spice tcp port for tls-secured channels</li> <li><b>cert-subject</b> (<b>string</b>, <i>optional</i>) -- server certificate subject</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;client_migrate_info&quot;,
     &quot;arguments&quot;: { &quot;protocol&quot;: &quot;spice&quot;,
                    &quot;hostname&quot;: &quot;virt42.lab.kraxel.org&quot;,
                    &quot;port&quot;: 1234 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>USER AUTHORIZATION</h2> <dl> 
<dt><b>Enum QAuthZListPolicy (Since: 4.0)</b></dt> 
<dd>The authorization policy result</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>deny</b> -- deny access</li> <li><b>allow</b> -- allow access</li>
</ul>
<dl> 
<dt><b>Enum QAuthZListFormat (Since: 4.0)</b></dt> 
<dd>The authorization policy match format</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>exact</b> -- an exact string match</li> <li><b>glob</b> -- string with ? and * shell wildcard support</li>
</ul>
<dl> 
<dt><b>Object QAuthZListRule (Since: 4.0)</b></dt> 
<dd>A single authorization rule.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>match</b> (<b>string</b>) -- a string or glob to match against a user identity</li> <li><b>policy</b> (<b>QAuthZListPolicy</b>) -- the result to return if <b>match</b> evaluates to true</li> <li><b>format</b> (<b>QAuthZListFormat</b>, <i>optional</i>) -- the format of the <b>match</b> rule (default 'exact')</li>
</ul>
<dl> 
<dt><b>Object AuthZListProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-list objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>policy</b> (<b>QAuthZListPolicy</b>, <i>optional</i>) -- Default policy to apply when no rule matches (default: deny)</li> <li><b>rules</b> (<b>[</b><b>QAuthZListRule</b><b>]</b>, <i>optional</i>) -- Authorization rules based on matching user</li>
</ul>
<dl> 
<dt><b>Object AuthZListFileProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-listfile objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- File name to load the configuration from. The file must contain valid JSON for <b>AuthZListProperties</b>.</li> <li><b>refresh</b> (<b>boolean</b>, <i>optional</i>) -- If true, inotify is used to monitor the file, automatically reloading changes. If an error occurs during reloading, all authorizations will fail until the file is next successfully loaded. (default: true if the binary was built with CONFIG_INOTIFY1, false otherwise)</li>
</ul>
<dl> 
<dt><b>Object AuthZPAMProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-pam objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>service</b> (<b>string</b>) -- PAM service name to use for authorization</dd>
</dl>
<dl> 
<dt><b>Object AuthZSimpleProperties (Since: 4.0)</b></dt> 
<dd>Properties for authz-simple objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>identity</b> (<b>string</b>) -- Identifies the allowed user. Its format depends on the network service that authorization object is associated with. For authorizing based on TLS x509 certificates, the identity must be the x509 distinguished name.</dd>
</dl>
<h2>MIGRATION</h2> <dl> 
<dt><b>Object MigrationStats (Since: 0.14)</b></dt> 
<dd>Detailed migration status.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>transferred</b> (<b>int</b>) -- amount of bytes already transferred to the target VM</li> <li><b>remaining</b> (<b>int</b>) -- amount of bytes remaining to be transferred to the target VM</li> <li><b>total</b> (<b>int</b>) -- total amount of bytes involved in the migration process</li> <li><b>duplicate</b> (<b>int</b>) -- number of duplicate (zero) pages (since 1.2)</li> <li><b>normal</b> (<b>int</b>) -- number of normal pages (since 1.2)</li> <li><b>normal-bytes</b> (<b>int</b>) -- number of normal bytes sent (since 1.2)</li> <li><b>dirty-pages-rate</b> (<b>int</b>) -- number of pages dirtied by second by the guest (since 1.3)</li> <li><b>mbps</b> (<b>number</b>) -- throughput in megabits/sec. (since 1.6)</li> <li><b>dirty-sync-count</b> (<b>int</b>) -- number of times that dirty ram was synchronized (since 2.1)</li> <li><b>postcopy-requests</b> (<b>int</b>) -- The number of page requests received from the destination (since 2.7)</li> <li><b>page-size</b> (<b>int</b>) -- The number of bytes per page for the various page-based statistics (since 2.10)</li> <li><b>multifd-bytes</b> (<b>int</b>) -- The number of bytes sent through multifd (since 3.0)</li> <li><b>pages-per-second</b> (<b>int</b>) -- the number of memory pages transferred per second (Since 4.0)</li> <li><b>precopy-bytes</b> (<b>int</b>) -- The number of bytes sent in the pre-copy phase (since 7.0).</li> <li><b>downtime-bytes</b> (<b>int</b>) -- The number of bytes sent while the guest is paused (since 7.0).</li> <li><b>postcopy-bytes</b> (<b>int</b>) -- The number of bytes sent during the post-copy phase (since 7.0).</li> <li><b>dirty-sync-missed-zero-copy</b> (<b>int</b>) -- Number of times dirty RAM synchronization could not avoid copying dirty pages. This is between 0 and <b>dirty-sync-count</b> * <b>multifd-channels</b>. (since 7.1)</li>
</ul>
<dl> 
<dt><b>Object XBZRLECacheStats (Since: 1.2)</b></dt> 
<dd>Detailed XBZRLE migration cache statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cache-size</b> (<b>int</b>) -- XBZRLE cache size</li> <li><b>bytes</b> (<b>int</b>) -- amount of bytes already transferred to the target VM</li> <li><b>pages</b> (<b>int</b>) -- amount of pages transferred to the target VM</li> <li><b>cache-miss</b> (<b>int</b>) -- number of cache miss</li> <li><b>cache-miss-rate</b> (<b>number</b>) -- rate of cache miss (since 2.1)</li> <li><b>encoding-rate</b> (<b>number</b>) -- rate of encoded bytes (since 5.1)</li> <li><b>overflow</b> (<b>int</b>) -- number of overflows</li>
</ul>
<dl> 
<dt><b>Object CompressionStats (Since: 3.1)</b></dt> 
<dd>Detailed migration compression statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pages</b> (<b>int</b>) -- amount of pages compressed and transferred to the target VM</li> <li><b>busy</b> (<b>int</b>) -- count of times that no free thread was available to compress data</li> <li><b>busy-rate</b> (<b>number</b>) -- rate of thread busy</li> <li><b>compressed-size</b> (<b>int</b>) -- amount of bytes after compression</li> <li><b>compression-rate</b> (<b>number</b>) -- rate of compressed size</li>
</ul>
<dl> 
<dt><b>Enum MigrationStatus (Since: 2.3)</b></dt> 
<dd>An enumeration of migration status.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- no migration has ever happened.</li> <li><b>setup</b> -- migration process has been initiated.</li> <li><b>cancelling</b> -- in the process of cancelling migration.</li> <li><b>cancelled</b> -- cancelling migration is finished.</li> <li><b>active</b> -- in the process of doing migration.</li> <li><b>postcopy-active</b> -- like active, but now in postcopy mode. (since 2.5)</li> <li><b>postcopy-device</b> -- like postcopy-active, but the destination is still loading device state and is not running yet. If migration fails during this state, the source side will resume. If there is no return-path from destination to source, this state is skipped. (since 10.2)</li> <li><b>postcopy-paused</b> -- during postcopy but paused. (since 3.0)</li> <li><b>postcopy-recover-setup</b> -- setup phase for a postcopy recovery process, preparing for a recovery phase to start. (since 9.1)</li> <li><b>postcopy-recover</b> -- trying to recover from a paused postcopy. (since 3.0)</li> <li><b>completed</b> -- migration is finished.</li> <li><b>failing</b> -- error occurred during migration, clean-up underway. (since 11.0)</li> <li><b>failed</b> -- error occurred during migration, clean-up done.</li> <li><b>colo</b> -- VM is in the process of fault tolerance, VM can not get into this state unless colo capability is enabled for migration. (since 2.8)</li> <li><b>pre-switchover</b> -- Paused before device serialisation. (since 2.11)</li> <li><b>device</b> -- During device serialisation (also known as switchover phase). Before 9.2, this is only used when (1) in precopy, and (2) when pre-switchover capability is enabled. After 10.0, this state will always be present for every migration procedure as the switchover phase. (since 2.11)</li> <li><b>wait-unplug</b> -- wait for device unplug request by guest OS to be completed. (since 4.2)</li>
</ul>
<dl> 
<dt><b>Object VfioStats (Since: 5.2)</b></dt> 
<dd>Detailed VFIO devices migration statistics</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>transferred</b> (<b>int</b>) -- amount of bytes transferred to the target VM by VFIO devices</dd>
</dl>
<dl> 
<dt><b>Object MigrationInfo (Since: 0.14)</b></dt> 
<dd>Information about current migration process.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>status</b> (<b>MigrationStatus</b>, <i>optional</i>) -- <b>MigrationStatus</b> describing the current migration status. If this field is not returned, no migration process has been initiated</li> <li><b>ram</b> (<b>MigrationStats</b>, <i>optional</i>) -- <b>MigrationStats</b> containing detailed migration status, only returned if status is 'active' or 'completed'(since 1.2)</li> <li><b>xbzrle-cache</b> (<b>XBZRLECacheStats</b>, <i>optional</i>) -- <b>XBZRLECacheStats</b> containing detailed XBZRLE migration statistics, only returned if XBZRLE feature is on and status is 'active' or 'completed' (since 1.2)</li> <li><b>total-time</b> (<b>int</b>, <i>optional</i>) -- total amount of milliseconds since migration started. If migration has ended, it returns the total migration time. (since 1.2)</li> <li><b>downtime</b> (<b>int</b>, <i>optional</i>) -- only present when migration finishes correctly total downtime in milliseconds for the guest. (since 1.3)</li> <li><b>expected-downtime</b> (<b>int</b>, <i>optional</i>) -- only present while migration is active expected downtime in milliseconds for the guest in last walk of the dirty bitmap. (since 1.3)</li> <li><b>setup-time</b> (<b>int</b>, <i>optional</i>) -- amount of setup time in milliseconds <i>before</i> the iterations begin but <i>after</i> the QMP command is issued. This is designed to provide an accounting of any activities (such as RDMA pinning) which may be expensive, but do not actually occur during the iterative migration rounds themselves. (since 1.6)</li> <li><b>cpu-throttle-percentage</b> (<b>int</b>, <i>optional</i>) -- percentage of time guest cpus are being throttled during auto-converge. This is only present when auto-converge has started throttling guest cpus. (Since 2.7)</li> <li><b>error-desc</b> (<b>string</b>, <i>optional</i>) -- the human readable error description string. Clients should not attempt to parse the error strings. (Since 2.7)</li> <li><b>postcopy-blocktime</b> (<b>int</b>, <i>optional</i>) -- total time when all vCPU were blocked during postcopy live migration. This is only present when the postcopy-blocktime migration capability is enabled. (Since 3.0)</li> <li><b>postcopy-vcpu-blocktime</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- list of the postcopy blocktime per vCPU. This is only present when the postcopy-blocktime migration capability is enabled. (Since 3.0)</li> <li><b>postcopy-latency</b> (<b>int</b>, <i>optional</i>) -- average remote page fault latency (in ns). Note that this doesn't include all faults, but only the ones that require a remote page request. So it should be always bigger than the real average page fault latency. This is only present when the postcopy-blocktime migration capability is enabled. (Since 10.1)</li> <li><b>postcopy-latency-dist</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- remote page fault latency distributions. Each element of the array is the number of faults that fall into the bucket period. For the N-th bucket (N&gt;=0), the latency window is [2^Nus, 2^(N+1)us). For example, the 8th element stores how many remote faults got resolved within [256us, 512us) window. This is only present when the postcopy-blocktime migration capability is enabled. (Since 10.1)</li> <li><b>postcopy-vcpu-latency</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- average remote page fault latency per vCPU (in ns). It has the same definition of <b>postcopy-latency</b>, but instead this is the per-vCPU statistics. This is only present when the postcopy-blocktime migration capability is enabled. (Since 10.1)</li> <li><b>postcopy-non-vcpu-latency</b> (<b>int</b>, <i>optional</i>) -- average remote page fault latency for all faults happend in non-vCPU threads (in ns). It has the same definition of <b>postcopy-latency</b> but this only provides statistics to non-vCPU faults. This is only present when the postcopy-blocktime migration capability is enabled. (Since 10.1)</li> <li><b>socket-address</b> (<b>[</b><b>SocketAddress</b><b>]</b>, <i>optional</i>) -- Only used for tcp, to know what the real port is (Since 4.0)</li> <li><b>vfio</b> (<b>VfioStats</b>, <i>optional</i>) -- <b>VfioStats</b> containing detailed VFIO devices migration statistics, only returned if VFIO device is present, migration is supported by all VFIO devices and status is 'active' or 'completed' (since 5.2)</li> <li><b>blocked-reasons</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- A list of reasons an outgoing migration is blocked. Present and non-empty when migration is blocked. (since 6.0)</li> <li><b>dirty-limit-throttle-time-per-round</b> (<b>int</b>, <i>optional</i>) -- Maximum throttle time (in microseconds) of virtual CPUs each dirty ring full round, which shows how <b>MigrationCapability</b> dirty-limit affects the guest during live migration. (Since 8.1)</li> <li><b>dirty-limit-ring-full-time</b> (<b>int</b>, <i>optional</i>) -- Estimated average dirty ring full time (in microseconds) for each dirty ring full round. The value equals the dirty ring memory size divided by the average dirty page rate of the virtual CPU, which can be used to observe the average memory load of the virtual CPU indirectly. Note that zero means guest doesn't dirty memory. (Since 8.1)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Members <b>postcopy-latency</b>, <b>postcopy-vcpu-latency</b>, <b>postcopy-latency-dist</b>, <b>postcopy-non-vcpu-latency</b> are experimental.</dd>
</dl>
<dl> 
<dt><b>Command query-migrate (Since: 0.14)</b></dt> 
<dd>Return information about current migration process. If migration is active there will be another json-object with RAM migration status.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>MigrationInfo</b></dd>
</dl>
 <dl> 
<dt>Example: Before the first migration</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;query-migrate&quot; }
 &lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example: Migration is done and has succeeded</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;query-migrate&quot; }
 &lt;- { &quot;return&quot;: {
         &quot;status&quot;: &quot;completed&quot;,
         &quot;total-time&quot;:12345,
         &quot;setup-time&quot;:12345,
         &quot;downtime&quot;:12345,
         &quot;ram&quot;:{
           &quot;transferred&quot;:123,
           &quot;remaining&quot;:123,
           &quot;total&quot;:246,
           &quot;duplicate&quot;:123,
           &quot;normal&quot;:123,
           &quot;normal-bytes&quot;:123456,
           &quot;dirty-sync-count&quot;:15
         }
      }
    }
</pre>
 <dl> 
<dt>Example: Migration is done and has failed</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;query-migrate&quot; }
 &lt;- { &quot;return&quot;: { &quot;status&quot;: &quot;failed&quot; } }
</pre>
 <dl> 
<dt>Example: Migration is being performed</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;query-migrate&quot; }
 &lt;- {
       &quot;return&quot;:{
          &quot;status&quot;:&quot;active&quot;,
          &quot;total-time&quot;:12345,
          &quot;setup-time&quot;:12345,
          &quot;expected-downtime&quot;:12345,
          &quot;ram&quot;:{
             &quot;transferred&quot;:123,
             &quot;remaining&quot;:123,
             &quot;total&quot;:246,
             &quot;duplicate&quot;:123,
             &quot;normal&quot;:123,
             &quot;normal-bytes&quot;:123456,
             &quot;dirty-sync-count&quot;:15
          }
       }
    }
</pre>
 <dl> 
<dt>Example: Migration is being performed and XBZRLE is active</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;query-migrate&quot; }
 &lt;- {
       &quot;return&quot;:{
          &quot;status&quot;:&quot;active&quot;,
          &quot;total-time&quot;:12345,
          &quot;setup-time&quot;:12345,
          &quot;expected-downtime&quot;:12345,
          &quot;ram&quot;:{
             &quot;total&quot;:1057024,
             &quot;remaining&quot;:1053304,
             &quot;transferred&quot;:3720,
             &quot;duplicate&quot;:10,
             &quot;normal&quot;:3333,
             &quot;normal-bytes&quot;:3412992,
             &quot;dirty-sync-count&quot;:15
          },
          &quot;xbzrle-cache&quot;:{
             &quot;cache-size&quot;:67108864,
             &quot;bytes&quot;:20971520,
             &quot;pages&quot;:2444343,
             &quot;cache-miss&quot;:2244,
             &quot;cache-miss-rate&quot;:0.123,
             &quot;encoding-rate&quot;:80.1,
             &quot;overflow&quot;:34434
          }
       }
    }
</pre>
<dl> 
<dt><b>Enum MigrationCapability (Since: 1.2)</b></dt> 
<dd>Migration capabilities enumeration</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>xbzrle</b> -- Migration supports xbzrle (Xor Based Zero Run Length Encoding). This feature allows us to minimize migration traffic for certain work loads, by sending compressed difference of the pages</li> <li><b>rdma-pin-all</b> -- Controls whether or not the entire VM memory footprint is mlock()'d on demand or all at once. Refer to docs/rdma.txt for usage. Disabled by default. (since 2.0)</li> <li><b>events</b> -- generate events for each migration state change (since 2.4)</li> <li><b>auto-converge</b> -- If enabled, QEMU will automatically throttle down the guest to speed up convergence of RAM migration. (since 1.6)</li> <li><b>postcopy-ram</b> -- Start executing on the migration target before all of RAM has been migrated, pulling the remaining pages along as needed. The capacity must have the same setting on both source and target or migration will not even start. <b>Note:</b> if the migration fails during postcopy the VM will fail. (since 2.6)</li> <li><b>x-colo</b> -- If enabled, migration will never end, and the state of the VM on the primary side will be migrated continuously to the VM on secondary side, this process is called COarse-Grain LOck Stepping (COLO) for Non-stop Service. (since 2.8)</li> <li><b>release-ram</b> -- if enabled, QEMU will free the migrated ram pages on the source during postcopy-ram migration. (since 2.9)</li> <li><b>return-path</b> -- If enabled, migration will use the return path even for precopy. (since 2.10)</li> <li><b>pause-before-switchover</b> -- Pause outgoing migration before serialising device state and before disabling block IO (since 2.11)</li> <li><b>multifd</b> -- Use more than one fd for migration (since 4.0)</li> <li><b>dirty-bitmaps</b> -- If enabled, QEMU will migrate named dirty bitmaps. (since 2.12)</li> <li><b>postcopy-blocktime</b> -- Calculate downtime for postcopy live migration (since 3.0)</li> <li><b>late-block-activate</b> -- If enabled, the destination will not activate block devices (and thus take locks) immediately at the end of migration. (since 3.0)</li> <li><b>x-ignore-shared</b> -- If enabled, QEMU will not migrate shared memory that is accessible on the destination machine. (since 4.0)</li> <li><b>validate-uuid</b> -- Send the UUID of the source to allow the destination to ensure it is the same. (since 4.2)</li> <li><b>background-snapshot</b> -- If enabled, the migration stream will be a snapshot of the VM exactly at the point when the migration procedure starts. The VM RAM is saved with running VM. (since 6.0)</li> <li><b>zero-copy-send</b> -- Controls behavior on sending memory pages on migration. When true, enables a zero-copy mechanism for sending memory pages, if host supports it. Requires that QEMU be permitted to use locked memory for guest RAM pages. (since 7.1)</li> <li><b>postcopy-preempt</b> -- If enabled, the migration process will allow postcopy requests to preempt precopy stream, so postcopy requests will be handled faster. This is a performance feature and should not affect the correctness of postcopy migration. (since 7.1)</li> <li><b>switchover-ack</b> -- If enabled, migration will not stop the source VM and complete the migration until an ACK is received from the destination that it's OK to do so. Exactly when this ACK is sent depends on the migrated devices that use this feature. For example, a device can use it to make sure some of its data is sent and loaded in the destination before doing switchover. This can reduce downtime if devices that support this capability are present. 'return-path' capability must be enabled to use it. (since 8.1)</li> <li><b>dirty-limit</b> -- If enabled, migration will throttle vCPUs as needed to keep their dirty page rate within <b>vcpu-dirty-limit</b>. This can improve responsiveness of large guests during live migration, and can result in more stable read performance. Requires KVM with accelerator property &quot;dirty-ring-size&quot; set. (Since 8.1)</li> <li><b>mapped-ram</b> -- Migrate using fixed offsets in the migration file for each RAM page. Requires a migration URI that supports seeking, such as a file. (since 9.0)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Members <b>x-colo</b> and <b>x-ignore-shared</b> are experimental.</dd>
</dl>
<dl> 
<dt><b>Object MigrationCapabilityStatus (Since: 1.2)</b></dt> 
<dd>Migration capability information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>capability</b> (<b>MigrationCapability</b>) -- capability enum</li> <li><b>state</b> (<b>boolean</b>) -- capability state bool</li>
</ul>
<dl> 
<dt><b>Command migrate-set-capabilities (Since: 1.2)</b></dt> 
<dd>Enable/Disable the following migration capabilities (like xbzrle)</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>capabilities</b> (<b>[</b><b>MigrationCapabilityStatus</b><b>]</b>) -- json array of capability modifications to make</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-set-capabilities&quot; , &quot;arguments&quot;:
     { &quot;capabilities&quot;: [ { &quot;capability&quot;: &quot;xbzrle&quot;, &quot;state&quot;: true } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command query-migrate-capabilities (Since: 1.2)</b></dt> 
<dd>Return information about the current migration capabilities status</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>MigrationCapabilityStatus</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-migrate-capabilities&quot; }
&lt;- { &quot;return&quot;: [
      {&quot;state&quot;: false, &quot;capability&quot;: &quot;xbzrle&quot;},
      {&quot;state&quot;: false, &quot;capability&quot;: &quot;rdma-pin-all&quot;},
      {&quot;state&quot;: false, &quot;capability&quot;: &quot;auto-converge&quot;},
      {&quot;state&quot;: true, &quot;capability&quot;: &quot;events&quot;},
      {&quot;state&quot;: false, &quot;capability&quot;: &quot;postcopy-ram&quot;},
      {&quot;state&quot;: false, &quot;capability&quot;: &quot;x-colo&quot;}
   ]}
</pre>
<dl> 
<dt><b>Enum MultiFDCompression (Since: 5.0)</b></dt> 
<dd>An enumeration of multifd compression methods.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- no compression.</li> <li><b>zlib</b> -- use zlib compression method.</li> <li><b>zstd</b> -- use zstd compression method.</li> <li><b>qatzip</b> -- use qatzip compression method. (Since 9.2)</li> <li><b>qpl</b> -- use qpl compression method. Query Processing Library(qpl) is based on the deflate compression algorithm and use the Intel In-Memory Analytics Accelerator(IAA) accelerated compression and decompression. (Since 9.1)</li> <li><b>uadk</b> -- use UADK library compression method. (Since 9.1)</li>
</ul>
<dl> 
<dt><b>Enum MigMode</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>normal</b> -- the original form of migration. (since 8.2)</li> <li><b>cpr-reboot</b> -- <p>The <b>migrate</b> command stops the VM and saves state to the URI. After quitting QEMU, the user resumes by running QEMU -incoming.</p> <p>This mode allows the user to quit QEMU, optionally update and reboot the OS, and restart QEMU. If the user reboots, the URI must persist across the reboot, such as by using a file.</p> <p>Unlike normal mode, the use of certain local storage options does not block the migration, but the user must not modify the contents of guest block devices between the quit and restart.</p> <p>This mode supports VFIO devices provided the user first puts the guest in the suspended runstate, such as by issuing <b>guest-suspend-ram</b> &lt;#command-QGA-qapi-schema.guest-suspend-ram&gt; to the QEMU guest agent.</p> <p>Best performance is achieved when the memory backend is shared and the <b>x-ignore-shared</b> migration capability is set, but this is not required. Further, if the user reboots before restarting such a configuration, the shared memory must persist across the reboot, such as by backing it with a dax device.</p> <p><b>cpr-reboot</b> may not be used with postcopy, background-snapshot, or COLO.</p> <p>(since 8.2)</p>  </li> <li><b>cpr-transfer</b> -- <p>This mode allows the user to transfer a guest to a new QEMU instance on the same host with minimal guest pause time by preserving guest RAM in place.</p> <p>Devices and their pinned pages are also preserved for VFIO and IOMMUFD. (since 10.1)</p> <p>The user starts new QEMU on the same host as old QEMU, with command-line arguments to create the same machine, plus the -incoming option for the main migration channel, like normal live migration. In addition, the user adds a second -incoming option with channel type &quot;cpr&quot;. This CPR channel must support file descriptor transfer with SCM_RIGHTS, i.e. it must be a UNIX domain socket.</p> <p>To initiate CPR, the user issues a migrate command to old QEMU, adding a second migration channel of type &quot;cpr&quot; in the channels argument. Old QEMU stops the VM, saves state to the migration channels, and enters the postmigrate state. Execution resumes in new QEMU.</p> <p>New QEMU reads the CPR channel before opening a monitor, hence the CPR channel cannot be specified in the list of channels for a <b>migrate-incoming</b> command. It may only be specified on the command line.</p> <p>The main channel address cannot be a file type, and for an inet socket, the port cannot be 0 (meaning dynamically choose a port).</p> <p>Memory-backend objects must have the share=on attribute, but memory-backend-epc is not supported. The VM must be started with the '-machine aux-ram-share=on' option.</p> <p>When using -incoming defer, you must issue the <b>migrate</b> command to old QEMU before issuing any monitor commands to new QEMU. However, new QEMU does not open and read the migration stream until you issue the <b>migrate-incoming</b> command.</p> <p>(since 10.0)</p>  </li> <li><b>cpr-exec</b> -- <p>The migrate command stops the VM, saves state to the migration channel, directly exec's a new version of QEMU on the same host, replacing the original process while retaining its PID, and loads state from the channel. Guest RAM is preserved in place. Devices and their pinned pages are also preserved for VFIO and IOMMUFD.</p> <p>Old QEMU starts new QEMU by exec'ing the command specified by the <b>cpr-exec-command</b> parameter. The command may be a direct invocation of new QEMU, or may be a wrapper that exec's the new QEMU binary.</p> <p>Because old QEMU terminates when new QEMU starts, one cannot stream data between the two, so the channel must be a type, such as a file, that accepts all data before old QEMU exits. Otherwise, old QEMU may quietly block writing to the channel.</p> <p>Memory-backend objects must have the share=on attribute, but memory-backend-epc is not supported. The VM must be started with the '-machine aux-ram-share=on' option.</p> <p>(since 10.2)</p>  </li>
</ul>
<dl> 
<dt><b>Enum ZeroPageDetection (Since: 9.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- Do not perform zero page checking.</li> <li><b>legacy</b> -- Perform zero page checking in main migration thread.</li> <li><b>multifd</b> -- Perform zero page checking in multifd sender thread if multifd migration is enabled, else in the main migration thread as for <b>legacy</b>.</li>
</ul>
<dl> 
<dt><b>Object BitmapMigrationBitmapAliasTransform (Since: 6.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>persistent</b> (<b>boolean</b>, <i>optional</i>) -- If present, the bitmap will be made persistent or transient depending on this parameter.</dd>
</dl>
<dl> 
<dt><b>Object BitmapMigrationBitmapAlias (Since: 5.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- The name of the bitmap.</li> <li><b>alias</b> (<b>string</b>) -- An alias name for migration (for example the bitmap name on the opposite site).</li> <li><b>transform</b> (<b>BitmapMigrationBitmapAliasTransform</b>, <i>optional</i>) -- Allows the modification of the migrated bitmap. (since 6.0)</li>
</ul>
<dl> 
<dt><b>Object BitmapMigrationNodeAlias (Since: 5.2)</b></dt> 
<dd>Maps a block node name and the bitmaps it has to aliases for dirty bitmap migration.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node-name</b> (<b>string</b>) -- A block node name.</li> <li><b>alias</b> (<b>string</b>) -- An alias block node name for migration (for example the node name on the opposite site).</li> <li><b>bitmaps</b> (<b>[</b><b>BitmapMigrationBitmapAlias</b><b>]</b>) -- Mappings for the bitmaps on this node.</li>
</ul>
<dl> 
<dt><b>Enum MigrationParameter (Since: 2.4)</b></dt> 
<dd>Migration parameters enumeration. The enumeration values mirror the members of <b>MigrationParameters</b>.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cpr-exec-command</b> -- Command to start the new QEMU process when <b>mode</b> is <b>cpr-exec</b>. The first list element is the program's filename, the remainder its arguments. (Since 10.2)</li> <li><b>announce-initial</b> -- Not documented</li> <li><b>announce-max</b> -- Not documented</li> <li><b>announce-rounds</b> -- Not documented</li> <li><b>announce-step</b> -- Not documented</li> <li><b>throttle-trigger-threshold</b> -- Not documented</li> <li><b>cpu-throttle-initial</b> -- Not documented</li> <li><b>cpu-throttle-increment</b> -- Not documented</li> <li><b>cpu-throttle-tailslow</b> -- Not documented</li> <li><b>tls-creds</b> -- Not documented</li> <li><b>tls-hostname</b> -- Not documented</li> <li><b>tls-authz</b> -- Not documented</li> <li><b>max-bandwidth</b> -- Not documented</li> <li><b>avail-switchover-bandwidth</b> -- Not documented</li> <li><b>downtime-limit</b> -- Not documented</li> <li><b>x-checkpoint-delay</b> -- Not documented</li> <li><b>multifd-channels</b> -- Not documented</li> <li><b>xbzrle-cache-size</b> -- Not documented</li> <li><b>max-postcopy-bandwidth</b> -- Not documented</li> <li><b>max-cpu-throttle</b> -- Not documented</li> <li><b>multifd-compression</b> -- Not documented</li> <li><b>multifd-zlib-level</b> -- Not documented</li> <li><b>multifd-zstd-level</b> -- Not documented</li> <li><b>multifd-qatzip-level</b> -- Not documented</li> <li><b>block-bitmap-mapping</b> -- Not documented</li> <li><b>x-vcpu-dirty-limit-period</b> -- Not documented</li> <li><b>vcpu-dirty-limit</b> -- Not documented</li> <li><b>mode</b> -- Not documented</li> <li><b>zero-page-detection</b> -- Not documented</li> <li><b>direct-io</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Members <b>x-checkpoint-delay</b> and <b>x-vcpu-dirty-limit-period</b> are experimental.</dd>
</dl>
<dl> 
<dt><b>Command migrate-set-parameters (Since: 2.4)</b></dt> 
<dd>Set migration parameters. All arguments are optional.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>MigrationParameters</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-set-parameters&quot; ,
     &quot;arguments&quot;: { &quot;multifd-channels&quot;: 5 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object MigrationParameters (Since: 2.4)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>announce-initial</b> (<b>int</b>, <i>optional</i>) -- Initial delay (in milliseconds) before sending the first announce (Since 4.0)</li> <li><b>announce-max</b> (<b>int</b>, <i>optional</i>) -- Maximum delay (in milliseconds) between packets in the announcement (Since 4.0)</li> <li><b>announce-rounds</b> (<b>int</b>, <i>optional</i>) -- Number of self-announce packets sent after migration (Since 4.0)</li> <li><b>announce-step</b> (<b>int</b>, <i>optional</i>) -- Increase in delay (in milliseconds) between subsequent packets in the announcement (Since 4.0)</li> <li><b>throttle-trigger-threshold</b> (<b>int</b>, <i>optional</i>) -- The ratio of bytes_dirty_period and bytes_xfer_period to trigger throttling. It is expressed as percentage. The default value is 50. (Since 5.0)</li> <li><b>cpu-throttle-initial</b> (<b>int</b>, <i>optional</i>) -- Initial percentage of time guest cpus are throttled when migration auto-converge is activated. The default value is 20. (Since 2.7)</li> <li><b>cpu-throttle-increment</b> (<b>int</b>, <i>optional</i>) -- throttle percentage increase each time auto-converge detects that migration is not making progress. The default value is 10. (Since 2.7)</li> <li><b>cpu-throttle-tailslow</b> (<b>boolean</b>, <i>optional</i>) -- Make CPU throttling slower at tail stage. At the tail stage of throttling, the Guest is very sensitive to CPU percentage while the <b>cpu-throttle</b> -increment is excessive usually at tail stage. If this parameter is true, we will compute the ideal CPU percentage used by the Guest, which may exactly make the dirty rate match the dirty rate threshold. Then we will choose a smaller throttle increment between the one specified by <b>cpu-throttle-increment</b> and the one generated by ideal CPU percentage. Therefore, it is compatible to traditional throttling, meanwhile the throttle increment won't be excessive at tail stage. The default value is false. (Since 5.1)</li> <li><b>tls-creds</b> (<b>StrOrNull</b>, <i>optional</i>) -- ID of the 'tls-creds' object that provides credentials for establishing a TLS connection over the migration data channel. On the outgoing side of the migration, the credentials must be for a 'client' endpoint, while for the incoming side the credentials must be for a 'server' endpoint. Setting this to a non-empty string enables TLS for all migrations. An empty string means that QEMU will use plain text mode for migration, rather than TLS. This is the default. (Since 2.7)</li> <li><b>tls-hostname</b> (<b>StrOrNull</b>, <i>optional</i>) -- <p>migration target's hostname for validating the server's x509 certificate identity. If empty, QEMU will use the hostname from the migration URI, if any. A non-empty value is required when using x509 based TLS credentials and the migration URI does not include a hostname, such as fd: or exec: based migration. (Since 2.7)</p> <p>Note: empty value works only since 2.9.</p>  </li> <li><b>tls-authz</b> (<b>StrOrNull</b>, <i>optional</i>) -- ID of the 'authz' object subclass that provides access control checking of the TLS x509 certificate distinguished name. This object is only resolved at time of use, so can be deleted and recreated on the fly while the migration server is active. If missing, it will default to denying access (Since 4.0)</li> <li><b>max-bandwidth</b> (<b>int</b>, <i>optional</i>) -- maximum speed for migration, in bytes per second. (Since 2.8)</li> <li><b>avail-switchover-bandwidth</b> (<b>int</b>, <i>optional</i>) -- to set the available bandwidth that migration can use during switchover phase. <b>Note:</b> this does not limit the bandwidth during switchover, but only for calculations when making decisions to switchover. By default, this value is zero, which means QEMU will estimate the bandwidth automatically. This can be set when the estimated value is not accurate, while the user is able to guarantee such bandwidth is available when switching over. When specified correctly, this can make the switchover decision much more accurate. (Since 8.2)</li> <li><b>downtime-limit</b> (<b>int</b>, <i>optional</i>) -- set maximum tolerated downtime for migration. maximum downtime in milliseconds (Since 2.8)</li> <li><b>x-checkpoint-delay</b> (<b>int</b>, <i>optional</i>) -- The delay time (in ms) between two COLO checkpoints in periodic mode. (Since 2.8)</li> <li><b>multifd-channels</b> (<b>int</b>, <i>optional</i>) -- Number of channels used to migrate data in parallel. This is the same number that the number of sockets used for migration. The default value is 2 (since 4.0)</li> <li><b>xbzrle-cache-size</b> (<b>int</b>, <i>optional</i>) -- cache size to be used by XBZRLE migration. It needs to be a multiple of the target page size and a power of 2 (Since 2.11)</li> <li><b>max-postcopy-bandwidth</b> (<b>int</b>, <i>optional</i>) -- Background transfer bandwidth during postcopy. Defaults to 0 (unlimited). In bytes per second. (Since 3.0)</li> <li><b>max-cpu-throttle</b> (<b>int</b>, <i>optional</i>) -- maximum cpu throttle percentage. Defaults to 99. (Since 3.1)</li> <li><b>multifd-compression</b> (<b>MultiFDCompression</b>, <i>optional</i>) -- Which compression method to use. Defaults to none. (Since 5.0)</li> <li><b>multifd-zlib-level</b> (<b>int</b>, <i>optional</i>) -- Set the compression level to be used in live migration, the compression level is an integer between 0 and 9, where 0 means no compression, 1 means the best compression speed, and 9 means best compression ratio which will consume more CPU. Defaults to 1. (Since 5.0)</li> <li><b>multifd-qatzip-level</b> (<b>int</b>, <i>optional</i>) -- Set the compression level to be used in live migration. The level is an integer between 1 and 9, where 1 means the best compression speed, and 9 means the best compression ratio which will consume more CPU. Defaults to 1. (Since 9.2)</li> <li><b>multifd-zstd-level</b> (<b>int</b>, <i>optional</i>) -- Set the compression level to be used in live migration, the compression level is an integer between 0 and 20, where 0 means no compression, 1 means the best compression speed, and 20 means best compression ratio which will consume more CPU. Defaults to 1. (Since 5.0)</li> <li><b>block-bitmap-mapping</b> (<b>[</b><b>BitmapMigrationNodeAlias</b><b>]</b>, <i>optional</i>) -- Maps block nodes and bitmaps on them to aliases for the purpose of dirty bitmap migration. Such aliases may for example be the corresponding names on the opposite site. The mapping must be one-to-one, but not necessarily complete: On the source, unmapped bitmaps and all bitmaps on unmapped nodes will be ignored. On the destination, encountering an unmapped alias in the incoming migration stream will result in a report, and all further bitmap migration data will then be discarded. Note that the destination does not know about bitmaps it does not receive, so there is no limitation or requirement regarding the number of bitmaps received, or how they are named, or on which nodes they are placed. By default (when this parameter has never been set), bitmap names are mapped to themselves. Nodes are mapped to their block device name if there is one, and to their node name otherwise. (Since 5.2)</li> <li><b>x-vcpu-dirty-limit-period</b> (<b>int</b>, <i>optional</i>) -- Periodic time (in milliseconds) of dirty limit during live migration. Should be in the range 1 to 1000ms. Defaults to 1000ms. (Since 8.1)</li> <li><b>vcpu-dirty-limit</b> (<b>int</b>, <i>optional</i>) -- Dirtyrate limit (MB/s) during live migration. Defaults to 1. (Since 8.1)</li> <li><b>mode</b> (<b>MigMode</b>, <i>optional</i>) -- Migration mode. See description in <b>MigMode</b>. Default is 'normal'. (Since 8.2)</li> <li><b>zero-page-detection</b> (<b>ZeroPageDetection</b>, <i>optional</i>) -- Whether and how to detect zero pages. See description in <b>ZeroPageDetection</b>. Default is 'multifd'. (since 9.0)</li> <li><b>direct-io</b> (<b>boolean</b>, <i>optional</i>) -- Open migration files with O_DIRECT when possible. This only has effect if the <b>mapped-ram</b> capability is enabled. (Since 9.1)</li> <li><b>cpr-exec-command</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- Command to start the new QEMU process when <b>mode</b> is <b>cpr-exec</b>. The first list element is the program's filename, the remainder its arguments. (Since 10.2)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Members <b>x-checkpoint-delay</b> and <b>x-vcpu-dirty-limit-period</b> are experimental.</dd>
</dl>
<dl> 
<dt><b>Command query-migrate-parameters (Since: 2.4)</b></dt> 
<dd>Return information about the current migration parameters. Optional members of the return value are always present, except <b>block-bitmap-mapping</b>, which is only present if it has been previously set.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>MigrationParameters</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-migrate-parameters&quot; }
&lt;- { &quot;return&quot;: {
         &quot;multifd-channels&quot;: 2,
         &quot;cpu-throttle-increment&quot;: 10,
         &quot;cpu-throttle-initial&quot;: 20,
         &quot;max-bandwidth&quot;: 33554432,
         &quot;downtime-limit&quot;: 300
      }
   }
</pre>
<dl> 
<dt><b>Command migrate-start-postcopy (Since: 2.5)</b></dt> 
<dd>Followup to a migration command to switch the migration to postcopy mode. The postcopy-ram capability must be set on both source and destination before the original migration command.</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-start-postcopy&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event MIGRATION (Since: 2.4)</b></dt> 
<dd>Emitted when a migration event happens</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>status</b> (<b>MigrationStatus</b>) -- <b>MigrationStatus</b> describing the current migration status.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- {&quot;timestamp&quot;: {&quot;seconds&quot;: 1432121972, &quot;microseconds&quot;: 744001},
    &quot;event&quot;: &quot;MIGRATION&quot;,
    &quot;data&quot;: {&quot;status&quot;: &quot;completed&quot;} }
</pre>
<dl> 
<dt><b>Event MIGRATION_PASS (Since: 2.6)</b></dt> 
<dd>Emitted from the source side of a migration at the start of each pass (when it syncs the dirty bitmap)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>pass</b> (<b>int</b>) -- An incrementing count (starting at 1 on the first pass)</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 1449669631, &quot;microseconds&quot;: 239225},
      &quot;event&quot;: &quot;MIGRATION_PASS&quot;, &quot;data&quot;: {&quot;pass&quot;: 2} }
</pre>
<dl> 
<dt><b>Enum COLOMessage (Since: 2.8)</b></dt> 
<dd>The message transmission between Primary side and Secondary side.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>checkpoint-ready</b> -- Secondary VM (SVM) is ready for checkpointing</li> <li><b>checkpoint-request</b> -- Primary VM (PVM) tells SVM to prepare for checkpointing</li> <li><b>checkpoint-reply</b> -- SVM gets PVM's checkpoint request</li> <li><b>vmstate-send</b> -- VM's state will be sent by PVM.</li> <li><b>vmstate-size</b> -- The total size of VMstate.</li> <li><b>vmstate-received</b> -- VM's state has been received by SVM.</li> <li><b>vmstate-loaded</b> -- VM's state has been loaded by SVM.</li>
</ul>
<dl> 
<dt><b>Enum COLOMode (Since: 2.8)</b></dt> 
<dd>The COLO current mode.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- COLO is disabled.</li> <li><b>primary</b> -- COLO node in primary side.</li> <li><b>secondary</b> -- COLO node in slave side.</li>
</ul>
<dl> 
<dt><b>Enum FailoverStatus (Since: 2.8)</b></dt> 
<dd>An enumeration of COLO failover status</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- no failover has ever happened</li> <li><b>require</b> -- got failover requirement but not handled</li> <li><b>active</b> -- in the process of doing failover</li> <li><b>completed</b> -- finish the process of failover</li> <li><b>relaunch</b> -- restart the failover process, from 'none' -&gt; 'completed' (Since 2.9)</li>
</ul>
<dl> 
<dt><b>Event COLO_EXIT (Since: 3.1)</b></dt> 
<dd>Emitted when VM finishes COLO mode due to some errors happening or at the request of users.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>COLOMode</b>) -- report COLO mode when COLO exited.</li> <li><b>reason</b> (<b>COLOExitReason</b>) -- describes the reason for the COLO exit.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: {&quot;seconds&quot;: 2032141960, &quot;microseconds&quot;: 417172},
     &quot;event&quot;: &quot;COLO_EXIT&quot;, &quot;data&quot;: {&quot;mode&quot;: &quot;primary&quot;, &quot;reason&quot;: &quot;request&quot; } }
</pre>
<dl> 
<dt><b>Enum COLOExitReason (Since: 3.1)</b></dt> 
<dd>The reason for a COLO exit.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- failover has never happened. This state does not occur in the <b>COLO_EXIT</b> event, and is only visible in the result of <b>query-colo-status</b>.</li> <li><b>request</b> -- COLO exit is due to an external request.</li> <li><b>error</b> -- COLO exit is due to an internal error.</li> <li><b>processing</b> -- COLO is currently handling a failover (since 4.0).</li>
</ul>
<dl> 
<dt><b>Command x-colo-lost-heartbeat (Since: 2.8)</b></dt> 
<dd>This command is unstable/experimental.<i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Tell QEMU that heartbeat is lost, request it to do takeover procedures. If this command is sent to the PVM, the Primary side will exit COLO mode. If sent to the Secondary, the Secondary side will run failover work, then takes over server operation to become the service VM.</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-colo-lost-heartbeat&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command migrate_cancel (Since: 0.14)</b></dt> 
<dd>Cancel the currently executing migration process. Allows a new migration to be started right after. When postcopy-ram is in use, cancelling is not allowed after the postcopy phase has started. <p><b>Note:</b></p> </dd>
</dl> <p>This command succeeds even if there is no migration process running.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate_cancel&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command migrate-continue (Since: 2.11)</b></dt> 
<dd>Continue migration when it's in a paused state.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>state</b> (<b>MigrationStatus</b>) -- The state the migration is currently expected to be in</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-continue&quot; , &quot;arguments&quot;:
     { &quot;state&quot;: &quot;pre-switchover&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum MigrationAddressType (Since: 8.2)</b></dt> 
<dd>The migration stream transport mechanisms.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>socket</b> -- Migrate via socket.</li> <li><b>exec</b> -- Direct the migration stream to another process.</li> <li><b>rdma</b> -- Migrate via RDMA.</li> <li><b>file</b> -- Direct the migration stream to a file.</li>
</ul>
<dl> 
<dt><b>Object FileMigrationArgs (Since: 8.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- The file to receive the migration stream</li> <li><b>offset</b> (<b>int</b>) -- The file offset where the migration stream will start</li>
</ul>
<dl> 
<dt><b>Object MigrationExecCommand (Since: 8.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>args</b> (<b>[</b><b>string</b><b>]</b>) -- command (list head) and arguments to execute.</dd>
</dl>
<dl> 
<dt><b>Object MigrationAddress (Since: 8.2)</b></dt> 
<dd>Migration endpoint configuration.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>transport</b> (<b>MigrationAddressType</b>) -- The migration stream transport mechanism</li> <li>When <b>transport</b> is <b>socket</b>: The members of <b>SocketAddress</b>.</li> <li>When <b>transport</b> is <b>exec</b>: The members of <b>MigrationExecCommand</b>.</li> <li>When <b>transport</b> is <b>rdma</b>: The members of <b>InetSocketAddress</b>.</li> <li>When <b>transport</b> is <b>file</b>: The members of <b>FileMigrationArgs</b>.</li>
</ul>
<dl> 
<dt><b>Enum MigrationChannelType (Since: 8.1)</b></dt> 
<dd>The migration channel-type request options.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>main</b> -- Main outbound migration channel.</li> <li><b>cpr</b> -- Checkpoint and restart state channel.</li>
</ul>
<dl> 
<dt><b>Object MigrationChannel (Since: 8.1)</b></dt> 
<dd>Migration stream channel parameters.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>channel-type</b> (<b>MigrationChannelType</b>) -- Channel type for transferring packet information.</li> <li><b>addr</b> (<b>MigrationAddress</b>) -- Migration endpoint configuration on destination interface.</li>
</ul>
<dl> 
<dt><b>Command migrate (Since: 0.14)</b></dt> 
<dd>Migrates the current running guest to another Virtual Machine.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>uri</b> (<b>string</b>, <i>optional</i>) -- the Uniform Resource Identifier of the destination VM</li> <li><b>channels</b> (<b>[</b><b>MigrationChannel</b><b>]</b>, <i>optional</i>) -- list of migration stream channels with each stream in the list connected to a destination interface endpoint.</li> <li><b>resume</b> (<b>boolean</b>, <i>optional</i>) -- when set, use the new uri/channels specified to resume paused postcopy migration. This flag should only be used if the previous postcopy migration was interrupted. The command will fail unless migration is in &quot;postcopy-paused&quot; state. (default: false, since 3.0)</li>
</ul>
 <dl> 
<dt>Notes</dt> 

</dl> <dl> 
<dt>1.</dt> 
<dd>The <b>query-migrate</b> command should be used to check migration's progress and final result (this information is provided by the 'status' member).</dd> 
<dt>2.</dt> 
<dd>The uri argument should have the Uniform Resource Identifier of default destination VM. This connection will be bound to default network.</dd> 
<dt>3.</dt> 
<dd>For now, number of migration streams is restricted to one, i.e. number of items in 'channels' list is just 1.</dd> 
<dt>4.</dt> 
<dd>The 'uri' and 'channels' arguments are mutually exclusive; exactly one of the two should be present.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate&quot;, &quot;arguments&quot;: { &quot;uri&quot;: &quot;tcp:0:4446&quot; } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;socket&quot;,
                                   &quot;type&quot;: &quot;inet&quot;,
                                   &quot;host&quot;: &quot;10.12.34.9&quot;,
                                   &quot;port&quot;: &quot;1050&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;exec&quot;,
                                   &quot;args&quot;: [ &quot;/bin/nc&quot;, &quot;-p&quot;, &quot;6000&quot;,
                                             &quot;/some/sock&quot; ] } } ] } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;rdma&quot;,
                                   &quot;host&quot;: &quot;10.12.34.9&quot;,
                                   &quot;port&quot;: &quot;1050&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;file&quot;,
                                   &quot;filename&quot;: &quot;/tmp/migfile&quot;,
                                   &quot;offset&quot;: &quot;0x1000&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command migrate-incoming (Since: 2.3)</b></dt> 
<dd>Start an incoming migration. QEMU must have been started with -incoming defer.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>uri</b> (<b>string</b>, <i>optional</i>) -- The Uniform Resource Identifier identifying the source or address to listen on</li> <li><b>channels</b> (<b>[</b><b>MigrationChannel</b><b>]</b>, <i>optional</i>) -- list of migration stream channels with each stream in the list connected to a destination interface endpoint.</li> <li><b>exit-on-error</b> (<b>boolean</b>, <i>optional</i>) -- Exit on incoming migration failure. Default true. When set to false, the failure triggers a <b>MIGRATION</b> event, and error details could be retrieved with <b>query-migrate</b>. (since 9.1)</li>
</ul>
 <dl> 
<dt>Notes</dt> 

</dl> <dl> 
<dt>1.</dt> 
<dd>It's a bad idea to use a string for the uri, but it needs to stay compatible with -incoming and the format of the uri is already exposed above libvirt.</dd> 
<dt>2.</dt> 
<dd>QEMU must be started with -incoming defer to allow <b>migrate-incoming</b> to be used.</dd> 
<dt>3.</dt> 
<dd>The uri format is the same as for -incoming</dd> 
<dt>4.</dt> 
<dd>For now, number of migration streams is restricted to one, i.e. number of items in 'channels' list is just 1.</dd> 
<dt>5.</dt> 
<dd>The 'uri' and 'channels' arguments are mutually exclusive; exactly one of the two should be present.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-incoming&quot;,
     &quot;arguments&quot;: { &quot;uri&quot;: &quot;tcp:0:4446&quot; } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate-incoming&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;socket&quot;,
                                   &quot;type&quot;: &quot;inet&quot;,
                                   &quot;host&quot;: &quot;10.12.34.9&quot;,
                                   &quot;port&quot;: &quot;1050&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate-incoming&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;exec&quot;,
                                   &quot;args&quot;: [ &quot;/bin/nc&quot;, &quot;-p&quot;, &quot;6000&quot;,
                                             &quot;/some/sock&quot; ] } } ] } }
&lt;- { &quot;return&quot;: {} }
-&gt; { &quot;execute&quot;: &quot;migrate-incoming&quot;,
     &quot;arguments&quot;: {
         &quot;channels&quot;: [ { &quot;channel-type&quot;: &quot;main&quot;,
                         &quot;addr&quot;: { &quot;transport&quot;: &quot;rdma&quot;,
                                   &quot;host&quot;: &quot;10.12.34.9&quot;,
                                   &quot;port&quot;: &quot;1050&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command xen-save-devices-state (Since: 1.1)</b></dt> 
<dd>Save the state of all devices to file. The RAM and the block devices of the VM are not saved by this command.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>) -- the file to save the state of the devices to as binary data. See <b>xen-save-devices-state</b>.txt for a description of the binary format.</li> <li><b>live</b> (<b>boolean</b>, <i>optional</i>) -- Optional argument to ask QEMU to treat this command as part of a live migration. Default to true. (since 2.11)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-save-devices-state&quot;,
     &quot;arguments&quot;: { &quot;filename&quot;: &quot;/tmp/save&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command xen-set-global-dirty-log (Since: 1.3)</b></dt> 
<dd>Enable or disable the global dirty log mode.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>enable</b> (<b>boolean</b>) -- true to enable, false to disable.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-set-global-dirty-log&quot;,
     &quot;arguments&quot;: { &quot;enable&quot;: true } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command xen-load-devices-state (Since: 2.7)</b></dt> 
<dd>Load the state of all devices from file. The RAM and the block devices of the VM are not loaded by this command.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>filename</b> (<b>string</b>) -- the file to load the state of the devices from as binary data. See <b>xen-save-devices-state</b>.txt for a description of the binary format.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-load-devices-state&quot;,
     &quot;arguments&quot;: { &quot;filename&quot;: &quot;/tmp/resume&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command xen-set-replication (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Enable or disable replication.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>enable</b> (<b>boolean</b>) -- true to enable, false to disable.</li> <li><b>primary</b> (<b>boolean</b>) -- true for primary or false for secondary.</li> <li><b>failover</b> (<b>boolean</b>, <i>optional</i>) -- true to do failover, false to stop. Cannot be specified if 'enable' is true. Default value is false.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-set-replication&quot;,
     &quot;arguments&quot;: {&quot;enable&quot;: true, &quot;primary&quot;: false} }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object ReplicationStatus (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>The result format for <b>query-xen-replication-status</b>.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>error</b> (<b>boolean</b>) -- true if an error happened, false if replication is normal.</li> <li><b>desc</b> (<b>string</b>, <i>optional</i>) -- the human readable error description string, when <b>error</b> is 'true'.</li>
</ul>
<dl> 
<dt><b>Command query-xen-replication-status (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Query replication status while the vm is running.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>ReplicationStatus</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-xen-replication-status&quot; }
&lt;- { &quot;return&quot;: { &quot;error&quot;: false } }
</pre>
<dl> 
<dt><b>Command xen-colo-do-checkpoint (Since: 2.9)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Xen uses this command to notify replication to trigger a checkpoint.</p> </dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-colo-do-checkpoint&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object COLOStatus (Since: 3.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>The result format for <b>query-colo-status</b>.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>COLOMode</b>) -- COLO running mode. If COLO is running, this field will return 'primary' or 'secondary'.</li> <li><b>last-mode</b> (<b>COLOMode</b>) -- COLO last running mode. If COLO is running, this field will return same like mode field, after failover we can use this field to get last colo mode. (since 4.0)</li> <li><b>reason</b> (<b>COLOExitReason</b>) -- describes the reason for the COLO exit.</li>
</ul>
<dl> 
<dt><b>Command query-colo-status (Since: 3.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_REPLICATION</b> <p>Query COLO status while the vm is running.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>COLOStatus</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-colo-status&quot; }
&lt;- { &quot;return&quot;: { &quot;mode&quot;: &quot;primary&quot;, &quot;last-mode&quot;: &quot;none&quot;, &quot;reason&quot;: &quot;request&quot; } }
</pre>
<dl> 
<dt><b>Command migrate-recover (Since: 3.0)</b></dt> 
<dd>Provide a recovery migration stream URI.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>uri</b> (<b>string</b>) -- the URI to be used for the recovery of migration stream.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-recover&quot;,
     &quot;arguments&quot;: { &quot;uri&quot;: &quot;tcp:192.168.1.200:12345&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command migrate-pause (Since: 3.0)</b></dt> 
<dd>Pause a migration. Currently it only supports postcopy.</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;migrate-pause&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event UNPLUG_PRIMARY (Since: 4.2)</b></dt> 
<dd>Emitted from source side of a migration when migration state is WAIT_UNPLUG. Device was unplugged by guest operating system. Device resources in QEMU are kept on standby to be able to re-plug it in case of migration failure.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>device-id</b> (<b>string</b>) -- QEMU device id of the unplugged device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;UNPLUG_PRIMARY&quot;,
     &quot;data&quot;: { &quot;device-id&quot;: &quot;hostdev0&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Object DirtyRateVcpu (Since: 6.2)</b></dt> 
<dd>Dirty rate of vcpu.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>int</b>) -- vcpu index.</li> <li><b>dirty-rate</b> (<b>int</b>) -- dirty rate.</li>
</ul>
<dl> 
<dt><b>Enum DirtyRateStatus (Since: 5.2)</b></dt> 
<dd>Dirty page rate measurement status.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unstarted</b> -- measuring thread has not been started yet</li> <li><b>measuring</b> -- measuring thread is running</li> <li><b>measured</b> -- dirty page rate is measured and the results are available</li>
</ul>
<dl> 
<dt><b>Enum DirtyRateMeasureMode (Since: 6.2)</b></dt> 
<dd>Method used to measure dirty page rate. Differences between available methods are explained in <b>calc-dirty-rate</b>.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>page-sampling</b> -- use page sampling</li> <li><b>dirty-ring</b> -- use dirty ring</li> <li><b>dirty-bitmap</b> -- use dirty bitmap</li>
</ul>
<dl> 
<dt><b>Enum TimeUnit (Since: 8.2)</b></dt> 
<dd>Specifies unit in which time-related value is specified.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>second</b> -- value is in seconds</li> <li><b>millisecond</b> -- value is in milliseconds</li>
</ul>
<dl> 
<dt><b>Object DirtyRateInfo (Since: 5.2)</b></dt> 
<dd>Information about measured dirty page rate.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dirty-rate</b> (<b>int</b>, <i>optional</i>) -- an estimate of the dirty page rate of the VM in units of MiB/s. Value is present only when <b>status</b> is 'measured'.</li> <li><b>status</b> (<b>DirtyRateStatus</b>) -- current status of dirty page rate measurements</li> <li><b>start-time</b> (<b>int</b>) -- start time in units of second for calculation</li> <li><b>calc-time</b> (<b>int</b>) -- time period for which dirty page rate was measured, expressed and rounded down to <b>calc-time-unit</b>.</li> <li><b>calc-time-unit</b> (<b>TimeUnit</b>) -- time unit of <b>calc-time</b> (Since 8.2)</li> <li><b>sample-pages</b> (<b>int</b>) -- number of sampled pages per GiB of guest memory. Valid only in page-sampling mode (Since 6.1)</li> <li><b>mode</b> (<b>DirtyRateMeasureMode</b>) -- mode that was used to measure dirty page rate (Since 6.2)</li> <li><b>vcpu-dirty-rate</b> (<b>[</b><b>DirtyRateVcpu</b><b>]</b>, <i>optional</i>) -- dirty rate for each vCPU if dirty-ring mode was specified (Since 6.2)</li>
</ul>
<dl> 
<dt><b>Command calc-dirty-rate (Since: 5.2)</b></dt> 
<dd>Start measuring dirty page rate of the VM. Results can be retrieved with <b>query-dirty-rate</b> after measurements are completed. <p>Dirty page rate is the number of pages changed in a given time period expressed in MiB/s. The following methods of calculation are available:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>In page sampling mode, a random subset of pages are selected and hashed twice: once at the beginning of measurement time period, and once again at the end. If two hashes for some page are different, the page is counted as changed. Since this method relies on sampling and hashing, calculated dirty page rate is only an estimate of its true value. Increasing <b>sample-pages</b> improves estimation quality at the cost of higher computational overhead.</dd> 
<dt>2.</dt> 
<dd>Dirty bitmap mode captures writes to memory (for example by temporarily revoking write access to all pages) and counting page faults. Information about modified pages is collected into a bitmap, where each bit corresponds to one guest page. This mode requires that KVM accelerator property &quot;dirty-ring-size&quot; is <i>not</i> set.</dd> 
<dt>3.</dt> 
<dd>Dirty ring mode is similar to dirty bitmap mode, but the information about modified pages is collected into ring buffer. This mode tracks page modification per each vCPU separately. It requires that KVM accelerator property &quot;dirty-ring-size&quot; is set.</dd>
</dl>

<dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>calc-time</b> (<b>int</b>) -- time period for which dirty page rate is calculated. By default it is specified in seconds, but the unit can be set explicitly with <b>calc-time-unit</b>. Note that larger <b>calc-time</b> values will typically result in smaller dirty page rates because page dirtying is a one-time event. Once some page is counted as dirty during <b>calc-time</b> period, further writes to this page will not increase dirty page rate anymore.</li> <li><b>calc-time-unit</b> (<b>TimeUnit</b>, <i>optional</i>) -- time unit in which <b>calc-time</b> is specified. By default it is seconds. (Since 8.2)</li> <li><b>sample-pages</b> (<b>int</b>, <i>optional</i>) -- number of sampled pages per each GiB of guest memory. Default value is 512. For 4KiB guest pages this corresponds to sampling ratio of 0.2%. This argument is used only in page sampling mode. (Since 6.1)</li> <li><b>mode</b> (<b>DirtyRateMeasureMode</b>, <i>optional</i>) -- mechanism for tracking dirty pages. Default value is 'page-sampling'. Others are 'dirty-bitmap' and 'dirty-ring'. (Since 6.1)</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; {&quot;execute&quot;: &quot;calc-dirty-rate&quot;, &quot;arguments&quot;: {&quot;calc-time&quot;: 1,
                                                &quot;sample-pages&quot;: 512} }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Measure dirty rate using dirty bitmap for 500 milliseconds:</p> </dd>
</dl> 
<pre>-&gt; {&quot;execute&quot;: &quot;calc-dirty-rate&quot;, &quot;arguments&quot;: {&quot;calc-time&quot;: 500,
    &quot;calc-time-unit&quot;: &quot;millisecond&quot;, &quot;mode&quot;: &quot;dirty-bitmap&quot;} }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command query-dirty-rate (Since: 5.2)</b></dt> 
<dd>Query results of the most recent invocation of <b>calc-dirty-rate</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>calc-time-unit</b> (<b>TimeUnit</b>, <i>optional</i>) -- time unit in which to report calculation time. By default it is reported in seconds. (Since 8.2)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>DirtyRateInfo</b></dd>
</dl>
 <dl> 
<dt>Example: Measurement is in progress</dt> 

</dl> 
<pre> &lt;- {&quot;status&quot;: &quot;measuring&quot;, &quot;sample-pages&quot;: 512,
     &quot;mode&quot;: &quot;page-sampling&quot;, &quot;start-time&quot;: 1693900454, &quot;calc-time&quot;: 10,
     &quot;calc-time-unit&quot;: &quot;second&quot;}
</pre>
 <dl> 
<dt>Example: Measurement has been completed</dt> 

</dl> 
<pre> &lt;- {&quot;status&quot;: &quot;measured&quot;, &quot;sample-pages&quot;: 512, &quot;dirty-rate&quot;: 108,
     &quot;mode&quot;: &quot;page-sampling&quot;, &quot;start-time&quot;: 1693900454, &quot;calc-time&quot;: 10,
     &quot;calc-time-unit&quot;: &quot;second&quot;}
</pre>
<dl> 
<dt><b>Object DirtyLimitInfo (Since: 7.1)</b></dt> 
<dd>Dirty page rate limit information of a virtual CPU.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpu-index</b> (<b>int</b>) -- index of a virtual CPU.</li> <li><b>limit-rate</b> (<b>int</b>) -- upper limit of dirty page rate (MB/s) for a virtual CPU, 0 means unlimited.</li> <li><b>current-rate</b> (<b>int</b>) -- current dirty page rate (MB/s) for a virtual CPU.</li>
</ul>
<dl> 
<dt><b>Command set-vcpu-dirty-limit (Since: 7.1)</b></dt> 
<dd>Set the upper limit of dirty page rate for virtual CPUs. <p>Requires KVM with accelerator property &quot;dirty-ring-size&quot; set. A virtual CPU's dirty page rate is a measure of its memory load. To observe dirty page rates, use <b>calc-dirty-rate</b>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>cpu-index</b> (<b>int</b>, <i>optional</i>) -- index of a virtual CPU, default is all.</li> <li><b>dirty-rate</b> (<b>int</b>) -- upper limit of dirty page rate (MB/s) for virtual CPUs.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; {&quot;execute&quot;: &quot;set-vcpu-dirty-limit&quot;}
    &quot;arguments&quot;: { &quot;dirty-rate&quot;: 200,
                   &quot;cpu-index&quot;: 1 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command cancel-vcpu-dirty-limit (Since: 7.1)</b></dt> 
<dd>Cancel the upper limit of dirty page rate for virtual CPUs. <p>Cancel the dirty page limit for the vCPU which has been set with <b>set-vcpu-dirty-limit</b> command. Note that this command requires support from dirty ring, same as the <b>set-vcpu-dirty-limit</b>.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>cpu-index</b> (<b>int</b>, <i>optional</i>) -- index of a virtual CPU, default is all.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; {&quot;execute&quot;: &quot;cancel-vcpu-dirty-limit&quot;},
    &quot;arguments&quot;: { &quot;cpu-index&quot;: 1 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command query-vcpu-dirty-limit (Since: 7.1)</b></dt> 
<dd>Return information about virtual CPU dirty page rate limits, if any.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>DirtyLimitInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; {&quot;execute&quot;: &quot;query-vcpu-dirty-limit&quot;}
&lt;- {&quot;return&quot;: [
       { &quot;limit-rate&quot;: 60, &quot;current-rate&quot;: 3, &quot;cpu-index&quot;: 0},
       { &quot;limit-rate&quot;: 60, &quot;current-rate&quot;: 3, &quot;cpu-index&quot;: 1}]}
</pre>
<dl> 
<dt><b>Command snapshot-save (Since: 6.0)</b></dt> 
<dd>Save a VM snapshot</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- identifier for the newly created job</li> <li><b>tag</b> (<b>string</b>) -- name of the snapshot to create</li> <li><b>vmstate</b> (<b>string</b>) -- block device node name to save vmstate to</li> <li><b>devices</b> (<b>[</b><b>string</b><b>]</b>) -- list of block device node names to save a snapshot to</li>
</ul>
<p>Applications should not assume that the snapshot save is complete when this command returns. The job commands / events must be used to determine completion and to fetch details of any errors that arise.</p>
<p>Note that execution of the guest CPUs may be stopped during the time it takes to save the snapshot. A future version of QEMU may ensure CPUs are executing continuously.</p>
<p>It is strongly recommended that <b>devices</b> contain all writable block device nodes if a consistent snapshot is required.</p>
<p>If <b>tag</b> already exists, an error will be reported</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;snapshot-save&quot;,
     &quot;arguments&quot;: {
        &quot;job-id&quot;: &quot;snapsave0&quot;,
        &quot;tag&quot;: &quot;my-snap&quot;,
        &quot;vmstate&quot;: &quot;disk0&quot;,
        &quot;devices&quot;: [&quot;disk0&quot;, &quot;disk1&quot;]
     }
   }
&lt;- { &quot;return&quot;: { } }
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432121972, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;created&quot;, &quot;id&quot;: &quot;snapsave0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432122172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;running&quot;, &quot;id&quot;: &quot;snapsave0&quot;}}
&lt;- {&quot;event&quot;: &quot;STOP&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432122372, &quot;microseconds&quot;: 744001} }
&lt;- {&quot;event&quot;: &quot;RESUME&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432122572, &quot;microseconds&quot;: 744001} }
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432122772, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;waiting&quot;, &quot;id&quot;: &quot;snapsave0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432122972, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;pending&quot;, &quot;id&quot;: &quot;snapsave0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1432123172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;concluded&quot;, &quot;id&quot;: &quot;snapsave0&quot;}}
-&gt; {&quot;execute&quot;: &quot;query-jobs&quot;}
&lt;- {&quot;return&quot;: [{&quot;current-progress&quot;: 1,
                &quot;status&quot;: &quot;concluded&quot;,
                &quot;total-progress&quot;: 1,
                &quot;type&quot;: &quot;snapshot-save&quot;,
                &quot;id&quot;: &quot;snapsave0&quot;}]}
</pre>
<dl> 
<dt><b>Command snapshot-load (Since: 6.0)</b></dt> 
<dd>Load a VM snapshot</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- identifier for the newly created job</li> <li><b>tag</b> (<b>string</b>) -- name of the snapshot to load.</li> <li><b>vmstate</b> (<b>string</b>) -- block device node name to load vmstate from</li> <li><b>devices</b> (<b>[</b><b>string</b><b>]</b>) -- list of block device node names to load a snapshot from</li>
</ul>
<p>Applications should not assume that the snapshot load is complete when this command returns. The job commands / events must be used to determine completion and to fetch details of any errors that arise.</p>
<p>Note that execution of the guest CPUs will be stopped during the time it takes to load the snapshot.</p>
<p>It is strongly recommended that <b>devices</b> contain all writable block device nodes that can have changed since the original <b>snapshot-save</b> command execution.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;snapshot-load&quot;,
     &quot;arguments&quot;: {
        &quot;job-id&quot;: &quot;snapload0&quot;,
        &quot;tag&quot;: &quot;my-snap&quot;,
        &quot;vmstate&quot;: &quot;disk0&quot;,
        &quot;devices&quot;: [&quot;disk0&quot;, &quot;disk1&quot;]
     }
   }
&lt;- { &quot;return&quot;: { } }
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472124172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;created&quot;, &quot;id&quot;: &quot;snapload0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472125172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;running&quot;, &quot;id&quot;: &quot;snapload0&quot;}}
&lt;- {&quot;event&quot;: &quot;STOP&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472125472, &quot;microseconds&quot;: 744001} }
&lt;- {&quot;event&quot;: &quot;RESUME&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472125872, &quot;microseconds&quot;: 744001} }
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472126172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;waiting&quot;, &quot;id&quot;: &quot;snapload0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472127172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;pending&quot;, &quot;id&quot;: &quot;snapload0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1472128172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;concluded&quot;, &quot;id&quot;: &quot;snapload0&quot;}}
-&gt; {&quot;execute&quot;: &quot;query-jobs&quot;}
&lt;- {&quot;return&quot;: [{&quot;current-progress&quot;: 1,
                &quot;status&quot;: &quot;concluded&quot;,
                &quot;total-progress&quot;: 1,
                &quot;type&quot;: &quot;snapshot-load&quot;,
                &quot;id&quot;: &quot;snapload0&quot;}]}
</pre>
<dl> 
<dt><b>Command snapshot-delete (Since: 6.0)</b></dt> 
<dd>Delete a VM snapshot</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>job-id</b> (<b>string</b>) -- identifier for the newly created job</li> <li><b>tag</b> (<b>string</b>) -- name of the snapshot to delete.</li> <li><b>devices</b> (<b>[</b><b>string</b><b>]</b>) -- list of block device node names to delete a snapshot from</li>
</ul>
<p>Applications should not assume that the snapshot delete is complete when this command returns. The job commands / events must be used to determine completion and to fetch details of any errors that arise.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;snapshot-delete&quot;,
     &quot;arguments&quot;: {
        &quot;job-id&quot;: &quot;snapdelete0&quot;,
        &quot;tag&quot;: &quot;my-snap&quot;,
        &quot;devices&quot;: [&quot;disk0&quot;, &quot;disk1&quot;]
     }
   }
&lt;- { &quot;return&quot;: { } }
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1442124172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;created&quot;, &quot;id&quot;: &quot;snapdelete0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1442125172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;running&quot;, &quot;id&quot;: &quot;snapdelete0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1442126172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;waiting&quot;, &quot;id&quot;: &quot;snapdelete0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1442127172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;pending&quot;, &quot;id&quot;: &quot;snapdelete0&quot;}}
&lt;- {&quot;event&quot;: &quot;JOB_STATUS_CHANGE&quot;,
    &quot;timestamp&quot;: {&quot;seconds&quot;: 1442128172, &quot;microseconds&quot;: 744001},
    &quot;data&quot;: {&quot;status&quot;: &quot;concluded&quot;, &quot;id&quot;: &quot;snapdelete0&quot;}}
-&gt; {&quot;execute&quot;: &quot;query-jobs&quot;}
&lt;- {&quot;return&quot;: [{&quot;current-progress&quot;: 1,
                &quot;status&quot;: &quot;concluded&quot;,
                &quot;total-progress&quot;: 1,
                &quot;type&quot;: &quot;snapshot-delete&quot;,
                &quot;id&quot;: &quot;snapdelete0&quot;}]}
</pre>
<h2>TRANSACTIONS</h2> <dl> 
<dt><b>Object Abort (Since: 1.6)</b></dt> 
<dd>This action can be used to test transaction failure.</dd>
</dl><dl> 
<dt><b>Enum ActionCompletionMode (Since: 2.5)</b></dt> 
<dd>An enumeration of transactional completion modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>individual</b> -- Do not attempt to cancel any other Actions if any Actions fail after the Transaction request succeeds. All Actions that can complete successfully will do so without waiting on others. This is the default.</li> <li><b>grouped</b> -- If any Action fails after the Transaction succeeds, cancel all Actions. Actions do not complete until all Actions are ready to complete. May be rejected by Actions that do not support this completion mode.</li>
</ul>
<dl> 
<dt><b>Enum TransactionActionKind (Since: 1.1)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>abort</b> -- Since 1.6</li> <li><b>block-dirty-bitmap-add</b> -- Since 2.5</li> <li><b>block-dirty-bitmap-remove</b> -- Since 4.2</li> <li><b>block-dirty-bitmap-clear</b> -- Since 2.5</li> <li><b>block-dirty-bitmap-enable</b> -- Since 4.0</li> <li><b>block-dirty-bitmap-disable</b> -- Since 4.0</li> <li><b>block-dirty-bitmap-merge</b> -- Since 4.0</li> <li><b>blockdev-backup</b> -- Since 2.3</li> <li><b>blockdev-snapshot</b> -- Since 2.5</li> <li><b>blockdev-snapshot-internal-sync</b> -- Since 1.7</li> <li><b>blockdev-snapshot-sync</b> -- since 1.1</li> <li><b>drive-backup</b> -- Since 1.6</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>drive-backup</b> is deprecated. Use member <b>blockdev-backup</b> instead.</dd>
</dl>
<dl> 
<dt><b>Object AbortWrapper (Since: 1.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>Abort</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockDirtyBitmapAddWrapper (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockDirtyBitmapAdd</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockDirtyBitmapWrapper (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockDirtyBitmap</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockDirtyBitmapMergeWrapper (Since: 4.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockDirtyBitmapMerge</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevBackupWrapper (Since: 2.3)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevBackup</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevSnapshotWrapper (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevSnapshot</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevSnapshotInternalWrapper (Since: 1.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevSnapshotInternal</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object BlockdevSnapshotSyncWrapper (Since: 1.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>BlockdevSnapshotSync</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object DriveBackupWrapper (Since: 1.6)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>DriveBackup</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object TransactionAction (Since: 1.1)</b></dt> 
<dd>A discriminated record of operations that can be performed with <b>transaction</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>TransactionActionKind</b>) -- the operation to be performed</li> <li>When <b>type</b> is <b>abort</b>: The members of <b>AbortWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-add</b>: The members of <b>BlockDirtyBitmapAddWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-remove</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-clear</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-enable</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-disable</b>: The members of <b>BlockDirtyBitmapWrapper</b>.</li> <li>When <b>type</b> is <b>block-dirty-bitmap-merge</b>: The members of <b>BlockDirtyBitmapMergeWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-backup</b>: The members of <b>BlockdevBackupWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-snapshot</b>: The members of <b>BlockdevSnapshotWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-snapshot-internal-sync</b>: The members of <b>BlockdevSnapshotInternalWrapper</b>.</li> <li>When <b>type</b> is <b>blockdev-snapshot-sync</b>: The members of <b>BlockdevSnapshotSyncWrapper</b>.</li> <li>When <b>type</b> is <b>drive-backup</b>: The members of <b>DriveBackupWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object TransactionProperties (Since: 2.5)</b></dt> 
<dd>Optional arguments to modify the behavior of a Transaction.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>completion-mode</b> (<b>ActionCompletionMode</b>, <i>optional</i>) -- Controls how jobs launched asynchronously by Actions will complete or fail as a group. See <b>ActionCompletionMode</b> for details.</dd>
</dl>
<dl> 
<dt><b>Command transaction (Since: 1.1)</b></dt> 
<dd>Executes a number of transactionable QMP commands atomically. If any operation fails, then the entire set of actions will be abandoned and the appropriate error returned. <p>For external snapshots, the dictionary contains the device, the file to use for the new snapshot, and the format. The default format, if not specified, is qcow2.</p> <p>Each new snapshot defaults to being created by QEMU (wiping any contents if the file already exists), but it is also possible to reuse an externally-created file. In the latter case, you should ensure that the new image file has the same contents as the current one; QEMU cannot perform any meaningful check. Typically this is achieved by using the current image file as the backing file for the new image.</p> <p>On failure, the original disks pre-snapshot attempt will be used.</p> <p>For internal snapshots, the dictionary contains the device and the snapshot's name. If an internal snapshot matching name already exists, the request will be rejected. Only some image formats support it, for example, qcow2, and rbd,</p> <p>On failure, QEMU will try delete the newly created internal snapshot in the transaction. When an I/O error occurs during deletion, the user needs to fix it later with qemu-img or other command.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>actions</b> (<b>[</b><b>TransactionAction</b><b>]</b>) -- List of <b>TransactionAction</b>; information needed for the respective operations.</li> <li><b>properties</b> (<b>TransactionProperties</b>, <i>optional</i>) -- structure of additional options to control the execution of the transaction. See <b>TransactionProperties</b> for additional detail.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Any errors from commands in the transaction</dd>
</dl>

<p><b>Note:</b></p> <p>The transaction aborts on the first failure. Therefore, there will be information on only one failed operation returned in an error condition, and subsequent actions will not have been attempted.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;transaction&quot;,
     &quot;arguments&quot;: { &quot;actions&quot;: [
         { &quot;type&quot;: &quot;blockdev-snapshot-sync&quot;, &quot;data&quot; : { &quot;device&quot;: &quot;ide-hd0&quot;,
                                     &quot;snapshot-file&quot;: &quot;/some/place/my-image&quot;,
                                     &quot;format&quot;: &quot;qcow2&quot; } },
         { &quot;type&quot;: &quot;blockdev-snapshot-sync&quot;, &quot;data&quot; : { &quot;node-name&quot;: &quot;myfile&quot;,
                                     &quot;snapshot-file&quot;: &quot;/some/place/my-image2&quot;,
                                     &quot;snapshot-node-name&quot;: &quot;node3432&quot;,
                                     &quot;mode&quot;: &quot;existing&quot;,
                                     &quot;format&quot;: &quot;qcow2&quot; } },
         { &quot;type&quot;: &quot;blockdev-snapshot-sync&quot;, &quot;data&quot; : { &quot;device&quot;: &quot;ide-hd1&quot;,
                                     &quot;snapshot-file&quot;: &quot;/some/place/my-image2&quot;,
                                     &quot;mode&quot;: &quot;existing&quot;,
                                     &quot;format&quot;: &quot;qcow2&quot; } },
         { &quot;type&quot;: &quot;blockdev-snapshot-internal-sync&quot;, &quot;data&quot; : {
                                     &quot;device&quot;: &quot;ide-hd2&quot;,
                                     &quot;name&quot;: &quot;snapshot0&quot; } } ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>TRACING</h2> <dl> 
<dt><b>Enum TraceEventState (Since: 2.2)</b></dt> 
<dd>State of a tracing event.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unavailable</b> -- The event is statically disabled.</li> <li><b>disabled</b> -- The event is dynamically disabled.</li> <li><b>enabled</b> -- The event is dynamically enabled.</li>
</ul>
<dl> 
<dt><b>Object TraceEventInfo (Since: 2.2)</b></dt> 
<dd>Information of a tracing event.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Event name.</li> <li><b>state</b> (<b>TraceEventState</b>) -- Tracing state.</li>
</ul>
<dl> 
<dt><b>Command trace-event-get-state (Since: 2.2)</b></dt> 
<dd>Query the state of events.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- Event name pattern (case-sensitive glob).</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>TraceEventInfo</b><b>]</b> -- a list of info for the matching events</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;trace-event-get-state&quot;,
     &quot;arguments&quot;: { &quot;name&quot;: &quot;qemu_memalign&quot; } }
&lt;- { &quot;return&quot;: [ { &quot;name&quot;: &quot;qemu_memalign&quot;, &quot;state&quot;: &quot;disabled&quot;, &quot;vcpu&quot;: false } ] }
</pre>
<dl> 
<dt><b>Command trace-event-set-state (Since: 2.2)</b></dt> 
<dd>Set the dynamic tracing state of events.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Event name pattern (case-sensitive glob).</li> <li><b>enable</b> (<b>boolean</b>) -- Whether to enable tracing.</li> <li><b>ignore-unavailable</b> (<b>boolean</b>, <i>optional</i>) -- Do not match unavailable events with <b>name</b>.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;trace-event-set-state&quot;,
     &quot;arguments&quot;: { &quot;name&quot;: &quot;qemu_memalign&quot;, &quot;enable&quot;: true } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>COMPATIBILITY POLICY</h2> <dl> 
<dt><b>Enum CompatPolicyInput (Since: 6.0)</b></dt> 
<dd>Policy for handling &quot;funny&quot; input.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>accept</b> -- Accept silently</li> <li><b>reject</b> -- Reject with an error</li> <li><b>crash</b> -- abort() the process</li>
</ul>
<dl> 
<dt><b>Enum CompatPolicyOutput (Since: 6.0)</b></dt> 
<dd>Policy for handling &quot;funny&quot; output.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>accept</b> -- Pass on unchanged</li> <li><b>hide</b> -- Filter out</li>
</ul>
<dl> 
<dt><b>Object CompatPolicy (Since: 6.0)</b></dt> 
<dd>Policy for handling deprecated management interfaces. <p>This is intended for testing users of the management interfaces.</p> <p>Limitation: covers only syntactic aspects of QMP, i.e. stuff tagged with feature 'deprecated' or 'unstable'. We may want to extend it to cover semantic aspects and CLI.</p> <p>Limitation: deprecated-output policy <b>hide</b> is not implemented for enumeration values. They behave the same as with policy <b>accept</b>.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>deprecated-input</b> (<b>CompatPolicyInput</b>, <i>optional</i>) -- how to handle deprecated input (default 'accept')</li> <li><b>deprecated-output</b> (<b>CompatPolicyOutput</b>, <i>optional</i>) -- how to handle deprecated output (default 'accept')</li> <li><b>unstable-input</b> (<b>CompatPolicyInput</b>, <i>optional</i>) -- how to handle unstable input (default 'accept') (since 6.2)</li> <li><b>unstable-output</b> (<b>CompatPolicyOutput</b>, <i>optional</i>) -- how to handle unstable output (default 'accept') (since 6.2)</li>
</ul>
<h2>QMP MONITOR CONTROL</h2> <dl> 
<dt><b>Command qmp_capabilities (Since: 0.13)</b></dt> 
<dd>Enable QMP capabilities.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>enable</b> (<b>[</b><b>QMPCapability</b><b>]</b>, <i>optional</i>) -- An optional list of <b>QMPCapability</b> values to enable. The client must not enable any capability that is not mentioned in the QMP greeting message. If the field is not provided, it means no QMP capabilities will be enabled. (since 2.12)</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;qmp_capabilities&quot;,
     &quot;arguments&quot;: { &quot;enable&quot;: [ &quot;oob&quot; ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<p><b>Note:</b></p> <p>This command is valid exactly when first connecting: it must be issued before any other command will be accepted, and will fail once the monitor is accepting other commands. (see QEMU Machine Protocol Specification &lt;&gt;)</p><p><b>Note:</b></p> <p>The QMP client needs to explicitly enable QMP capabilities, otherwise all the QMP capabilities will be turned off by default.</p><dl> 
<dt><b>Enum QMPCapability (Since: 2.12)</b></dt> 
<dd>Enumeration of capabilities to be advertised during initial client connection, used for agreeing on particular QMP extension behaviors.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>oob</b> -- QMP ability to support out-of-band requests. (Please refer to qmp-spec.rst for more information on OOB)</dd>
</dl>
<dl> 
<dt><b>Object VersionTriple (Since: 2.4)</b></dt> 
<dd>A three-part version number.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>major</b> (<b>int</b>) -- The major version number.</li> <li><b>minor</b> (<b>int</b>) -- The minor version number.</li> <li><b>micro</b> (<b>int</b>) -- The micro version number.</li>
</ul>
<dl> 
<dt><b>Object VersionInfo (Since: 0.14)</b></dt> 
<dd>A description of QEMU's version.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qemu</b> (<b>VersionTriple</b>) -- The version of QEMU. By current convention, a micro version of 50 signifies a development branch. A micro version greater than or equal to 90 signifies a release candidate for the next minor version. A micro version of less than 50 signifies a stable release.</li> <li><b>package</b> (<b>string</b>) -- QEMU will always set this field to an empty string. Downstream versions of QEMU should set this to a non-empty string. The exact format depends on the downstream however it highly recommended that a unique name is used.</li>
</ul>
<dl> 
<dt><b>Command query-version (Since: 0.14)</b></dt> 
<dd>Return the current version of QEMU.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>VersionInfo</b> -- An object describing the current version of QEMU.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-version&quot; }
&lt;- {
      &quot;return&quot;:{
         &quot;qemu&quot;:{
            &quot;major&quot;:0,
            &quot;minor&quot;:11,
            &quot;micro&quot;:5
         },
         &quot;package&quot;:&quot;&quot;
      }
   }
</pre>
<dl> 
<dt><b>Object CommandInfo (Since: 0.14)</b></dt> 
<dd>Information about a QMP command</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>) -- The command name</dd>
</dl>
<dl> 
<dt><b>Command query-commands (Since: 0.14)</b></dt> 
<dd>Return a list of supported QMP commands by this server</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>CommandInfo</b><b>]</b> -- A list of all supported commands</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-commands&quot; }
&lt;- {
     &quot;return&quot;:[
        {
           &quot;name&quot;:&quot;query-balloon&quot;
        },
        {
           &quot;name&quot;:&quot;system_powerdown&quot;
        },
        ...
     ]
   }
</pre>
<p>This example has been shortened as the real response is too long.</p><dl> 
<dt><b>Command quit (Since: 0.14)</b></dt> 
<dd>Request graceful QEMU process termination. <p>While every attempt is made to send the QMP response before terminating, this is not guaranteed. When using this interface, a premature EOF would not be unexpected.</p> </dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;quit&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum MonitorMode (Since: 5.0)</b></dt> 
<dd>An enumeration of monitor modes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>readline</b> -- HMP monitor (human-oriented command line interface)</li> <li><b>control</b> -- QMP monitor (JSON-based machine interface)</li>
</ul>
<dl> 
<dt><b>Object MonitorOptions (Since: 5.0)</b></dt> 
<dd>Options to be used for adding a new monitor.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- Name of the monitor</li> <li><b>mode</b> (<b>MonitorMode</b>, <i>optional</i>) -- Selects the monitor mode (default: readline in the system emulator, control in qemu-storage-daemon)</li> <li><b>pretty</b> (<b>boolean</b>, <i>optional</i>) -- Enables pretty printing (QMP only)</li> <li><b>chardev</b> (<b>string</b>) -- Name of a character device to expose the monitor on</li>
</ul>
<h2>QMP INTROSPECTION</h2> <dl> 
<dt><b>Command query-qmp-schema (Since: 2.5)</b></dt> 
<dd>Command <b>query-qmp-schema</b> exposes the QMP wire ABI as an array of <b>SchemaInfo</b>. This lets QMP clients figure out what commands and events are available in this QEMU, and their parameters and results. <p>However, the <b>SchemaInfo</b> can't reflect all the rules and restrictions that apply to QMP. It's interface introspection (figuring out what's there), not interface specification. The specification is in the QAPI schema.</p> <p>Furthermore, while we strive to keep the QMP wire format backwards-compatible across QEMU versions, the introspection output is not guaranteed to have the same stability. For example, one version of QEMU may list an object member as an optional non-variant, while another lists the same member only through the object's variants; or the type of a member may change from a generic string into a specific enum or from one specific type into an alternate that includes the original type alongside something else.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>SchemaInfo</b><b>]</b> -- <p>an array where each element describes an entity in the ABI: command, event, type, ...</p> <p>The order of the various elements is unspecified; however, all names are guaranteed to be unique (no name will be duplicated with different meta-types).</p>  </dd>
</dl>
<p><b>Note:</b></p> <p>The QAPI schema is also used to help define <i>internal</i> interfaces, by defining QAPI types. These are not part of the QMP wire ABI, and therefore not returned by this command.</p><dl> 
<dt><b>Enum SchemaMetaType (Since: 2.5)</b></dt> 
<dd>This is a <b>SchemaInfo</b>'s meta type, i.e. the kind of entity it describes.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>builtin</b> -- a predefined type such as 'int' or 'bool'.</li> <li><b>enum</b> -- an enumeration type</li> <li><b>array</b> -- an array type</li> <li><b>object</b> -- an object type (struct or union)</li> <li><b>alternate</b> -- an alternate type</li> <li><b>command</b> -- a QMP command</li> <li><b>event</b> -- a QMP event</li>
</ul>
<dl> 
<dt><b>Object SchemaInfo (Since: 2.5)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the entity's name, inherited from <b>base</b>. The <b>SchemaInfo</b> is always referenced by this name. Commands and events have the name defined in the QAPI schema. Unlike command and event names, type names are not part of the wire ABI. Consequently, type names are meaningless strings here, although they are still guaranteed unique regardless of <b>meta-type</b>.</li> <li><b>meta-type</b> (<b>SchemaMetaType</b>) -- the entity's meta type, inherited from <b>base</b>.</li> <li><b>features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- names of features associated with the entity, in no particular order. (since 4.1 for object types, 4.2 for commands, 5.0 for the rest)</li> <li>When <b>meta-type</b> is <b>builtin</b>: The members of <b>SchemaInfoBuiltin</b>.</li> <li>When <b>meta-type</b> is <b>enum</b>: The members of <b>SchemaInfoEnum</b>.</li> <li>When <b>meta-type</b> is <b>array</b>: The members of <b>SchemaInfoArray</b>.</li> <li>When <b>meta-type</b> is <b>object</b>: The members of <b>SchemaInfoObject</b>.</li> <li>When <b>meta-type</b> is <b>alternate</b>: The members of <b>SchemaInfoAlternate</b>.</li> <li>When <b>meta-type</b> is <b>command</b>: The members of <b>SchemaInfoCommand</b>.</li> <li>When <b>meta-type</b> is <b>event</b>: The members of <b>SchemaInfoEvent</b>.</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoBuiltin (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'builtin'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>json-type</b> (<b>JSONType</b>) -- the JSON type used for this type on the wire.</dd>
</dl>
<dl> 
<dt><b>Enum JSONType (Since: 2.5)</b></dt> 
<dd>The four primitive and two structured types according to RFC 8259 section 1, plus 'int' (split off 'number'), plus the obvious top type 'value'.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>string</b> -- JSON string</li> <li><b>number</b> -- JSON number</li> <li><b>int</b> -- JSON number that is an integer</li> <li><b>boolean</b> -- literal <b>false</b> or <b>true</b></li> <li><b>null</b> -- literal <b>null</b></li> <li><b>object</b> -- JSON object</li> <li><b>array</b> -- JSON array</li> <li><b>value</b> -- any JSON value</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoEnum (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'enum'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>members</b> (<b>[</b><b>SchemaInfoEnumMember</b><b>]</b>) -- the enum type's members, in no particular order. (since 6.2)</li> <li><b>values</b> (<b>[</b><b>string</b><b>]</b>) -- the enumeration type's member names, in no particular order. Redundant with <b>members</b>. Just for backward compatibility.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>values</b> is deprecated. Use <b>members</b> instead.</dd>
</dl>
<p>Values of this type are JSON string on the wire.</p><dl> 
<dt><b>Object SchemaInfoEnumMember (Since: 6.2)</b></dt> 
<dd>An object member.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the member's name, as defined in the QAPI schema.</li> <li><b>features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- names of features associated with the member, in no particular order.</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoArray (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'array'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>element-type</b> (<b>string</b>) -- the array type's element type.</dd>
</dl>
<p>Values of this type are JSON array on the wire.</p><dl> 
<dt><b>Object SchemaInfoObject (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'object'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>members</b> (<b>[</b><b>SchemaInfoObjectMember</b><b>]</b>) -- the object type's (non-variant) members, in no particular order.</li> <li><b>tag</b> (<b>string</b>, <i>optional</i>) -- the name of the member serving as type tag. An element of <b>members</b> with this name must exist.</li> <li><b>variants</b> (<b>[</b><b>SchemaInfoObjectVariant</b><b>]</b>, <i>optional</i>) -- variant members, i.e. additional members that depend on the type tag's value. Present exactly when <b>tag</b> is present. The variants are in no particular order, and may even differ from the order of the values of the enum type of the <b>tag</b>.</li>
</ul>
<p>Values of this type are JSON object on the wire.</p><dl> 
<dt><b>Object SchemaInfoObjectMember (Since: 2.5)</b></dt> 
<dd>An object member.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the member's name, as defined in the QAPI schema.</li> <li><b>type</b> (<b>string</b>) -- the name of the member's type.</li> <li><b>default</b> (<b>value</b>, <i>optional</i>) -- default when used as command parameter. If absent, the parameter is mandatory. If present, the value must be null. The parameter is optional, and behavior when it's missing is not specified here. Future extension: if present and non-null, the parameter is optional, and defaults to this value.</li> <li><b>features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- names of features associated with the member, in no particular order. (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoObjectVariant (Since: 2.5)</b></dt> 
<dd>The variant members for a value of the type tag.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>case</b> (<b>string</b>) -- a value of the type tag.</li> <li><b>type</b> (<b>string</b>) -- the name of the object type that provides the variant members when the type tag has value <b>case</b>.</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoAlternate (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'alternate'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>members</b> (<b>[</b><b>SchemaInfoAlternateMember</b><b>]</b>) -- the alternate type's members, in no particular order. The members' wire encoding is distinct, see How to use the QAPI code generator &lt;&gt; section Alternate types.</dd>
</dl>
<p>On the wire, this can be any of the members.</p><dl> 
<dt><b>Object SchemaInfoAlternateMember (Since: 2.5)</b></dt> 
<dd>An alternate member.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>type</b> (<b>string</b>) -- the name of the member's type.</dd>
</dl>
<dl> 
<dt><b>Object SchemaInfoCommand (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'command'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>arg-type</b> (<b>string</b>) -- the name of the object type that provides the command's parameters.</li> <li><b>ret-type</b> (<b>string</b>) -- the name of the command's result type.</li> <li><b>allow-oob</b> (<b>boolean</b>, <i>optional</i>) -- whether the command allows out-of-band execution, defaults to false (Since: 2.12)</li>
</ul>
<dl> 
<dt><b>Object SchemaInfoEvent (Since: 2.5)</b></dt> 
<dd>Additional <b>SchemaInfo</b> members for meta-type 'event'.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>arg-type</b> (<b>string</b>) -- the name of the object type that provides the event's parameters.</dd>
</dl>
<h2>QEMU OBJECT MODEL (QOM)</h2> <dl> 
<dt><b>Object ObjectPropertyInfo (Since: 1.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the property</li> <li><b>type</b> (<b>string</b>) -- <p>the type of the property. This will typically come in one of four forms:</p> </li>
</ul> <dl> 
<dt>1.</dt> 
<dd>A primitive type such as 'u8', 'u16', 'bool', 'str', or 'double'. These types are mapped to the appropriate JSON type.</dd> 
<dt>2.</dt> 
<dd>A child type in the form 'child&lt;subtype&gt;' where subtype is a qdev device type name. Child properties create the composition tree.</dd> 
<dt>3.</dt> 
<dd>A link type in the form 'link&lt;subtype&gt;' where subtype is a qdev device type name. Link properties form the device model graph.</dd>
</dl>

<ul> <li><b>description</b> (<b>string</b>, <i>optional</i>) -- if specified, the description of the property.</li> <li><b>default-value</b> (<b>value</b>, <i>optional</i>) -- the default value, if any (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object ObjectPropertyValue</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the property.</li> <li><b>type</b> (<b>string</b>) -- the type of the property, as described in <b>ObjectPropertyInfo</b>.</li> <li><b>value</b> (<b>value</b>, <i>optional</i>) -- the value of the property. Absent when the property cannot be read.</li>
</ul>
<p>Since 10.1</p><dl> 
<dt><b>Object ObjectPropertiesValues</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>properties</b> (<b>[</b><b>ObjectPropertyValue</b><b>]</b>) -- a list of properties.</dd>
</dl>
<p>Since 10.1</p><dl> 
<dt><b>Command qom-list (Since: 1.2)</b></dt> 
<dd>List properties of a object given a path in the object model.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- the path within the object model. See <b>qom-get</b> for a description of this parameter.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertyInfo</b><b>]</b> -- a list that describe the properties of the object.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;qom-list&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/chardevs&quot; } }
&lt;- { &quot;return&quot;: [ { &quot;name&quot;: &quot;type&quot;, &quot;type&quot;: &quot;string&quot; },
                 { &quot;name&quot;: &quot;parallel0&quot;, &quot;type&quot;: &quot;child&lt;chardev-vc&gt;&quot; },
                 { &quot;name&quot;: &quot;serial0&quot;, &quot;type&quot;: &quot;child&lt;chardev-vc&gt;&quot; },
                 { &quot;name&quot;: &quot;mon0&quot;, &quot;type&quot;: &quot;child&lt;chardev-stdio&gt;&quot; } ] }
</pre>
<dl> 
<dt><b>Command qom-get (Since: 1.2)</b></dt> 
<dd>Get a property value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- <p>The path within the object model. There are two forms of supported paths--absolute and partial paths.</p> <p>Absolute paths are derived from the root object and can follow child&lt;&gt; or link&lt;&gt; properties. Since they can follow link&lt;&gt; properties, they can be arbitrarily long. Absolute paths look like absolute filenames and are prefixed with a leading slash.</p> <p>Partial paths look like relative filenames. They do not begin with a prefix. The matching rules for partial paths are subtle but designed to make specifying objects easy. At each level of the composition tree, the partial path is matched as an absolute path. The first match is not returned. At least two matches are searched for. A successful result is only returned if only one match is found. If more than one match is found, a flag is return to indicate that the match was ambiguous.</p>  </li> <li><b>property</b> (<b>string</b>) -- The property name to read</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>value</b> -- The property value. The type depends on the property type. child&lt;&gt; and link&lt;&gt; properties are returned as #str pathnames. All integer property types (u8, u16, etc) are returned as #int.</dd>
</dl>
 <dl> 
<dt>Example: Use absolute path</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;qom-get&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/unattached/device[0]&quot;,
                     &quot;property&quot;: &quot;hotplugged&quot; } }
 &lt;- { &quot;return&quot;: false }
</pre>
 <dl> 
<dt>Example: Use partial path</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;qom-get&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;unattached/sysbus&quot;,
                     &quot;property&quot;: &quot;type&quot; } }
 &lt;- { &quot;return&quot;: &quot;System&quot; }
</pre>
<dl> 
<dt><b>Command qom-list-get</b></dt> 
<dd>List properties and their values for each object path in the input list.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>paths</b> (<b>[</b><b>string</b><b>]</b>) -- The absolute or partial path for each object, as described in <b>qom-get</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If any path is not valid or is ambiguous</dd>
</dl>

<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertiesValues</b><b>]</b> -- A list where each element is the result for the corresponding element of <b>paths</b>.</dd>
</dl>
<p>Since 10.1</p><dl> 
<dt><b>Command qom-set (Since: 1.2)</b></dt> 
<dd>Set a property value.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- see <b>qom-get</b> for a description of this parameter</li> <li><b>property</b> (<b>string</b>) -- the property name to set</li> <li><b>value</b> (<b>value</b>) -- a value who's type is appropriate for the property type. See <b>qom-get</b> for a description of type mapping.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;qom-set&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine&quot;,
                    &quot;property&quot;: &quot;graphics&quot;,
                    &quot;value&quot;: false } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object ObjectTypeInfo (Since: 1.1)</b></dt> 
<dd>This structure describes a search result from <b>qom-list-types</b></dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the type name found in the search</li> <li><b>abstract</b> (<b>boolean</b>, <i>optional</i>) -- the type is abstract and can't be directly instantiated. Omitted if false. (since 2.10)</li> <li><b>parent</b> (<b>string</b>, <i>optional</i>) -- Name of parent type, if any (since 2.10)</li>
</ul>
<dl> 
<dt><b>Command qom-list-types (Since: 1.1)</b></dt> 
<dd>Return a list of types given search parameters.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>implements</b> (<b>string</b>, <i>optional</i>) -- if specified, only return types that implement this type name</li> <li><b>abstract</b> (<b>boolean</b>, <i>optional</i>) -- if true, include abstract types in the results</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectTypeInfo</b><b>]</b> -- a list of types, or an empty list if no results are found</dd>
</dl>
<dl> 
<dt><b>Command qom-list-properties (Since: 2.12)</b></dt> 
<dd>List properties associated with a QOM object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>typename</b> (<b>string</b>) -- the type name of an object</dd>
</dl>
<p><b>Note:</b></p> <p>Objects can create properties at runtime, for example to describe links between different devices and/or objects. These properties are not included in the output of this command.</p>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertyInfo</b><b>]</b> -- a list describing object properties</dd>
</dl>
<dl> 
<dt><b>Object CanHostSocketcanProperties (Since: 2.12)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for can-host-socketcan objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>if</b> (<b>string</b>) -- interface name of the host system CAN bus to connect to</li> <li><b>canbus</b> (<b>string</b>) -- object ID of the can-bus object to connect to the host interface</li>
</ul>
<dl> 
<dt><b>Object ColoCompareProperties (Since: 2.8)</b></dt> 
<dd>Properties for colo-compare objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>primary_in</b> (<b>string</b>) -- name of the character device backend to use for the primary input (incoming packets are redirected to <b>outdev</b>)</li> <li><b>secondary_in</b> (<b>string</b>) -- name of the character device backend to use for secondary input (incoming packets are only compared to the input on <b>primary_in</b> and then dropped)</li> <li><b>outdev</b> (<b>string</b>) -- name of the character device backend to use for output</li> <li><b>iothread</b> (<b>string</b>) -- name of the iothread to run in</li> <li><b>notify_dev</b> (<b>string</b>, <i>optional</i>) -- name of the character device backend to be used to communicate with the remote colo-frame (only for Xen COLO)</li> <li><b>compare_timeout</b> (<b>int</b>, <i>optional</i>) -- the maximum time to hold a packet from <b>primary_in</b> for comparison with an incoming packet on <b>secondary_in</b> in milliseconds (default: 3000)</li> <li><b>expired_scan_cycle</b> (<b>int</b>, <i>optional</i>) -- the interval at which colo-compare checks whether packets from <b>primary</b> have timed out, in milliseconds (default: 3000)</li> <li><b>max_queue_size</b> (<b>int</b>, <i>optional</i>) -- the maximum number of packets to keep in the queue for comparing with incoming packets from <b>secondary_in</b>. If the queue is full and additional packets are received, the additional packets are dropped. (default: 1024)</li> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li>
</ul>
<dl> 
<dt><b>Object CryptodevBackendProperties (Since: 2.8)</b></dt> 
<dd>Properties for cryptodev-backend and cryptodev-backend-builtin objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>queues</b> (<b>int</b>, <i>optional</i>) -- the number of queues for the cryptodev backend. Ignored for cryptodev-backend and must be 1 for cryptodev-backend-builtin. (default: 1)</li> <li><b>throttle-bps</b> (<b>int</b>, <i>optional</i>) -- limit total bytes per second (Since 8.0)</li> <li><b>throttle-ops</b> (<b>int</b>, <i>optional</i>) -- limit total operations per second (Since 8.0)</li>
</ul>
<dl> 
<dt><b>Object CryptodevVhostUserProperties (Since: 2.12)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_VHOST_CRYPTO</b> <p>Properties for cryptodev-vhost-user objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- the name of a Unix domain socket character device that connects to the vhost-user server</li> <li>The members of <b>CryptodevBackendProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object DBusVMStateProperties (Since: 5.0)</b></dt> 
<dd>Properties for dbus-vmstate objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>string</b>) -- the name of the DBus bus to connect to</li> <li><b>id-list</b> (<b>string</b>, <i>optional</i>) -- a comma separated list of DBus IDs of helpers whose data should be included in the VM state on migration</li>
</ul>
<dl> 
<dt><b>Enum NetfilterInsert (Since: 5.0)</b></dt> 
<dd>Indicates where to insert a netfilter relative to a given other filter.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>before</b> -- insert before the specified filter</li> <li><b>behind</b> -- insert behind the specified filter</li>
</ul>
<dl> 
<dt><b>Object NetfilterProperties (Since: 2.5)</b></dt> 
<dd>Properties for objects of classes derived from netfilter.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>netdev</b> (<b>string</b>) -- id of the network device backend to filter</li> <li><b>queue</b> (<b>NetFilterDirection</b>, <i>optional</i>) -- indicates which queue(s) to filter (default: all)</li> <li><b>status</b> (<b>string</b>, <i>optional</i>) -- indicates whether the filter is enabled (&quot;on&quot;) or disabled (&quot;off&quot;) (default: &quot;on&quot;)</li> <li><b>position</b> (<b>string</b>, <i>optional</i>) -- specifies where the filter should be inserted in the filter list. &quot;head&quot; means the filter is inserted at the head of the filter list, before any existing filters. &quot;tail&quot; means the filter is inserted at the tail of the filter list, behind any existing filters (default). &quot;id=&lt;id&gt;&quot; means the filter is inserted before or behind the filter specified by &lt;id&gt;, depending on the <b>insert</b> property. (default: &quot;tail&quot;)</li> <li><b>insert</b> (<b>NetfilterInsert</b>, <i>optional</i>) -- where to insert the filter relative to the filter given in <b>position</b>. Ignored if <b>position</b> is &quot;head&quot; or &quot;tail&quot;. (default: behind)</li>
</ul>
<dl> 
<dt><b>Object FilterBufferProperties (Since: 2.5)</b></dt> 
<dd>Properties for filter-buffer objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>interval</b> (<b>int</b>) -- a non-zero interval in microseconds. All packets arriving in the given interval are delayed until the end of the interval.</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterDumpProperties (Since: 2.5)</b></dt> 
<dd>Properties for filter-dump objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>file</b> (<b>string</b>) -- the filename where the dumped packets should be stored</li> <li><b>maxlen</b> (<b>int</b>, <i>optional</i>) -- maximum number of bytes in a packet that are stored (default: 65536)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterMirrorProperties (Since: 2.6)</b></dt> 
<dd>Properties for filter-mirror objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>outdev</b> (<b>string</b>) -- the name of a character device backend to which all incoming packets are mirrored</li> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterRedirectorProperties (Since: 2.6)</b></dt> 
<dd>Properties for filter-redirector objects. <p>At least one of <b>indev</b> or <b>outdev</b> must be present. If both are present, they must not refer to the same character device backend.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>indev</b> (<b>string</b>, <i>optional</i>) -- the name of a character device backend from which packets are received and redirected to the filtered network device</li> <li><b>outdev</b> (<b>string</b>, <i>optional</i>) -- the name of a character device backend to which all incoming packets are redirected</li> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object FilterRewriterProperties (Since: 2.8)</b></dt> 
<dd>Properties for filter-rewriter objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>vnet_hdr_support</b> (<b>boolean</b>, <i>optional</i>) -- if true, vnet header support is enabled (default: false)</li> <li>The members of <b>NetfilterProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object InputBarrierProperties (Since: 4.2)</b></dt> 
<dd>Properties for input-barrier objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the screen name as declared in the screens section of barrier.conf</li> <li><b>server</b> (<b>string</b>, <i>optional</i>) -- hostname of the Barrier server (default: &quot;localhost&quot;)</li> <li><b>port</b> (<b>string</b>, <i>optional</i>) -- TCP port of the Barrier server (default: &quot;24800&quot;)</li> <li><b>x-origin</b> (<b>string</b>, <i>optional</i>) -- x coordinate of the leftmost pixel on the guest screen (default: &quot;0&quot;)</li> <li><b>y-origin</b> (<b>string</b>, <i>optional</i>) -- y coordinate of the topmost pixel on the guest screen (default: &quot;0&quot;)</li> <li><b>width</b> (<b>string</b>, <i>optional</i>) -- the width of secondary screen in pixels (default: &quot;1920&quot;)</li> <li><b>height</b> (<b>string</b>, <i>optional</i>) -- the height of secondary screen in pixels (default: &quot;1080&quot;)</li>
</ul>
<dl> 
<dt><b>Object InputLinuxProperties (Since: 2.6)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for input-linux objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>evdev</b> (<b>string</b>) -- the path of the host evdev device to use</li> <li><b>grab_all</b> (<b>boolean</b>, <i>optional</i>) -- if true, grab is toggled for all devices (e.g. both keyboard and mouse) instead of just one device (default: false)</li> <li><b>repeat</b> (<b>boolean</b>, <i>optional</i>) -- enables auto-repeat events (default: false)</li> <li><b>grab-toggle</b> (<b>GrabToggleKeys</b>, <i>optional</i>) -- the key or key combination that toggles device grab (default: ctrl-ctrl)</li>
</ul>
<dl> 
<dt><b>Object EventLoopBaseProperties (Since: 7.1)</b></dt> 
<dd>Common properties for event loops</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>aio-max-batch</b> (<b>int</b>, <i>optional</i>) -- maximum number of requests in a batch for the AIO engine, 0 means that the engine will use its default. (default: 0)</li> <li><b>thread-pool-min</b> (<b>int</b>, <i>optional</i>) -- minimum number of threads reserved in the thread pool (default:0)</li> <li><b>thread-pool-max</b> (<b>int</b>, <i>optional</i>) -- maximum number of threads the thread pool can contain (default:64)</li>
</ul>
<dl> 
<dt><b>Object IothreadProperties (Since: 2.0)</b></dt> 
<dd>Properties for iothread objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>poll-max-ns</b> (<b>int</b>, <i>optional</i>) -- the maximum number of nanoseconds to busy wait for events. 0 means polling is disabled (default: 32768 on POSIX hosts, 0 otherwise)</li> <li><b>poll-grow</b> (<b>int</b>, <i>optional</i>) -- the multiplier used to increase the polling time when the algorithm detects it is missing events due to not polling long enough. 0 selects a default behaviour (default: 0)</li> <li><b>poll-shrink</b> (<b>int</b>, <i>optional</i>) -- the divisor used to decrease the polling time when the algorithm detects it is spending too long polling without encountering events. 0 selects a default behaviour (default: 0)</li> <li>The members of <b>EventLoopBaseProperties</b>.</li>
</ul>
<p>The <b>aio-max-batch</b> option is available since 6.1.</p><dl> 
<dt><b>Object MainLoopProperties (Since: 7.1)</b></dt> 
<dd>Properties for the main-loop object.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>EventLoopBaseProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object MemoryBackendProperties (Since: 2.1)</b></dt> 
<dd>Properties for objects of classes derived from memory-backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>merge</b> (<b>boolean</b>, <i>optional</i>) -- if true, mark the memory as mergeable (default depends on the machine type)</li> <li><b>dump</b> (<b>boolean</b>, <i>optional</i>) -- if true, include the memory in core dumps (default depends on the machine type)</li> <li><b>host-nodes</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- the list of NUMA host nodes to bind the memory to</li> <li><b>policy</b> (<b>HostMemPolicy</b>, <i>optional</i>) -- the NUMA policy (default: 'default')</li> <li><b>prealloc</b> (<b>boolean</b>, <i>optional</i>) -- if true, preallocate memory (default: false)</li> <li><b>prealloc-threads</b> (<b>int</b>, <i>optional</i>) -- number of CPU threads to use for prealloc (default: 1)</li> <li><b>prealloc-context</b> (<b>string</b>, <i>optional</i>) -- thread context to use for creation of preallocation threads (default: none) (since 7.2)</li> <li><b>share</b> (<b>boolean</b>, <i>optional</i>) -- if false, the memory is private to QEMU; if true, it is shared (default false for backends memory-backend-file and memory-backend-ram, true for backends memory-backend-epc, memory-backend-memfd, and memory-backend-shm)</li> <li><b>reserve</b> (<b>boolean</b>, <i>optional</i>) -- if true, reserve swap space (or huge pages) if applicable (default: true) (since 6.1)</li> <li><b>size</b> (<b>int</b>) -- size of the memory region in bytes</li> <li><b>x-use-canonical-path-for-ramblock-id</b> (<b>boolean</b>, <i>optional</i>) -- if true, the canonical path is used for ramblock-id. Disable this for 4.0 machine types or older to allow migration with newer QEMU versions. (default: false generally, but true for machine types &lt;= 4.0)</li>
</ul>
<p><b>Note:</b></p> <p>prealloc=true and reserve=false cannot be set at the same time. With reserve=true, the behavior depends on the operating system: for example, Linux will not reserve swap space for shared file mappings -- &quot;not applicable&quot;. In contrast, reserve=false will bail out if it cannot be configured accordingly.</p><dl> 
<dt><b>Object MemoryBackendFileProperties (Since: 2.1)</b></dt> 
<dd>Properties for memory-backend-file objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>align</b> (<b>int</b>, <i>optional</i>) -- the base address alignment when QEMU <a href="/docs/linux/man/2-mmap/">mmap</a>(2)s <b>mem-path</b>. Some backend stores specified by <b>mem-path</b> require an alignment different than the default one used by QEMU, e.g. the device DAX /dev/dax0.0 requires 2M alignment rather than 4K. In such cases, users can specify the required alignment via this option. 0 selects a default alignment (currently the page size). (default: 0)</li> <li><b>offset</b> (<b>int</b>, <i>optional</i>) -- the offset into the target file that the region starts at. You can use this option to back multiple regions with a single file. Must be a multiple of the page size. (default: 0) (since 8.1)</li> <li><b>discard-data</b> (<b>boolean</b>, <i>optional</i>) -- if true, the file contents can be destroyed when QEMU exits, to avoid unnecessarily flushing data to the backing file. Note that <b>discard-data</b> is only an optimization, and QEMU might not discard file contents if it aborts unexpectedly or is terminated using SIGKILL. (default: false)</li> <li><b>mem-path</b> (<b>string</b>) -- the path to either a shared memory or huge page filesystem mount</li> <li><b>pmem</b> (<b>boolean</b>, <i>optional</i>) -- specifies whether the backing file specified by <b>mem-path</b> is in host persistent memory that can be accessed using the SNIA NVM programming model (e.g. Intel NVDIMM).</li> <li><b>readonly</b> (<b>boolean</b>, <i>optional</i>) -- if true, the backing file is opened read-only; if false, it is opened read-write. (default: false)</li> <li><b>rom</b> (<b>OnOffAuto</b>, <i>optional</i>) -- whether to create Read Only Memory (ROM) that cannot be modified by the VM. Any write attempts to such ROM will be denied. Most use cases want writable RAM instead of ROM. However, selected use cases, like R/O NVDIMMs, can benefit from ROM. If set to 'on', create ROM; if set to 'off', create writable RAM; if set to 'auto', the value of the <b>readonly</b> property is used. This property is primarily helpful when we want to have proper RAM in configurations that would traditionally create ROM before this property was introduced: VM templating, where we want to open a file readonly (<b>readonly</b> set to true) and mark the memory to be private for QEMU (<b>share</b> set to false). For this use case, we need writable RAM instead of ROM, and want to set this property to 'off'. (default: auto, since 8.2)</li> <li>The members of <b>MemoryBackendProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object MemoryBackendMemfdProperties (Since: 2.12)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for memory-backend-memfd objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>hugetlb</b> (<b>boolean</b>, <i>optional</i>) -- if true, the file to be created resides in the hugetlbfs filesystem (default: false)</li> <li><b>hugetlbsize</b> (<b>int</b>, <i>optional</i>) -- the hugetlb page size on systems that support multiple hugetlb page sizes (it must be a power of 2 value supported by the system). 0 selects a default page size. This option is ignored if <b>hugetlb</b> is false. (default: 0)</li> <li><b>seal</b> (<b>boolean</b>, <i>optional</i>) -- if true, create a sealed-file, which will block further resizing of the memory (default: true)</li> <li>The members of <b>MemoryBackendProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object MemoryBackendShmProperties (Since: 9.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_POSIX</b> <p>Properties for memory-backend-shm objects.</p> <p>This memory backend supports only shared memory, which is the default.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>MemoryBackendProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object MemoryBackendEpcProperties (Since: 6.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for memory-backend-epc objects.</p> <p>The <b>merge</b> boolean option is false by default with epc</p> <p>The <b>dump</b> boolean option is false by default with epc</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>MemoryBackendProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Object PrManagerHelperProperties (Since: 2.11)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_LINUX</b> <p>Properties for pr-manager-helper objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- the path to a Unix domain socket for connecting to the external helper</dd>
</dl>
<dl> 
<dt><b>Object QtestProperties (Since: 6.0)</b></dt> 
<dd>Properties for qtest objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- the chardev to be used to receive qtest commands on.</li> <li><b>log</b> (<b>string</b>, <i>optional</i>) -- the path to a log file</li>
</ul>
<dl> 
<dt><b>Object RemoteObjectProperties (Since: 6.0)</b></dt> 
<dd>Properties for x-remote-object objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fd</b> (<b>string</b>) -- file descriptor name previously passed via <b>getfd</b> command</li> <li><b>devid</b> (<b>string</b>) -- the id of the device to be associated with the file descriptor</li>
</ul>
<dl> 
<dt><b>Object VfioUserServerProperties (Since: 7.1)</b></dt> 
<dd>Properties for x-vfio-user-server objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>socket</b> (<b>SocketAddress</b>) -- socket to be used by the libvfio-user library</li> <li><b>device</b> (<b>string</b>) -- the ID of the device to be emulated at the server</li>
</ul>
<dl> 
<dt><b>Object IOMMUFDProperties (Since: 9.0)</b></dt> 
<dd>Properties for iommufd objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>fd</b> (<b>string</b>, <i>optional</i>) -- file descriptor name previously passed via <b>getfd</b> command, which represents a pre-opened /dev/iommu. This allows the iommufd object to be shared across several subsystems (VFIO, VDPA, ...), and the file descriptor to be shared with other process, e.g. DPDK. (default: QEMU opens /dev/iommu by itself)</dd>
</dl>
<dl> 
<dt><b>Object AcpiGenericInitiatorProperties (Since: 9.0)</b></dt> 
<dd>Properties for acpi-generic-initiator objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pci-dev</b> (<b>string</b>) -- PCI device ID to be associated with the node</li> <li><b>node</b> (<b>int</b>) -- NUMA node associated with the PCI device</li>
</ul>
<dl> 
<dt><b>Object AcpiGenericPortProperties (Since: 9.2)</b></dt> 
<dd>Properties for acpi-generic-port objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pci-bus</b> (<b>string</b>) -- QOM path of the PCI bus of the hostbridge associated with this SRAT Generic Port Affinity Structure. This is the same as the bus parameter for the root ports attached to this host bridge. The resulting SRAT Generic Port Affinity Structure will refer to the ACPI object in DSDT that represents the host bridge (e.g. ACPI0016 for CXL host bridges). See ACPI 6.5 Section 5.2.16.7 for more information.</li> <li><b>node</b> (<b>int</b>) -- Similar to a NUMA node ID, but instead of providing a reference point used for defining NUMA distances and access characteristics to memory or from an initiator (e.g. CPU), this node defines the boundary point between non-discoverable system buses which must be described by firmware, and a discoverable bus. NUMA distances and access characteristics are defined to and from that point. For system software to establish full initiator to target characteristics this information must be combined with information retrieved from the discoverable part of the path. An example would use CDAT (see UEFI.org) information read from devices and switches in conjunction with link characteristics read from PCIe Configuration space. To get the full path latency from CPU to CXL attached DRAM CXL device: Add the latency from CPU to Generic Port (from HMAT indexed via the node ID in this SRAT structure) to that for CXL bus links, the latency across intermediate switches and from the EP port to the actual memory. Bandwidth is more complex as there may be interleaving across multiple devices and shared links in the path.</li>
</ul>
<dl> 
<dt><b>Object RngProperties (Since: 1.3)</b></dt> 
<dd>Properties for objects of classes derived from rng.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>opened</b> (<b>boolean</b>, <i>optional</i>) -- if true, the device is opened immediately when applying this option and will probably fail when processing the next option. Don't use; only provided for compatibility. (default: false)</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>deprecated</b> -- Member <b>opened</b> is deprecated. Setting true doesn't make sense, and false is already the default.</dd>
</dl>
<dl> 
<dt><b>Object RngEgdProperties (Since: 1.3)</b></dt> 
<dd>Properties for rng-egd objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>chardev</b> (<b>string</b>) -- the name of a character device backend that provides the connection to the RNG daemon</li> <li>The members of <b>RngProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object RngRandomProperties (Since: 1.3)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_POSIX</b> <p>Properties for rng-random objects.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>filename</b> (<b>string</b>, <i>optional</i>) -- the filename of the device on the host to obtain entropy from (default: &quot;/dev/urandom&quot;)</li> <li>The members of <b>RngProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object IgvmCfgProperties (Since: 10.1)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_IGVM</b> <p>Properties common to objects that handle IGVM files.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>file</b> (<b>string</b>) -- IGVM file to use to configure guest</dd>
</dl>
<dl> 
<dt><b>Object SevCommonProperties (Since: 9.1)</b></dt> 
<dd>Properties common to objects that are derivatives of sev-common.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sev-device</b> (<b>string</b>, <i>optional</i>) -- SEV device to use (default: &quot;/dev/sev&quot;)</li> <li><b>cbitpos</b> (<b>int</b>, <i>optional</i>) -- C-bit location in page table entry (default: 0)</li> <li><b>reduced-phys-bits</b> (<b>int</b>) -- number of bits in physical addresses that become unavailable when SEV is enabled</li> <li><b>kernel-hashes</b> (<b>boolean</b>, <i>optional</i>) -- if true, add hashes of kernel/initrd/cmdline to a designated guest firmware page for measured boot with -kernel (default: false) (since 6.2)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>confidential-guest-reset</b> -- If present, the hypervisor supports confidential guest resets (since 11.0).</dd>
</dl>
<dl> 
<dt><b>Object SevGuestProperties (Since: 2.12)</b></dt> 
<dd>Properties for sev-guest objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dh-cert-file</b> (<b>string</b>, <i>optional</i>) -- guest owners DH certificate (encoded with base64)</li> <li><b>session-file</b> (<b>string</b>, <i>optional</i>) -- guest owners session parameters (encoded with base64)</li> <li><b>policy</b> (<b>int</b>, <i>optional</i>) -- SEV policy value (default: 0x1)</li> <li><b>handle</b> (<b>int</b>, <i>optional</i>) -- SEV firmware handle (default: 0)</li> <li><b>legacy-vm-type</b> (<b>OnOffAuto</b>, <i>optional</i>) -- Use legacy KVM_SEV_INIT KVM interface for creating the VM. The newer KVM_SEV_INIT2 interface, from Linux &gt;= 6.10, syncs additional vCPU state when initializing the VMSA structures, which will result in a different guest measurement. Set this to 'on' to force compatibility with older QEMU or kernel versions that rely on legacy KVM_SEV_INIT behavior. 'auto' will behave identically to 'on', but will automatically switch to using KVM_SEV_INIT2 if the user specifies any additional options that require it. If set to 'off', QEMU will require KVM_SEV_INIT2 unconditionally. (default: off) (since 9.1)</li> <li>The members of <b>SevCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object SevSnpGuestProperties (Since: 9.1)</b></dt> 
<dd>Properties for sev-snp-guest objects. Most of these are direct arguments for the KVM_SNP_* interfaces documented in the Linux kernel source under Documentation/arch/x86/amd-memory-encryption.rst, which are in turn closely coupled with the SNP_INIT/SNP_LAUNCH_* firmware commands documented in the SEV-SNP Firmware ABI Specification (Rev 0.9). <p>More usage information is also available in the QEMU source tree under docs/amd-memory-encryption.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>policy</b> (<b>int</b>, <i>optional</i>) -- the 'POLICY' parameter to the SNP_LAUNCH_START command, as defined in the SEV-SNP firmware ABI (default: 0x30000)</li> <li><b>guest-visible-workarounds</b> (<b>string</b>, <i>optional</i>) -- 16-byte, base64-encoded blob to report hypervisor-defined workarounds, corresponding to the 'GOSVW' parameter of the SNP_LAUNCH_START command defined in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>id-block</b> (<b>string</b>, <i>optional</i>) -- 96-byte, base64-encoded blob to provide the 'ID Block' structure for the SNP_LAUNCH_FINISH command defined in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>id-auth</b> (<b>string</b>, <i>optional</i>) -- 4096-byte, base64-encoded blob to provide the 'ID Authentication Information Structure' for the SNP_LAUNCH_FINISH command defined in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>author-key-enabled</b> (<b>boolean</b>, <i>optional</i>) -- true if 'id-auth' blob contains the 'AUTHOR_KEY' field defined SEV-SNP firmware ABI (default: false)</li> <li><b>host-data</b> (<b>string</b>, <i>optional</i>) -- 32-byte, base64-encoded, user-defined blob to provide to the guest, as documented for the 'HOST_DATA' parameter of the SNP_LAUNCH_FINISH command in the SEV-SNP firmware ABI (default: all-zero)</li> <li><b>vcek-disabled</b> (<b>boolean</b>, <i>optional</i>) -- Guests are by default allowed to choose between VLEK (Versioned Loaded Endorsement Key) or VCEK (Versioned Chip Endorsement Key) when requesting attestation reports from firmware. Set this to true to disable the use of VCEK. (default: false) (since: 9.1)</li> <li>The members of <b>SevCommonProperties</b>.</li>
</ul>
<dl> 
<dt><b>Object TdxGuestProperties (Since: 10.1)</b></dt> 
<dd>Properties for tdx-guest objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>attributes</b> (<b>int</b>, <i>optional</i>) -- The 'attributes' of a TD guest that is passed to KVM_TDX_INIT_VM</li> <li><b>sept-ve-disable</b> (<b>boolean</b>, <i>optional</i>) -- toggle bit 28 of TD attributes to control disabling of EPT violation conversion to #VE on guest TD access of PENDING pages. Some guest OS (e.g., Linux TD guest) may require this to be set, otherwise they refuse to boot.</li> <li><b>mrconfigid</b> (<b>string</b>, <i>optional</i>) -- ID for non-owner-defined configuration of the guest TD, e.g., run-time or OS configuration (base64 encoded SHA384 digest). Defaults to all zeros.</li> <li><b>mrowner</b> (<b>string</b>, <i>optional</i>) -- ID for the guest TD’s owner (base64 encoded SHA384 digest). Defaults to all zeros.</li> <li><b>mrownerconfig</b> (<b>string</b>, <i>optional</i>) -- ID for owner-defined configuration of the guest TD, e.g., specific to the workload rather than the run-time or OS (base64 encoded SHA384 digest). Defaults to all zeros.</li> <li><b>quote-generation-socket</b> (<b>SocketAddress</b>, <i>optional</i>) -- socket address for Quote Generation Service (QGS). QGS is a daemon running on the host. Without it, the guest will not be able to get a TD quote for attestation.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>confidential-guest-reset</b> -- If present, the hypervisor supports confidential guest resets (since 11.0).</dd>
</dl>
<dl> 
<dt><b>Object ThreadContextProperties (Since: 7.2)</b></dt> 
<dd>Properties for thread context objects.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpu-affinity</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- the list of host CPU numbers used as CPU affinity for all threads created in the thread context (default: QEMU main thread CPU affinity)</li> <li><b>node-affinity</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- the list of host node numbers that will be resolved to a list of host CPU numbers used as CPU affinity. This is a shortcut for specifying the list of host CPU numbers belonging to the host nodes manually by setting <b>cpu-affinity</b>. (default: QEMU main thread affinity)</li>
</ul>
<dl> 
<dt><b>Enum ObjectType (Since: 6.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>acpi-generic-initiator</b> -- Not documented</li> <li><b>acpi-generic-port</b> -- Not documented</li> <li><b>authz-list</b> -- Not documented</li> <li><b>authz-listfile</b> -- Not documented</li> <li><b>authz-pam</b> -- Not documented</li> <li><b>authz-simple</b> -- Not documented</li> <li><b>can-bus</b> -- Not documented</li> <li><b>can-host-socketcan</b> -- Not documented</li> <li><b>colo-compare</b> -- Not documented</li> <li><b>cryptodev-backend</b> -- Not documented</li> <li><b>cryptodev-backend-builtin</b> -- Not documented</li> <li><b>cryptodev-backend-lkcf</b> -- Not documented</li> <li><b>cryptodev-vhost-user</b> -- Not documented</li> <li><b>dbus-vmstate</b> -- Not documented</li> <li><b>filter-buffer</b> -- Not documented</li> <li><b>filter-dump</b> -- Not documented</li> <li><b>filter-mirror</b> -- Not documented</li> <li><b>filter-redirector</b> -- Not documented</li> <li><b>filter-replay</b> -- Not documented</li> <li><b>filter-rewriter</b> -- Not documented</li> <li><b>igvm-cfg</b> -- Not documented</li> <li><b>input-barrier</b> -- Not documented</li> <li><b>input-linux</b> -- Not documented</li> <li><b>iommufd</b> -- Not documented</li> <li><b>iothread</b> -- Not documented</li> <li><b>main-loop</b> -- Not documented</li> <li><b>memory-backend-epc</b> -- Not documented</li> <li><b>memory-backend-file</b> -- Not documented</li> <li><b>memory-backend-memfd</b> -- Not documented</li> <li><b>memory-backend-ram</b> -- Not documented</li> <li><b>memory-backend-shm</b> -- Not documented</li> <li><b>pef-guest</b> -- Not documented</li> <li><b>pr-manager-helper</b> -- Not documented</li> <li><b>qtest</b> -- Not documented</li> <li><b>rng-builtin</b> -- Not documented</li> <li><b>rng-egd</b> -- Not documented</li> <li><b>rng-random</b> -- Not documented</li> <li><b>secret</b> -- Not documented</li> <li><b>secret_keyring</b> -- Not documented</li> <li><b>sev-guest</b> -- Not documented</li> <li><b>sev-snp-guest</b> -- Not documented</li> <li><b>thread-context</b> -- Not documented</li> <li><b>s390-pv-guest</b> -- Not documented</li> <li><b>tdx-guest</b> -- Not documented</li> <li><b>throttle-group</b> -- Not documented</li> <li><b>tls-creds-anon</b> -- Not documented</li> <li><b>tls-creds-psk</b> -- Not documented</li> <li><b>tls-creds-x509</b> -- Not documented</li> <li><b>tls-cipher-suites</b> -- Not documented</li> <li><b>x-remote-object</b> -- Not documented</li> <li><b>x-vfio-user-server</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Members <b>x-remote-object</b> and <b>x-vfio-user-server</b> are experimental.</dd>
</dl>
<dl> 
<dt><b>Object ObjectOptions (Since: 6.0)</b></dt> 
<dd>Describes the options of a user creatable QOM object.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qom-type</b> (<b>ObjectType</b>) -- the class name for the object to be created</li> <li><b>id</b> (<b>string</b>) -- the name of the new object</li> <li>When <b>qom-type</b> is <b>acpi-generic-initiator</b>: The members of <b>AcpiGenericInitiatorProperties</b>.</li> <li>When <b>qom-type</b> is <b>acpi-generic-port</b>: The members of <b>AcpiGenericPortProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-list</b>: The members of <b>AuthZListProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-listfile</b>: The members of <b>AuthZListFileProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-pam</b>: The members of <b>AuthZPAMProperties</b>.</li> <li>When <b>qom-type</b> is <b>authz-simple</b>: The members of <b>AuthZSimpleProperties</b>.</li> <li>When <b>qom-type</b> is <b>can-host-socketcan</b>: The members of <b>CanHostSocketcanProperties</b>.</li> <li>When <b>qom-type</b> is <b>colo-compare</b>: The members of <b>ColoCompareProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-backend</b>: The members of <b>CryptodevBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-backend-builtin</b>: The members of <b>CryptodevBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-backend-lkcf</b>: The members of <b>CryptodevBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>cryptodev-vhost-user</b>: The members of <b>CryptodevVhostUserProperties</b>.</li> <li>When <b>qom-type</b> is <b>dbus-vmstate</b>: The members of <b>DBusVMStateProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-buffer</b>: The members of <b>FilterBufferProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-dump</b>: The members of <b>FilterDumpProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-mirror</b>: The members of <b>FilterMirrorProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-redirector</b>: The members of <b>FilterRedirectorProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-replay</b>: The members of <b>NetfilterProperties</b>.</li> <li>When <b>qom-type</b> is <b>filter-rewriter</b>: The members of <b>FilterRewriterProperties</b>.</li> <li>When <b>qom-type</b> is <b>igvm-cfg</b>: The members of <b>IgvmCfgProperties</b>.</li> <li>When <b>qom-type</b> is <b>input-barrier</b>: The members of <b>InputBarrierProperties</b>.</li> <li>When <b>qom-type</b> is <b>input-linux</b>: The members of <b>InputLinuxProperties</b>.</li> <li>When <b>qom-type</b> is <b>iommufd</b>: The members of <b>IOMMUFDProperties</b>.</li> <li>When <b>qom-type</b> is <b>iothread</b>: The members of <b>IothreadProperties</b>.</li> <li>When <b>qom-type</b> is <b>main-loop</b>: The members of <b>MainLoopProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-epc</b>: The members of <b>MemoryBackendEpcProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-file</b>: The members of <b>MemoryBackendFileProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-memfd</b>: The members of <b>MemoryBackendMemfdProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-ram</b>: The members of <b>MemoryBackendProperties</b>.</li> <li>When <b>qom-type</b> is <b>memory-backend-shm</b>: The members of <b>MemoryBackendShmProperties</b>.</li> <li>When <b>qom-type</b> is <b>pr-manager-helper</b>: The members of <b>PrManagerHelperProperties</b>.</li> <li>When <b>qom-type</b> is <b>qtest</b>: The members of <b>QtestProperties</b>.</li> <li>When <b>qom-type</b> is <b>rng-builtin</b>: The members of <b>RngProperties</b>.</li> <li>When <b>qom-type</b> is <b>rng-egd</b>: The members of <b>RngEgdProperties</b>.</li> <li>When <b>qom-type</b> is <b>rng-random</b>: The members of <b>RngRandomProperties</b>.</li> <li>When <b>qom-type</b> is <b>secret</b>: The members of <b>SecretProperties</b>.</li> <li>When <b>qom-type</b> is <b>secret_keyring</b>: The members of <b>SecretKeyringProperties</b>.</li> <li>When <b>qom-type</b> is <b>sev-guest</b>: The members of <b>SevGuestProperties</b>.</li> <li>When <b>qom-type</b> is <b>sev-snp-guest</b>: The members of <b>SevSnpGuestProperties</b>.</li> <li>When <b>qom-type</b> is <b>tdx-guest</b>: The members of <b>TdxGuestProperties</b>.</li> <li>When <b>qom-type</b> is <b>thread-context</b>: The members of <b>ThreadContextProperties</b>.</li> <li>When <b>qom-type</b> is <b>throttle-group</b>: The members of <b>ThrottleGroupProperties</b>.</li> <li>When <b>qom-type</b> is <b>tls-creds-anon</b>: The members of <b>TlsCredsAnonProperties</b>.</li> <li>When <b>qom-type</b> is <b>tls-creds-psk</b>: The members of <b>TlsCredsPskProperties</b>.</li> <li>When <b>qom-type</b> is <b>tls-creds-x509</b>: The members of <b>TlsCredsX509Properties</b>.</li> <li>When <b>qom-type</b> is <b>tls-cipher-suites</b>: The members of <b>TlsCredsProperties</b>.</li> <li>When <b>qom-type</b> is <b>x-remote-object</b>: The members of <b>RemoteObjectProperties</b>.</li> <li>When <b>qom-type</b> is <b>x-vfio-user-server</b>: The members of <b>VfioUserServerProperties</b>.</li>
</ul>
<dl> 
<dt><b>Command object-add (Since: 2.0)</b></dt> 
<dd>Create a QOM object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>ObjectOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>qom-type</b> is not a valid class name</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;object-add&quot;,
     &quot;arguments&quot;: { &quot;qom-type&quot;: &quot;rng-random&quot;, &quot;id&quot;: &quot;rng1&quot;,
                    &quot;filename&quot;: &quot;/dev/hwrng&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command object-del (Since: 2.0)</b></dt> 
<dd>Remove a QOM object.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the name of the QOM object to remove</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>id</b> is not a valid id for a QOM object</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;object-del&quot;, &quot;arguments&quot;: { &quot;id&quot;: &quot;rng1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>DEVICE INFRASTRUCTURE (QDEV)</h2> <dl> 
<dt><b>Command device-list-properties (Since: 1.2)</b></dt> 
<dd>List properties associated with a device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>typename</b> (<b>string</b>) -- the type name of a device</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ObjectPropertyInfo</b><b>]</b> -- a list describing a devices properties</dd>
</dl>
<p><b>Note:</b></p> <p>Objects can create properties at runtime, for example to describe links between different devices and/or objects. These properties are not included in the output of this command.</p><dl> 
<dt><b>Command device_add (Since: 0.13)</b></dt> 
<dd>Add a device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>driver</b> (<b>string</b>) -- the name of the new device's driver</li> <li><b>bus</b> (<b>string</b>, <i>optional</i>) -- the device's parent bus (device tree path)</li> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- the device's ID, must be unique</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <ul> <li><b>json-cli</b> -- If present, the &quot;-device&quot; command line option supports JSON syntax with a structure identical to the arguments of this command.</li> <li><b>json-cli-hotplug</b> -- If present, the &quot;-device&quot; command line option supports JSON syntax without the reference counting leak that broke hot-unplug</li>
</ul>
 <dl> 
<dt>Notes</dt> 

</dl> <dl> 
<dt>1.</dt> 
<dd>Additional arguments depend on the type.</dd> 
<dt>2.</dt> 
<dd>For detailed information about this command, please refer to the 'docs/qdev-device-use.txt' file.</dd> 
<dt>3.</dt> 
<dd>It's possible to list device properties by running QEMU with the <b>-device DEVICE,help</b> command-line argument, where DEVICE is the device's name.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;device_add&quot;,
     &quot;arguments&quot;: { &quot;driver&quot;: &quot;e1000&quot;, &quot;id&quot;: &quot;net1&quot;,
                    &quot;bus&quot;: &quot;pci.0&quot;,
                    &quot;mac&quot;: &quot;52:54:00:12:34:56&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command device_del (Since: 0.14)</b></dt> 
<dd>Remove a device from a guest</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the device's ID or QOM path</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>id</b> is not a valid device, DeviceNotFound</dd>
</dl>

<p><b>Note:</b></p> <p>When this command completes, the device may not be removed from the guest. Hot removal is an operation that requires guest cooperation. This command merely requests that the guest begin the hot removal process. Completion of the device removal process is signaled with a <b>DEVICE_DELETED</b> event. Guest reset will automatically complete removal for all devices. If a guest-side error in the hot removal process is detected, the device will not be removed and a <b>DEVICE_UNPLUG_GUEST_ERROR</b> event is sent. Some errors cannot be detected.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;device_del&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;net1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;device_del&quot;,
     &quot;arguments&quot;: { &quot;id&quot;: &quot;/machine/peripheral-anon/device[0]&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Event DEVICE_DELETED (Since: 1.5)</b></dt> 
<dd>Emitted whenever the device removal completion is acknowledged by the guest. At this point, it's safe to reuse the specified device ID. Device removal can be initiated by the guest or by HMP/QMP commands.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- the device's ID if it has one</li> <li><b>path</b> (<b>string</b>) -- the device's QOM path</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;DEVICE_DELETED&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;virtio-net-pci-0&quot;,
               &quot;path&quot;: &quot;/machine/peripheral/virtio-net-pci-0&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Event DEVICE_UNPLUG_GUEST_ERROR (Since: 6.2)</b></dt> 
<dd>Emitted when a device hot unplug fails due to a guest reported error.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- the device's ID if it has one</li> <li><b>path</b> (<b>string</b>) -- the device's QOM path</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;DEVICE_UNPLUG_GUEST_ERROR&quot;,
     &quot;data&quot;: { &quot;device&quot;: &quot;core1&quot;,
               &quot;path&quot;: &quot;/machine/peripheral/core1&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1615570772, &quot;microseconds&quot;: 202844 } }
</pre>
<dl> 
<dt><b>Command device-sync-config (Since: 9.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Synchronize device configuration from host to guest part. First, copy the configuration from the host part (backend) to the guest part (frontend). Then notify guest software that device configuration changed.</p> <p>The command may be used to notify the guest about block device capacity change. Currently only vhost-user-blk device supports this.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the device's ID or QOM path</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- The command is experimental.</dd>
</dl>
<h2>COMMON MACHINE TYPES</h2> <dl> 
<dt><b>Enum S390CpuEntitlement (Since: 8.2)</b></dt> 
<dd>An enumeration of CPU entitlements that can be assumed by a virtual S390 CPU</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>auto</b> -- Not documented</li> <li><b>low</b> -- Not documented</li> <li><b>medium</b> -- Not documented</li> <li><b>high</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum CpuTopologyLevel (Since: 9.2)</b></dt> 
<dd>An enumeration of CPU topology levels.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>thread</b> -- thread level, which would also be called SMT level or logical processor level. The <b>threads</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>core</b> -- core level. The <b>cores</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>module</b> -- module level. The <b>modules</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>cluster</b> -- cluster level. The <b>clusters</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>die</b> -- die level. The <b>dies</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>socket</b> -- socket level, which would also be called package level. The <b>sockets</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>book</b> -- book level. The <b>books</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>drawer</b> -- drawer level. The <b>drawers</b> option in <b>SMPConfiguration</b> is used to configure the topology of this level.</li> <li><b>default</b> -- default level. Some architectures will have default topology settings (e.g., cache topology), and this special level means following the architecture-specific settings.</li>
</ul>
<dl> 
<dt><b>Enum CacheLevelAndType (Since: 9.2)</b></dt> 
<dd>Caches a system may have. The enumeration value here is the combination of cache level and cache type.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>l1d</b> -- L1 data cache.</li> <li><b>l1i</b> -- L1 instruction cache.</li> <li><b>l2</b> -- L2 (unified) cache.</li> <li><b>l3</b> -- L3 (unified) cache</li>
</ul>
<dl> 
<dt><b>Object SmpCacheProperties (Since: 9.2)</b></dt> 
<dd>Cache information for SMP system.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cache</b> (<b>CacheLevelAndType</b>) -- Cache name, which is the combination of cache level and cache type.</li> <li><b>topology</b> (<b>CpuTopologyLevel</b>) -- Cache topology level. It accepts the CPU topology enumeration as the parameter, i.e., CPUs in the same topology container share the same cache.</li>
</ul>
<dl> 
<dt><b>Object SmpCachePropertiesWrapper</b></dt> 
<dd>List wrapper of <b>SmpCacheProperties</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>caches</b> (<b>[</b><b>SmpCacheProperties</b><b>]</b>) -- the list of <b>SmpCacheProperties</b>.</dd>
</dl>
<p>Since 9.2</p><h2>MACHINES</h2> <dl> 
<dt><b>Enum SysEmuTarget (Since: 3.0)</b></dt> 
<dd>The comprehensive enumeration of QEMU system emulation (&quot;softmmu&quot;) targets. Run &quot;./configure --help&quot; in the project root directory, and look for the *-softmmu targets near the &quot;--target-list&quot; option. The individual target constants are not documented here, for the time being.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>rx</b> -- since 5.0</li> <li><b>avr</b> -- since 5.1</li> <li><b>loongarch64</b> -- since 7.1</li> <li><b>hexagon</b> -- since 11.0</li> <li><b>aarch64</b> -- Not documented</li> <li><b>alpha</b> -- Not documented</li> <li><b>arm</b> -- Not documented</li> <li><b>hppa</b> -- Not documented</li> <li><b>i386</b> -- Not documented</li> <li><b>m68k</b> -- Not documented</li> <li><b>microblaze</b> -- Not documented</li> <li><b>mips</b> -- Not documented</li> <li><b>mips64</b> -- Not documented</li> <li><b>mips64el</b> -- Not documented</li> <li><b>mipsel</b> -- Not documented</li> <li><b>or1k</b> -- Not documented</li> <li><b>ppc</b> -- Not documented</li> <li><b>ppc64</b> -- Not documented</li> <li><b>riscv32</b> -- Not documented</li> <li><b>riscv64</b> -- Not documented</li> <li><b>s390x</b> -- Not documented</li> <li><b>sh4</b> -- Not documented</li> <li><b>sh4eb</b> -- Not documented</li> <li><b>sparc</b> -- Not documented</li> <li><b>sparc64</b> -- Not documented</li> <li><b>tricore</b> -- Not documented</li> <li><b>x86_64</b> -- Not documented</li> <li><b>xtensa</b> -- Not documented</li> <li><b>xtensaeb</b> -- Not documented</li>
</ul>
<p><b>Note:</b></p> <p>The resulting QMP strings can be appended to the &quot;qemu-system-&quot; prefix to produce the corresponding QEMU executable name. This is true even for &quot;qemu-system-x86_64&quot;.</p><dl> 
<dt><b>Enum S390CpuState (Since: 2.12)</b></dt> 
<dd>An enumeration of cpu states that can be assumed by a virtual S390 CPU</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>uninitialized</b> -- Not documented</li> <li><b>stopped</b> -- Not documented</li> <li><b>check-stop</b> -- Not documented</li> <li><b>operating</b> -- Not documented</li> <li><b>load</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object CpuInfoS390 (Since: 2.12)</b></dt> 
<dd>Additional information about a virtual S390 CPU</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpu-state</b> (<b>S390CpuState</b>) -- the virtual CPU's state</li> <li><b>dedicated</b> (<b>boolean</b>, <i>optional</i>) -- the virtual CPU's dedication (since 8.2)</li> <li><b>entitlement</b> (<b>S390CpuEntitlement</b>, <i>optional</i>) -- the virtual CPU's entitlement (since 8.2)</li>
</ul>
<dl> 
<dt><b>Object CpuInfoFast (Since: 2.12)</b></dt> 
<dd>Information about a virtual CPU</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpu-index</b> (<b>int</b>) -- index of the virtual CPU</li> <li><b>qom-type</b> (<b>string</b>) -- QOM type name of the CPU (since 10.1)</li> <li><b>qom-path</b> (<b>string</b>) -- path to the CPU object in the QOM tree</li> <li><b>thread-id</b> (<b>int</b>) -- ID of the underlying host thread</li> <li><b>props</b> (<b>CpuInstanceProperties</b>, <i>optional</i>) -- properties associated with a virtual CPU, e.g. the socket id</li> <li><b>target</b> (<b>SysEmuTarget</b>) -- the QEMU system emulation target, which determines which additional fields will be listed (since 3.0)</li> <li>When <b>target</b> is <b>s390x</b>: The members of <b>CpuInfoS390</b>.</li>
</ul>
<dl> 
<dt><b>Command query-cpus-fast (Since: 2.12)</b></dt> 
<dd>Return information about all virtual CPUs.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>CpuInfoFast</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-cpus-fast&quot; }
&lt;- { &quot;return&quot;: [
        {
            &quot;thread-id&quot;: 25627,
            &quot;props&quot;: {
                &quot;core-id&quot;: 0,
                &quot;thread-id&quot;: 0,
                &quot;socket-id&quot;: 0
            },
            &quot;qom-path&quot;: &quot;/machine/unattached/device[0]&quot;,
            &quot;target&quot;:&quot;x86_64&quot;,
            &quot;cpu-index&quot;: 0
        },
        {
            &quot;thread-id&quot;: 25628,
            &quot;props&quot;: {
                &quot;core-id&quot;: 0,
                &quot;thread-id&quot;: 0,
                &quot;socket-id&quot;: 1
            },
            &quot;qom-path&quot;: &quot;/machine/unattached/device[2]&quot;,
            &quot;target&quot;:&quot;x86_64&quot;,
            &quot;cpu-index&quot;: 1
        }
    ]
}
</pre>
<dl> 
<dt><b>Object CompatProperty (Since: 9.1)</b></dt> 
<dd>Property default values specific to a machine type, for use by scripts/compare-machine-types.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>qom-type</b> (<b>string</b>) -- name of the QOM type to which the default applies</li> <li><b>property</b> (<b>string</b>) -- name of its property to which the default applies</li> <li><b>value</b> (<b>string</b>) -- the default value (machine-specific default can overwrite the &quot;default&quot; default, to avoid this use -machine none)</li>
</ul>
<dl> 
<dt><b>Object MachineInfo (Since: 1.2)</b></dt> 
<dd>Information describing a machine.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the machine</li> <li><b>alias</b> (<b>string</b>, <i>optional</i>) -- an alias for the machine name</li> <li><b>is-default</b> (<b>boolean</b>, <i>optional</i>) -- whether the machine is default</li> <li><b>cpu-max</b> (<b>int</b>) -- maximum number of CPUs supported by the machine type (since 1.5)</li> <li><b>hotpluggable-cpus</b> (<b>boolean</b>) -- cpu hotplug via -device is supported (since 2.7)</li> <li><b>numa-mem-supported</b> (<b>boolean</b>) -- true if '-numa node,mem' option is supported by the machine type and false otherwise (since 4.1)</li> <li><b>deprecated</b> (<b>boolean</b>) -- if true, the machine type is deprecated and may be removed in future versions of QEMU according to the QEMU deprecation policy (since 4.1)</li> <li><b>default-cpu-type</b> (<b>string</b>, <i>optional</i>) -- default CPU model typename if none is requested via the -cpu argument. (since 4.2)</li> <li><b>default-ram-id</b> (<b>string</b>, <i>optional</i>) -- the default ID of initial RAM memory backend (since 5.2)</li> <li><b>acpi</b> (<b>boolean</b>) -- machine type supports ACPI (since 8.0)</li> <li><b>compat-props</b> (<b>[</b><b>CompatProperty</b><b>]</b>, <i>optional</i>) -- The machine type's compatibility properties. Only present when <b>query-machines</b> argument <b>compat-props</b> is true. (since 9.1)</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Member <b>compat-props</b> is experimental.</dd>
</dl>
<dl> 
<dt><b>Command query-machines (Since: 1.2)</b></dt> 
<dd>Return a list of supported machines</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>compat-props</b> (<b>boolean</b>, <i>optional</i>) -- if true, also return compatibility properties. (default: false) (since 9.1)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>MachineInfo</b><b>]</b></dd> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- Argument <b>compat-props</b> is experimental.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-machines&quot;, &quot;arguments&quot;: { &quot;compat-props&quot;: true } }
&lt;- { &quot;return&quot;: [
          {
             &quot;hotpluggable-cpus&quot;: true,
             &quot;name&quot;: &quot;pc-q35-6.2&quot;,
             &quot;compat-props&quot;: [
                  {
                     &quot;qom-type&quot;: &quot;virtio-mem&quot;,
                     &quot;property&quot;: &quot;unplugged-inaccessible&quot;,
                     &quot;value&quot;: &quot;off&quot;
                  }
              ],
              &quot;numa-mem-supported&quot;: false,
              &quot;default-cpu-type&quot;: &quot;qemu64-x86_64-cpu&quot;,
              &quot;cpu-max&quot;: 288,
              &quot;deprecated&quot;: false,
              &quot;default-ram-id&quot;: &quot;pc.ram&quot;
          },
          ...
   }
</pre>
<dl> 
<dt><b>Object CurrentMachineParams (Since: 4.0)</b></dt> 
<dd>Information describing the running machine parameters.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>wakeup-suspend-support</b> (<b>boolean</b>) -- true if the machine supports wake up from suspend</dd>
</dl>
<dl> 
<dt><b>Command query-current-machine (Since: 4.0)</b></dt> 
<dd>Return information on the current virtual machine.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>CurrentMachineParams</b></dd>
</dl>
<dl> 
<dt><b>Object QemuTargetInfo (Since: 1.2)</b></dt> 
<dd>Information on the target configuration built into the QEMU binary.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>arch</b> (<b>SysEmuTarget</b>) -- the target architecture</dd>
</dl>
<dl> 
<dt><b>Command query-target (Since: 1.2)</b></dt> 
<dd>Return information about the target for this QEMU</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>QemuTargetInfo</b></dd>
</dl>
<dl> 
<dt><b>Object UuidInfo (Since: 0.14)</b></dt> 
<dd>Guest UUID information (Universally Unique Identifier).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>UUID</b> (<b>string</b>) -- the UUID of the guest</dd>
</dl>
<p><b>Note:</b></p> <p>If no UUID was specified for the guest, the nil UUID (all zeroes) is returned.</p><dl> 
<dt><b>Command query-uuid (Since: 0.14)</b></dt> 
<dd>Query the guest UUID information.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>UuidInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-uuid&quot; }
&lt;- { &quot;return&quot;: { &quot;UUID&quot;: &quot;550e8400-e29b-41d4-a716-446655440000&quot; } }
</pre>
<dl> 
<dt><b>Object GuidInfo (Since: 2.9)</b></dt> 
<dd>GUID information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>guid</b> (<b>string</b>) -- the globally unique identifier</dd>
</dl>
<dl> 
<dt><b>Command query-vm-generation-id (Since: 2.9)</b></dt> 
<dd>Show Virtual Machine Generation ID</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>GuidInfo</b></dd>
</dl>
<dl> 
<dt><b>Command system_reset (Since: 0.14)</b></dt> 
<dd>Performs a hard reset of a guest.</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;system_reset&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command system_powerdown (Since: 0.14)</b></dt> 
<dd>Requests that a guest perform a powerdown operation. <p><b>Note:</b></p> </dd>
</dl> <p>A guest may or may not respond to this command. This command returning does not indicate that a guest has accepted the request or that it has shut down. Many guests will respond to this command by prompting the user in some way.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;system_powerdown&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command system_wakeup (Since: 1.1)</b></dt> 
<dd>Wake up guest from suspend. If the guest has wake-up from suspend support enabled (wakeup-suspend-support flag from <b>query-current-machine</b>), wake-up guest from suspend if the guest is in SUSPENDED state. Return an error otherwise. <p><b>Note:</b></p> </dd>
</dl> <p>Prior to 4.0, this command does nothing in case the guest isn't suspended.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;system_wakeup&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum LostTickPolicy (Since: 2.0)</b></dt> 
<dd>Policy for handling lost ticks in timer devices. Ticks end up getting lost when, for example, the guest is paused.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>discard</b> -- throw away the missed ticks and continue with future injection normally. The guest OS will see the timer jump ahead by a potentially quite significant amount all at once, as if the intervening chunk of time had simply not existed; needless to say, such a sudden jump can easily confuse a guest OS which is not specifically prepared to deal with it. Assuming the guest OS can deal correctly with the time jump, the time in the guest and in the host should now match.</li> <li><b>delay</b> -- continue to deliver ticks at the normal rate. The guest OS will not notice anything is amiss, as from its point of view time will have continued to flow normally. The time in the guest should now be behind the time in the host by exactly the amount of time during which ticks have been missed.</li> <li><b>slew</b> -- deliver ticks at a higher rate to catch up with the missed ticks. The guest OS will not notice anything is amiss, as from its point of view time will have continued to flow normally. Once the timer has managed to catch up with all the missing ticks, the time in the guest and in the host should match.</li>
</ul>
<dl> 
<dt><b>Command inject-nmi (Since: 0.14)</b></dt> 
<dd>Injects a Non-Maskable Interrupt into the default CPU (x86/s390) or all CPUs (ppc64). The command fails when the guest doesn't support injecting. <p><b>Note:</b></p> </dd>
</dl> <p>Prior to 2.1, this command was only supported for x86 and s390 VMs.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;inject-nmi&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum NumaOptionsType (Since: 2.1)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>node</b> -- NUMA nodes configuration</li> <li><b>dist</b> -- NUMA distance configuration (since 2.10)</li> <li><b>cpu</b> -- property based CPU(s) to node mapping (Since: 2.10)</li> <li><b>hmat-lb</b> -- memory latency and bandwidth information (Since: 5.0)</li> <li><b>hmat-cache</b> -- memory side cache information (Since: 5.0)</li>
</ul>
<dl> 
<dt><b>Object NumaOptions (Since: 2.1)</b></dt> 
<dd>A discriminated record of NUMA options. (for OptsVisitor)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>NumaOptionsType</b>) -- NUMA option type</li> <li>When <b>type</b> is <b>node</b>: The members of <b>NumaNodeOptions</b>.</li> <li>When <b>type</b> is <b>dist</b>: The members of <b>NumaDistOptions</b>.</li> <li>When <b>type</b> is <b>cpu</b>: The members of <b>NumaCpuOptions</b>.</li> <li>When <b>type</b> is <b>hmat-lb</b>: The members of <b>NumaHmatLBOptions</b>.</li> <li>When <b>type</b> is <b>hmat-cache</b>: The members of <b>NumaHmatCacheOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object NumaNodeOptions (Since: 2.1)</b></dt> 
<dd>Create a guest NUMA node. (for OptsVisitor)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>nodeid</b> (<b>int</b>, <i>optional</i>) -- NUMA node ID (increase by 1 from 0 if omitted)</li> <li><b>cpus</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- VCPUs belonging to this node (assign VCPUS round-robin if omitted)</li> <li><b>mem</b> (<b>int</b>, <i>optional</i>) -- memory size of this node; mutually exclusive with <b>memdev</b>. Equally divide total memory among nodes if both <b>mem</b> and <b>memdev</b> are omitted.</li> <li><b>memdev</b> (<b>string</b>, <i>optional</i>) -- memory backend object. If specified for one node, it must be specified for all nodes.</li> <li><b>initiator</b> (<b>int</b>, <i>optional</i>) -- defined in ACPI 6.3 Chapter 5.2.27.3 Table 5-145, points to the nodeid which has the memory controller responsible for this NUMA node. This field provides additional information as to the initiator node that is closest (as in directly attached) to this node, and therefore has the best performance (since 5.0)</li>
</ul>
<dl> 
<dt><b>Object NumaDistOptions (Since: 2.10)</b></dt> 
<dd>Set the distance between 2 NUMA nodes.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>src</b> (<b>int</b>) -- source NUMA node.</li> <li><b>dst</b> (<b>int</b>) -- destination NUMA node.</li> <li><b>val</b> (<b>int</b>) -- NUMA distance from source node to destination node. When a node is unreachable from another node, set the distance between them to 255.</li>
</ul>
<dl> 
<dt><b>Object CXLFixedMemoryWindowOptions (Since: 7.1)</b></dt> 
<dd>Create a CXL Fixed Memory Window</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>size</b> (<b>int</b>) -- Size of the Fixed Memory Window in bytes. Must be a multiple of 256MiB.</li> <li><b>interleave-granularity</b> (<b>int</b>, <i>optional</i>) -- Number of contiguous bytes for which accesses will go to a given interleave target. Accepted values [256, 512, 1k, 2k, 4k, 8k, 16k]</li> <li><b>targets</b> (<b>[</b><b>string</b><b>]</b>) -- Target root bridge IDs from -device ...,id=&lt;ID&gt; for each root bridge.</li>
</ul>
<dl> 
<dt><b>Object CXLFMWProperties (Since: 7.1)</b></dt> 
<dd>List of CXL Fixed Memory Windows.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>cxl-fmw</b> (<b>[</b><b>CXLFixedMemoryWindowOptions</b><b>]</b>) -- List of <b>CXLFixedMemoryWindowOptions</b></dd>
</dl>
<dl> 
<dt><b>Enum X86CPURegister32 (Since: 1.5)</b></dt> 
<dd>A X86 32-bit register</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>EAX</b> -- Not documented</li> <li><b>EBX</b> -- Not documented</li> <li><b>ECX</b> -- Not documented</li> <li><b>EDX</b> -- Not documented</li> <li><b>ESP</b> -- Not documented</li> <li><b>EBP</b> -- Not documented</li> <li><b>ESI</b> -- Not documented</li> <li><b>EDI</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object X86CPUFeatureWordInfo (Since: 1.5)</b></dt> 
<dd>Information about a X86 CPU feature word</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpuid-input-eax</b> (<b>int</b>) -- Input EAX value for CPUID instruction for that feature word</li> <li><b>cpuid-input-ecx</b> (<b>int</b>, <i>optional</i>) -- Input ECX value for CPUID instruction for that feature word</li> <li><b>cpuid-register</b> (<b>X86CPURegister32</b>) -- Output register containing the feature bits</li> <li><b>features</b> (<b>int</b>) -- value of output register, containing the feature bits</li>
</ul>
<dl> 
<dt><b>Object DummyForceArrays (Since: 2.5)</b></dt> 
<dd>Not used by QMP; hack to let us use X86CPUFeatureWordInfoList internally</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unused</b> (<b>[</b><b>X86CPUFeatureWordInfo</b><b>]</b>) -- Not documented</dd>
</dl>
<dl> 
<dt><b>Object NumaCpuOptions (Since: 2.10)</b></dt> 
<dd>Option &quot;-numa cpu&quot; overrides default cpu to node mapping. It accepts the same set of cpu properties as returned by <b>query-hotpluggable-cpus[].props</b>, where node-id could be used to override default node mapping.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>CpuInstanceProperties</b>.</dd>
</dl>
<dl> 
<dt><b>Enum HmatLBMemoryHierarchy (Since: 5.0)</b></dt> 
<dd>The memory hierarchy in the System Locality Latency and Bandwidth Information Structure of HMAT (Heterogeneous Memory Attribute Table) <p>For more information about <b>HmatLBMemoryHierarchy</b>, see chapter 5.2.27.4: Table 5-146: Field &quot;Flags&quot; of ACPI 6.3 spec.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>memory</b> -- the structure represents the memory performance</li> <li><b>first-level</b> -- first level of memory side cache</li> <li><b>second-level</b> -- second level of memory side cache</li> <li><b>third-level</b> -- third level of memory side cache</li>
</ul>
<dl> 
<dt><b>Enum HmatLBDataType (Since: 5.0)</b></dt> 
<dd>Data type in the System Locality Latency and Bandwidth Information Structure of HMAT (Heterogeneous Memory Attribute Table) <p>For more information about <b>HmatLBDataType</b>, see chapter 5.2.27.4: Table 5-146: Field &quot;Data Type&quot; of ACPI 6.3 spec.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>access-latency</b> -- access latency (nanoseconds)</li> <li><b>read-latency</b> -- read latency (nanoseconds)</li> <li><b>write-latency</b> -- write latency (nanoseconds)</li> <li><b>access-bandwidth</b> -- access bandwidth (Bytes per second)</li> <li><b>read-bandwidth</b> -- read bandwidth (Bytes per second)</li> <li><b>write-bandwidth</b> -- write bandwidth (Bytes per second)</li>
</ul>
<dl> 
<dt><b>Object NumaHmatLBOptions (Since: 5.0)</b></dt> 
<dd>Set the system locality latency and bandwidth information between Initiator and Target proximity Domains. <p>For more information about <b>NumaHmatLBOptions</b>, see chapter 5.2.27.4: Table 5-146 of ACPI 6.3 spec.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>initiator</b> (<b>int</b>) -- the Initiator Proximity Domain.</li> <li><b>target</b> (<b>int</b>) -- the Target Proximity Domain.</li> <li><b>hierarchy</b> (<b>HmatLBMemoryHierarchy</b>) -- the Memory Hierarchy. Indicates the performance of memory or side cache.</li> <li><b>data-type</b> (<b>HmatLBDataType</b>) -- presents the type of data, access/read/write latency or hit latency.</li> <li><b>latency</b> (<b>int</b>, <i>optional</i>) -- the value of latency from <b>initiator</b> to <b>target</b> proximity domain, the latency unit is &quot;ns(nanosecond)&quot;.</li> <li><b>bandwidth</b> (<b>int</b>, <i>optional</i>) -- the value of bandwidth between <b>initiator</b> and <b>target</b> proximity domain, the bandwidth unit is &quot;Bytes per second&quot;.</li>
</ul>
<dl> 
<dt><b>Enum HmatCacheAssociativity (Since: 5.0)</b></dt> 
<dd>Cache associativity in the Memory Side Cache Information Structure of HMAT <p>For more information of <b>HmatCacheAssociativity</b>, see chapter 5.2.27.5: Table 5-147 of ACPI 6.3 spec.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- None (no memory side cache in this proximity domain, or cache associativity unknown)</li> <li><b>direct</b> -- Direct Mapped</li> <li><b>complex</b> -- Complex Cache Indexing (implementation specific)</li>
</ul>
<dl> 
<dt><b>Enum HmatCacheWritePolicy (Since: 5.0)</b></dt> 
<dd>Cache write policy in the Memory Side Cache Information Structure of HMAT <p>For more information of <b>HmatCacheWritePolicy</b>, see chapter 5.2.27.5: Table 5-147: Field &quot;Cache Attributes&quot; of ACPI 6.3 spec.</p> </dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- None (no memory side cache in this proximity domain, or cache write policy unknown)</li> <li><b>write-back</b> -- Write Back (WB)</li> <li><b>write-through</b> -- Write Through (WT)</li>
</ul>
<dl> 
<dt><b>Object NumaHmatCacheOptions (Since: 5.0)</b></dt> 
<dd>Set the memory side cache information for a given memory domain. <p>For more information of <b>NumaHmatCacheOptions</b>, see chapter 5.2.27.5: Table 5-147: Field &quot;Cache Attributes&quot; of ACPI 6.3 spec.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node-id</b> (<b>int</b>) -- the memory proximity domain to which the memory belongs.</li> <li><b>size</b> (<b>int</b>) -- the size of memory side cache in bytes.</li> <li><b>level</b> (<b>int</b>) -- the cache level described in this structure.</li> <li><b>associativity</b> (<b>HmatCacheAssociativity</b>) -- the cache associativity, none/direct-mapped/complex(complex cache indexing).</li> <li><b>policy</b> (<b>HmatCacheWritePolicy</b>) -- the write policy, none/write-back/write-through.</li> <li><b>line</b> (<b>int</b>) -- the cache line size in bytes.</li>
</ul>
<dl> 
<dt><b>Command memsave (Since: 0.14)</b></dt> 
<dd>Save a portion of guest memory to a file.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>val</b> (<b>int</b>) -- the virtual address of the guest to start from</li> <li><b>size</b> (<b>int</b>) -- the size of memory region to save</li> <li><b>filename</b> (<b>string</b>) -- the file to save the memory to as binary data</li> <li><b>cpu-index</b> (<b>int</b>, <i>optional</i>) -- the index of the virtual CPU to use for translating the virtual address (defaults to CPU 0)</li>
</ul>
<p><b>Caution:</b></p> <p>Errors were not reliably returned until 1.1.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;memsave&quot;,
     &quot;arguments&quot;: { &quot;val&quot;: 10,
                    &quot;size&quot;: 100,
                    &quot;filename&quot;: &quot;/tmp/virtual-mem-dump&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command pmemsave (Since: 0.14)</b></dt> 
<dd>Save a portion of guest physical memory to a file.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>val</b> (<b>int</b>) -- the physical address of the guest to start from</li> <li><b>size</b> (<b>int</b>) -- the size of memory region to save</li> <li><b>filename</b> (<b>string</b>) -- the file to save the memory to as binary data</li>
</ul>
<p><b>Caution:</b></p> <p>Errors were not reliably returned until 1.1.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;pmemsave&quot;,
     &quot;arguments&quot;: { &quot;val&quot;: 10,
                    &quot;size&quot;: 100,
                    &quot;filename&quot;: &quot;/tmp/physical-mem-dump&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object Memdev (Since: 2.1)</b></dt> 
<dd>Information about memory backend</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- backend's ID if backend has 'id' property (since 2.9)</li> <li><b>size</b> (<b>int</b>) -- memory backend size</li> <li><b>merge</b> (<b>boolean</b>) -- whether memory merge support is enabled</li> <li><b>dump</b> (<b>boolean</b>) -- whether memory backend's memory is included in a core dump</li> <li><b>prealloc</b> (<b>boolean</b>) -- whether memory was preallocated</li> <li><b>share</b> (<b>boolean</b>) -- whether memory is private to QEMU or shared (since 6.1)</li> <li><b>reserve</b> (<b>boolean</b>, <i>optional</i>) -- whether swap space (or huge pages) was reserved if applicable. This corresponds to the user configuration and not the actual behavior implemented in the OS to perform the reservation. For example, Linux will never reserve swap space for shared file mappings. (since 6.1)</li> <li><b>host-nodes</b> (<b>[</b><b>int</b><b>]</b>) -- host nodes for its memory policy</li> <li><b>policy</b> (<b>HostMemPolicy</b>) -- memory policy of memory backend</li>
</ul>
<dl> 
<dt><b>Command query-memdev (Since: 2.1)</b></dt> 
<dd>Return information for all memory backends.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>Memdev</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-memdev&quot; }
&lt;- { &quot;return&quot;: [
       {
         &quot;id&quot;: &quot;mem1&quot;,
         &quot;size&quot;: 536870912,
         &quot;merge&quot;: false,
         &quot;dump&quot;: true,
         &quot;prealloc&quot;: false,
         &quot;share&quot;: false,
         &quot;host-nodes&quot;: [0, 1],
         &quot;policy&quot;: &quot;bind&quot;
       },
       {
         &quot;size&quot;: 536870912,
         &quot;merge&quot;: false,
         &quot;dump&quot;: true,
         &quot;prealloc&quot;: true,
         &quot;share&quot;: false,
         &quot;host-nodes&quot;: [2, 3],
         &quot;policy&quot;: &quot;preferred&quot;
       }
     ]
   }
</pre>
<dl> 
<dt><b>Object CpuInstanceProperties (Since: 2.7)</b></dt> 
<dd>Properties identifying a CPU. <p>Which members are optional and which mandatory depends on the architecture and board.</p> <p>For s390x see CPU topology on s390x &lt;#cpu-topology-s390x&gt;.</p> <p>The ids other than the node-id specify the position of the CPU within the CPU topology (as defined by the machine property &quot;smp&quot;, thus see also type <b>SMPConfiguration</b>)</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node-id</b> (<b>int</b>, <i>optional</i>) -- NUMA node ID the CPU belongs to</li> <li><b>drawer-id</b> (<b>int</b>, <i>optional</i>) -- drawer number within CPU topology the CPU belongs to (since 8.2)</li> <li><b>book-id</b> (<b>int</b>, <i>optional</i>) -- book number within parent container the CPU belongs to (since 8.2)</li> <li><b>socket-id</b> (<b>int</b>, <i>optional</i>) -- socket number within parent container the CPU belongs to</li> <li><b>die-id</b> (<b>int</b>, <i>optional</i>) -- die number within the parent container the CPU belongs to (since 4.1)</li> <li><b>cluster-id</b> (<b>int</b>, <i>optional</i>) -- cluster number within the parent container the CPU belongs to (since 7.1)</li> <li><b>module-id</b> (<b>int</b>, <i>optional</i>) -- module number within the parent container the CPU belongs to (since 9.1)</li> <li><b>core-id</b> (<b>int</b>, <i>optional</i>) -- core number within the parent container the CPU belongs to</li> <li><b>thread-id</b> (<b>int</b>, <i>optional</i>) -- thread number within the core the CPU belongs to</li>
</ul>
<dl> 
<dt><b>Object HotpluggableCPU (Since: 2.7)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>string</b>) -- CPU object type for usage with <b>device_add</b> command</li> <li><b>props</b> (<b>CpuInstanceProperties</b>) -- list of properties to pass for hotplugging a CPU with <b>device_add</b></li> <li><b>vcpus-count</b> (<b>int</b>) -- number of logical VCPU threads <b>HotpluggableCPU</b> provides</li> <li><b>qom-path</b> (<b>string</b>, <i>optional</i>) -- link to existing CPU object if CPU is present or omitted if CPU is not present.</li>
</ul>
<p><b>Note:</b></p> <p>Management should be prepared to pass through additional properties with <b>device_add</b>.</p><dl> 
<dt><b>Command query-hotpluggable-cpus (Since: 2.7)</b></dt> 

</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>HotpluggableCPU</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 
<dd> <p>For pseries machine type started with <b>-smp 2,cores=2,maxcpus=4 -cpu POWER8</b>:</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-hotpluggable-cpus&quot; }
&lt;- {&quot;return&quot;: [
     { &quot;props&quot;: { &quot;core-id&quot;: 8 }, &quot;type&quot;: &quot;POWER8-spapr-cpu-core&quot;,
       &quot;vcpus-count&quot;: 1 },
     { &quot;props&quot;: { &quot;core-id&quot;: 0 }, &quot;type&quot;: &quot;POWER8-spapr-cpu-core&quot;,
       &quot;vcpus-count&quot;: 1, &quot;qom-path&quot;: &quot;/machine/unattached/device[0]&quot;}
   ]}
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>For pc machine type started with <b>-smp 1,maxcpus=2</b>:</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-hotpluggable-cpus&quot; }
&lt;- {&quot;return&quot;: [
     {
        &quot;type&quot;: &quot;qemu64-x86_64-cpu&quot;, &quot;vcpus-count&quot;: 1,
        &quot;props&quot;: {&quot;core-id&quot;: 0, &quot;socket-id&quot;: 1, &quot;thread-id&quot;: 0}
     },
     {
        &quot;qom-path&quot;: &quot;/machine/unattached/device[0]&quot;,
        &quot;type&quot;: &quot;qemu64-x86_64-cpu&quot;, &quot;vcpus-count&quot;: 1,
        &quot;props&quot;: {&quot;core-id&quot;: 0, &quot;socket-id&quot;: 0, &quot;thread-id&quot;: 0}
     }
   ]}
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>For s390x-virtio-ccw machine type started with <b>-smp 1,maxcpus=2 -cpu qemu</b>:</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-hotpluggable-cpus&quot; }
&lt;- {&quot;return&quot;: [
     {
        &quot;type&quot;: &quot;qemu-s390x-cpu&quot;, &quot;vcpus-count&quot;: 1,
        &quot;props&quot;: { &quot;core-id&quot;: 1 }
     },
     {
        &quot;qom-path&quot;: &quot;/machine/unattached/device[0]&quot;,
        &quot;type&quot;: &quot;qemu-s390x-cpu&quot;, &quot;vcpus-count&quot;: 1,
        &quot;props&quot;: { &quot;core-id&quot;: 0 }
     }
   ]}
</pre>
<dl> 
<dt><b>Command set-numa-node (Since: 3.0)</b></dt> 
<dd>Runtime equivalent of '-numa' CLI option, available at preconfigure stage to configure numa mapping before initializing machine.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>NumaOptions</b>.</dd>
</dl>
<dl> 
<dt><b>Command balloon (Since: 0.14)</b></dt> 
<dd>Request the balloon driver to change its balloon size.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>value</b> (<b>int</b>) -- <p>the target logical size of the VM in bytes. We can deduce the size of the balloon using this formula:</p> </dd>
</dl> <p>logical_vm_size = vm_ram_size - balloon_size</p><p>From it we have: balloon_size = vm_ram_size - <b>value</b></p>

<dl> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If the balloon driver is enabled but not functional because the KVM kernel module cannot support it, KVMMissingCap</li> <li>If no balloon device is present, DeviceNotActive</li>
</ul>

<p><b>Note:</b></p> <p>This command just issues a request to the guest. When it returns, the balloon size may not have changed. A guest can change the balloon size independent of this command.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;balloon&quot;, &quot;arguments&quot;: { &quot;value&quot;: 536870912 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<p>With a 2.5GiB guest this command inflated the ballon to 3GiB.</p>
<dl> 
<dt><b>Object BalloonInfo (Since: 0.14)</b></dt> 
<dd>Information about the guest balloon device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>actual</b> (<b>int</b>) -- the logical size of the VM in bytes. Formula used: logical_vm_size = vm_ram_size - balloon_size</dd>
</dl>
<dl> 
<dt><b>Command query-balloon (Since: 0.14)</b></dt> 
<dd>Return information about the balloon device.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>BalloonInfo</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If the balloon driver is enabled but not functional because the KVM kernel module cannot support it, KVMMissingCap</li> <li>If no balloon device is present, DeviceNotActive</li>
</ul>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-balloon&quot; }
&lt;- { &quot;return&quot;: {
         &quot;actual&quot;: 1073741824
      }
   }
</pre>
<dl> 
<dt><b>Event BALLOON_CHANGE (Since: 1.2)</b></dt> 
<dd>Emitted when the guest changes the actual BALLOON level. This value is equivalent to the <b>actual</b> field return by the <b>query-balloon</b> command</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>actual</b> (<b>int</b>) -- the logical size of the VM in bytes. Formula used: logical_vm_size = vm_ram_size - balloon_size</dd>
</dl>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;BALLOON_CHANGE&quot;,
     &quot;data&quot;: { &quot;actual&quot;: 944766976 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267020223, &quot;microseconds&quot;: 435656 } }
</pre>
<dl> 
<dt><b>Object HvBalloonInfo (Since: 8.2)</b></dt> 
<dd>hv-balloon guest-provided memory status information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>committed</b> (<b>int</b>) -- the amount of memory in use inside the guest plus the amount of the memory unusable inside the guest (ballooned out, offline, etc.)</li> <li><b>available</b> (<b>int</b>) -- the amount of the memory inside the guest available for new allocations (&quot;free&quot;)</li>
</ul>
<dl> 
<dt><b>Command query-hv-balloon-status-report (Since: 8.2)</b></dt> 
<dd>Return the hv-balloon driver data contained in the last received &quot;STATUS&quot; message from the guest.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>HvBalloonInfo</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If no hv-balloon device is present, guest memory status reporting is not enabled or no guest memory status report received yet, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-hv-balloon-status-report&quot; }
&lt;- { &quot;return&quot;: {
         &quot;committed&quot;: 816640000,
         &quot;available&quot;: 3333054464
      }
   }
</pre>
<dl> 
<dt><b>Event HV_BALLOON_STATUS_REPORT (Since: 8.2)</b></dt> 
<dd>Emitted when the hv-balloon driver receives a &quot;STATUS&quot; message from the guest. <p><b>Note:</b></p> </dd>
</dl> <p>This event is rate-limited.</p>
<dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>HvBalloonInfo</b>.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;HV_BALLOON_STATUS_REPORT&quot;,
     &quot;data&quot;: { &quot;committed&quot;: 816640000, &quot;available&quot;: 3333054464 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1600295492, &quot;microseconds&quot;: 661044 } }
</pre>
<dl> 
<dt><b>Object MemoryInfo (Since: 2.11)</b></dt> 
<dd>Actual memory information in bytes.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>base-memory</b> (<b>int</b>) -- size of &quot;base&quot; memory specified with command line option -m.</li> <li><b>plugged-memory</b> (<b>int</b>, <i>optional</i>) -- size of memory that can be hot-unplugged. This field is omitted if target doesn't support memory hotplug (i.e. CONFIG_MEM_DEVICE not defined at build time).</li>
</ul>
<dl> 
<dt><b>Command query-memory-size-summary (Since: 2.11)</b></dt> 
<dd>Return the amount of initially allocated and present hotpluggable (if enabled) memory in bytes.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>MemoryInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-memory-size-summary&quot; }
&lt;- { &quot;return&quot;: { &quot;base-memory&quot;: 4294967296, &quot;plugged-memory&quot;: 0 } }
</pre>
<dl> 
<dt><b>Object PCDIMMDeviceInfo (Since: 2.1)</b></dt> 
<dd>PCDIMMDevice state information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- device's ID</li> <li><b>addr</b> (<b>int</b>) -- physical address, where device is mapped</li> <li><b>size</b> (<b>int</b>) -- size of memory that the device provides</li> <li><b>slot</b> (<b>int</b>) -- slot number at which device is plugged in</li> <li><b>node</b> (<b>int</b>) -- NUMA node number where device is plugged in</li> <li><b>memdev</b> (<b>string</b>) -- memory backend linked with device</li> <li><b>hotplugged</b> (<b>boolean</b>) -- true if device was hotplugged</li> <li><b>hotpluggable</b> (<b>boolean</b>) -- true if device if could be added/removed while machine is running</li>
</ul>
<dl> 
<dt><b>Object VirtioPMEMDeviceInfo (Since: 4.1)</b></dt> 
<dd>VirtioPMEM state information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- device's ID</li> <li><b>memaddr</b> (<b>int</b>) -- physical address in memory, where device is mapped</li> <li><b>size</b> (<b>int</b>) -- size of memory that the device provides</li> <li><b>memdev</b> (<b>string</b>) -- memory backend linked with device</li>
</ul>
<dl> 
<dt><b>Object VirtioMEMDeviceInfo (Since: 5.1)</b></dt> 
<dd>VirtioMEMDevice state information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- device's ID</li> <li><b>memaddr</b> (<b>int</b>) -- physical address in memory, where device is mapped</li> <li><b>requested-size</b> (<b>int</b>) -- the user requested size of the device</li> <li><b>size</b> (<b>int</b>) -- the (current) size of memory that the device provides</li> <li><b>max-size</b> (<b>int</b>) -- the maximum size of memory that the device can provide</li> <li><b>block-size</b> (<b>int</b>) -- the block size of memory that the device provides</li> <li><b>node</b> (<b>int</b>) -- NUMA node number where device is assigned to</li> <li><b>memdev</b> (<b>string</b>) -- memory backend linked with the region</li>
</ul>
<dl> 
<dt><b>Object SgxEPCDeviceInfo (Since: 6.2)</b></dt> 
<dd>Sgx EPC state information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- device's ID</li> <li><b>memaddr</b> (<b>int</b>) -- physical address in memory, where device is mapped</li> <li><b>size</b> (<b>int</b>) -- size of memory that the device provides</li> <li><b>memdev</b> (<b>string</b>) -- memory backend linked with device</li> <li><b>node</b> (<b>int</b>) -- the numa node (Since: 7.0)</li>
</ul>
<dl> 
<dt><b>Object HvBalloonDeviceInfo (Since: 8.2)</b></dt> 
<dd>hv-balloon provided memory state information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- device's ID</li> <li><b>memaddr</b> (<b>int</b>, <i>optional</i>) -- physical address in memory, where device is mapped</li> <li><b>max-size</b> (<b>int</b>) -- the maximum size of memory that the device can provide</li> <li><b>memdev</b> (<b>string</b>, <i>optional</i>) -- memory backend linked with device</li>
</ul>
<dl> 
<dt><b>Enum MemoryDeviceInfoKind (Since: 2.1)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>nvdimm</b> -- since 2.12</li> <li><b>virtio-pmem</b> -- since 4.1</li> <li><b>virtio-mem</b> -- since 5.1</li> <li><b>sgx-epc</b> -- since 6.2.</li> <li><b>hv-balloon</b> -- since 8.2.</li> <li><b>dimm</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object PCDIMMDeviceInfoWrapper (Since: 2.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>PCDIMMDeviceInfo</b>) -- PCDIMMDevice state information</dd>
</dl>
<dl> 
<dt><b>Object VirtioPMEMDeviceInfoWrapper (Since: 2.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>VirtioPMEMDeviceInfo</b>) -- VirtioPMEM state information</dd>
</dl>
<dl> 
<dt><b>Object VirtioMEMDeviceInfoWrapper (Since: 2.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>VirtioMEMDeviceInfo</b>) -- VirtioMEMDevice state information</dd>
</dl>
<dl> 
<dt><b>Object SgxEPCDeviceInfoWrapper (Since: 6.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>SgxEPCDeviceInfo</b>) -- Sgx EPC state information</dd>
</dl>
<dl> 
<dt><b>Object HvBalloonDeviceInfoWrapper (Since: 8.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>HvBalloonDeviceInfo</b>) -- hv-balloon provided memory state information</dd>
</dl>
<dl> 
<dt><b>Object MemoryDeviceInfo (Since: 2.1)</b></dt> 
<dd>Union containing information about a memory device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>MemoryDeviceInfoKind</b>) -- memory device type</li> <li>When <b>type</b> is <b>dimm</b>: The members of <b>PCDIMMDeviceInfoWrapper</b>.</li> <li>When <b>type</b> is <b>nvdimm</b>: The members of <b>PCDIMMDeviceInfoWrapper</b>.</li> <li>When <b>type</b> is <b>virtio-pmem</b>: The members of <b>VirtioPMEMDeviceInfoWrapper</b>.</li> <li>When <b>type</b> is <b>virtio-mem</b>: The members of <b>VirtioMEMDeviceInfoWrapper</b>.</li> <li>When <b>type</b> is <b>sgx-epc</b>: The members of <b>SgxEPCDeviceInfoWrapper</b>.</li> <li>When <b>type</b> is <b>hv-balloon</b>: The members of <b>HvBalloonDeviceInfoWrapper</b>.</li>
</ul>
<dl> 
<dt><b>Object SgxEPC (Since: 6.2)</b></dt> 
<dd>Sgx EPC cmdline information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>memdev</b> (<b>string</b>) -- memory backend linked with device</li> <li><b>node</b> (<b>int</b>) -- the numa node (Since: 7.0)</li>
</ul>
<dl> 
<dt><b>Object SgxEPCProperties (Since: 6.2)</b></dt> 
<dd>SGX properties of machine types.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>sgx-epc</b> (<b>[</b><b>SgxEPC</b><b>]</b>) -- list of ids of memory-backend-epc objects.</dd>
</dl>
<dl> 
<dt><b>Command query-memory-devices (Since: 2.1)</b></dt> 
<dd>Lists available memory devices and their state</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>MemoryDeviceInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-memory-devices&quot; }
&lt;- { &quot;return&quot;: [ { &quot;data&quot;:
                      { &quot;addr&quot;: 5368709120,
                        &quot;hotpluggable&quot;: true,
                        &quot;hotplugged&quot;: true,
                        &quot;id&quot;: &quot;d1&quot;,
                        &quot;memdev&quot;: &quot;/objects/memX&quot;,
                        &quot;node&quot;: 0,
                        &quot;size&quot;: 1073741824,
                        &quot;slot&quot;: 0},
                   &quot;type&quot;: &quot;dimm&quot;
                 } ] }
</pre>
<dl> 
<dt><b>Event MEMORY_DEVICE_SIZE_CHANGE (Since: 5.1)</b></dt> 
<dd>Emitted when the size of a memory device changes. Only emitted for memory devices that can actually change the size (e.g., virtio-mem due to guest action).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>, <i>optional</i>) -- device's ID</li> <li><b>size</b> (<b>int</b>) -- the new size of memory that the device provides</li> <li><b>qom-path</b> (<b>string</b>) -- path to the device object in the QOM tree (since 6.2)</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;MEMORY_DEVICE_SIZE_CHANGE&quot;,
     &quot;data&quot;: { &quot;id&quot;: &quot;vm0&quot;, &quot;size&quot;: 1073741824,
               &quot;qom-path&quot;: &quot;/machine/unattached/device[2]&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1588168529, &quot;microseconds&quot;: 201316 } }
</pre>
<dl> 
<dt><b>Object BootConfiguration (Since: 7.1)</b></dt> 
<dd>Schema for virtual machine boot configuration.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>order</b> (<b>string</b>, <i>optional</i>) -- Boot order (a=floppy, c=hard disk, d=CD-ROM, n=network)</li> <li><b>once</b> (<b>string</b>, <i>optional</i>) -- Boot order to apply on first boot</li> <li><b>menu</b> (<b>boolean</b>, <i>optional</i>) -- Whether to show a boot menu</li> <li><b>splash</b> (<b>string</b>, <i>optional</i>) -- The name of the file to be passed to the firmware as logo picture, if <b>menu</b> is true.</li> <li><b>splash-time</b> (<b>int</b>, <i>optional</i>) -- How long to show the logo picture, in milliseconds</li> <li><b>reboot-timeout</b> (<b>int</b>, <i>optional</i>) -- Timeout before guest reboots after boot fails</li> <li><b>strict</b> (<b>boolean</b>, <i>optional</i>) -- Whether to attempt booting from devices not included in the boot order</li>
</ul>
<dl> 
<dt><b>Object SMPConfiguration (Since: 6.1)</b></dt> 
<dd>Schema for CPU topology configuration. A missing value lets QEMU figure out a suitable value based on the ones that are provided. <p>The members other than <b>cpus</b> and <b>maxcpus</b> define a topology of containers.</p> <p>The ordering from highest/coarsest to lowest/finest is: <b>drawers</b>, <b>books</b>, <b>sockets</b>, <b>dies</b>, <b>clusters</b>, <b>cores</b>, <b>threads</b>.</p> <p>Different architectures support different subsets of topology containers.</p> <p>For example, s390x does not have clusters and dies, and the socket is the parent container of cores.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>cpus</b> (<b>int</b>, <i>optional</i>) -- number of virtual CPUs in the virtual machine</li> <li><b>maxcpus</b> (<b>int</b>, <i>optional</i>) -- maximum number of hotpluggable virtual CPUs in the virtual machine</li> <li><b>drawers</b> (<b>int</b>, <i>optional</i>) -- number of drawers in the CPU topology (since 8.2)</li> <li><b>books</b> (<b>int</b>, <i>optional</i>) -- number of books in the CPU topology (since 8.2)</li> <li><b>sockets</b> (<b>int</b>, <i>optional</i>) -- number of sockets per parent container</li> <li><b>dies</b> (<b>int</b>, <i>optional</i>) -- number of dies per parent container</li> <li><b>clusters</b> (<b>int</b>, <i>optional</i>) -- number of clusters per parent container (since 7.0)</li> <li><b>modules</b> (<b>int</b>, <i>optional</i>) -- number of modules per parent container (since 9.1)</li> <li><b>cores</b> (<b>int</b>, <i>optional</i>) -- number of cores per parent container</li> <li><b>threads</b> (<b>int</b>, <i>optional</i>) -- number of threads per core</li>
</ul>
<dl> 
<dt><b>Command x-query-irq (Since: 6.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Query interrupt statistics</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- interrupt statistics</dd>
</dl>
<dl> 
<dt><b>Command x-query-jit (Since: 6.2)</b></dt> 
<dd>This command is unstable/experimental.<i>Availability</i>: <b>CONFIG_TCG</b> <p>Query TCG compiler statistics</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- TCG compiler statistics</dd>
</dl>
<dl> 
<dt><b>Command x-query-numa (Since: 6.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Query NUMA topology information</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- topology information</dd>
</dl>
<dl> 
<dt><b>Command x-query-ramblock (Since: 6.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Query system ramblock information</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- system ramblock information</dd>
</dl>
<dl> 
<dt><b>Command x-query-roms (Since: 6.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Query information on the registered ROMS</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- registered ROMs</dd>
</dl>
<dl> 
<dt><b>Command x-query-usb (Since: 6.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Query information on the USB devices</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- USB device information</dd>
</dl>
<dl> 
<dt><b>Enum SmbiosEntryPointType (Since: 7.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>32</b> -- SMBIOS version 2.1 (32-bit) Entry Point</li> <li><b>64</b> -- SMBIOS version 3.0 (64-bit) Entry Point</li> <li><b>auto</b> -- Either 2.x or 3.x SMBIOS version, 2.x if configuration can be described by it and 3.x otherwise (since: 9.0)</li>
</ul>
<dl> 
<dt><b>Object MemorySizeConfiguration (Since: 7.1)</b></dt> 
<dd>Schema for memory size configuration.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>size</b> (<b>int</b>, <i>optional</i>) -- memory size in bytes</li> <li><b>max-size</b> (<b>int</b>, <i>optional</i>) -- maximum hotpluggable memory size in bytes</li> <li><b>slots</b> (<b>int</b>, <i>optional</i>) -- number of available memory slots for hotplug</li>
</ul>
<dl> 
<dt><b>Command dumpdtb (Since: 7.2)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_FDT</b> <p>Save the FDT in dtb format.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>filename</b> (<b>string</b>) -- name of the dtb file to be created</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;dumpdtb&quot; }
     &quot;arguments&quot;: { &quot;filename&quot;: &quot;fdt.dtb&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command x-query-interrupt-controllers (Since: 9.1)</b></dt> 
<dd>This command is unstable/experimental. <p>Query information on interrupt controller devices</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>HumanReadableText</b> -- Interrupt controller devices information</dd>
</dl>
<dl> 
<dt><b>Object FirmwareLog (Since: 10.2)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>version</b> (<b>string</b>, <i>optional</i>) -- Firmware version.</li> <li><b>log</b> (<b>string</b>) -- Firmware debug log, in base64 encoding. First and last log line might be incomplete.</li>
</ul>
<dl> 
<dt><b>Command query-firmware-log (Since: 10.2)</b></dt> 
<dd>Find firmware memory log buffer in guest memory, return content.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>max-size</b> (<b>int</b>, <i>optional</i>) -- limit the amount of log data returned. Up to 1 MiB of log data is allowed. In case the amount of log data is larger than <b>max-size</b> the tail of the log is returned.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>FirmwareLog</b></dd>
</dl>
<dl> 
<dt><b>Command dump-skeys (Since: 2.5)</b></dt> 
<dd>Dump the storage keys for an s390x guest</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>filename</b> (<b>string</b>) -- the path to the file to dump to</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;dump-skeys&quot;,
     &quot;arguments&quot;: { &quot;filename&quot;: &quot;/tmp/skeys&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object CpuModelInfo (Since: 2.8)</b></dt> 
<dd>Virtual CPU model. <p>A CPU model consists of the name of a CPU definition, to which delta changes are applied (e.g. features added/removed). Most magic values that an architecture might require should be hidden behind the name. However, if required, architectures can expose relevant properties.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the CPU definition the model is based on</li> <li><b>props</b> (<b>value</b>, <i>optional</i>) -- a dictionary of QOM properties to be applied</li>
</ul>
<dl> 
<dt><b>Enum CpuModelExpansionType (Since: 2.8)</b></dt> 
<dd>An enumeration of CPU model expansion types.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>static</b> -- Expand to a static CPU model, a combination of a static base model name and property delta changes. As the static base model will never change, the expanded CPU model will be the same, independent of QEMU version, machine type, machine options, and accelerator options. Therefore, the resulting model can be used by tooling without having to specify a compatibility machine - e.g. when displaying the &quot;host&quot; model. The <b>static</b> CPU models are migration-safe.</li> <li><b>full</b> -- Expand all properties. The produced model is not guaranteed to be migration-safe, but allows tooling to get an insight and work with model details.</li>
</ul>
<p><b>Note:</b></p> <p>When a non-migration-safe CPU model is expanded in static mode, some features enabled by the CPU model may be omitted, because they can't be implemented by a static CPU model definition (e.g. cache info passthrough and PMU passthrough in x86). If you need an accurate representation of the features enabled by a non-migration-safe CPU model, use <b>full</b>. If you need a static representation that will keep ABI compatibility even when changing QEMU version or machine-type, use <b>static</b> (but keep in mind that some features may be omitted).</p><dl> 
<dt><b>Enum CpuModelCompareResult (Since: 2.8)</b></dt> 
<dd>An enumeration of CPU model comparison results. The result is usually calculated using e.g. CPU features or CPU generations.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>incompatible</b> -- If model A is incompatible to model B, model A is not guaranteed to run where model B runs and the other way around.</li> <li><b>identical</b> -- If model A is identical to model B, model A is guaranteed to run where model B runs and the other way around.</li> <li><b>superset</b> -- If model A is a superset of model B, model B is guaranteed to run where model A runs. There are no guarantees about the other way.</li> <li><b>subset</b> -- If model A is a subset of model B, model A is guaranteed to run where model B runs. There are no guarantees about the other way.</li>
</ul>
<dl> 
<dt><b>Object CpuModelBaselineInfo (Since: 2.8)</b></dt> 
<dd>The result of a CPU model baseline.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>model</b> (<b>CpuModelInfo</b>) -- the baselined <b>CpuModelInfo</b>.</dd>
</dl>
<dl> 
<dt><b>Object CpuModelCompareInfo (Since: 2.8)</b></dt> 
<dd>The result of a CPU model comparison.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>result</b> (<b>CpuModelCompareResult</b>) -- The result of the compare operation.</li> <li><b>responsible-properties</b> (<b>[</b><b>string</b><b>]</b>) -- List of properties that led to the comparison result not being identical.</li>
</ul>
<p><b>responsible-properties</b> is a list of QOM property names that led to both CPUs not being detected as identical. For identical models, this list is empty. If a QOM property is read-only, that means there's no known way to make the CPU models identical. If the special property name &quot;type&quot; is included, the models are by definition not identical and cannot be made identical.</p><dl> 
<dt><b>Command query-cpu-model-comparison (Since: 2.8)</b></dt> 
<dd>Compares two CPU models, <b>modela</b> and <b>modelb</b>, returning how they compare in a specific configuration. The results indicates how both models compare regarding runnability. This result can be used by tooling to make decisions if a certain CPU model will run in a certain configuration or if a compatible CPU model has to be created by baselining. <p>Usually, a CPU model is compared against the maximum possible CPU model of a certain configuration (e.g. the &quot;host&quot; model for KVM). If that CPU model is identical or a subset, it will run in that configuration.</p> <p>The result returned by this command may be affected by:</p> </dd>
</dl> <ul> <li>QEMU version: CPU models may look different depending on the QEMU version. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>machine-type: CPU model may look different depending on the machine-type. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>machine options (including accelerator): in some architectures, CPU models may look different depending on machine and accelerator options. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>&quot;-cpu&quot; arguments and global properties: arguments to the -cpu option and global properties may affect expansion of CPU models. Using <b>query-cpu-model-expansion</b> while using these is not advised.</li>
</ul>
<p>Some architectures may not support comparing CPU models. s390x supports comparing CPU models.</p> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>modela</b> (<b>CpuModelInfo</b>) -- description of the first CPU model to compare, referred to as &quot;model A&quot; in <b>CpuModelCompareResult</b></li> <li><b>modelb</b> (<b>CpuModelInfo</b>) -- description of the second CPU model to compare, referred to as &quot;model B&quot; in <b>CpuModelCompareResult</b></li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>CpuModelCompareInfo</b> -- a <b>CpuModelCompareInfo</b> describing how both CPU models compare</dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if comparing CPU models is not supported by the target</li> <li>if a model cannot be used</li> <li>if a model contains an unknown cpu definition name, unknown properties or properties with wrong types.</li>
</ul>

<dl> 
<dt><b>Command query-cpu-model-baseline (Since: 2.8)</b></dt> 
<dd>Baseline two CPU models, <b>modela</b> and <b>modelb</b>, creating a compatible third model. The created model will always be a static, migration-safe CPU model (see &quot;static&quot; CPU model expansion for details). <p>This interface can be used by tooling to create a compatible CPU model out two CPU models. The created CPU model will be identical to or a subset of both CPU models when comparing them. Therefore, the created CPU model is guaranteed to run where the given CPU models run.</p> <p>The result returned by this command may be affected by:</p> </dd>
</dl> <ul> <li>QEMU version: CPU models may look different depending on the QEMU version. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>machine-type: CPU model may look different depending on the machine-type. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>machine options (including accelerator): in some architectures, CPU models may look different depending on machine and accelerator options. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>&quot;-cpu&quot; arguments and global properties: arguments to the -cpu option and global properties may affect expansion of CPU models. Using <b>query-cpu-model-expansion</b> while using these is not advised.</li>
</ul>
<p>Some architectures may not support baselining CPU models. s390x supports baselining CPU models.</p> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>modela</b> (<b>CpuModelInfo</b>) -- description of the first CPU model to baseline</li> <li><b>modelb</b> (<b>CpuModelInfo</b>) -- description of the second CPU model to baseline</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>CpuModelBaselineInfo</b> -- a <b>CpuModelBaselineInfo</b> describing the baselined CPU model</dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if baselining CPU models is not supported by the target</li> <li>if a model cannot be used</li> <li>if a model contains an unknown cpu definition name, unknown properties or properties with wrong types.</li>
</ul>

<dl> 
<dt><b>Object CpuModelExpansionInfo (Since: 2.8)</b></dt> 
<dd>The result of a cpu model expansion.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>model</b> (<b>CpuModelInfo</b>) -- the expanded <b>CpuModelInfo</b>.</li> <li><b>deprecated-props</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- an optional list of properties that are flagged as deprecated by the CPU vendor. The list depends on the <b>CpuModelExpansionType</b>: &quot;static&quot; properties are a subset of the enabled-properties for the expanded model; &quot;full&quot; properties are a set of properties that are deprecated across all models for the architecture. (since: 10.1 -- since 9.1 on s390x --).</li>
</ul>
<dl> 
<dt><b>Command query-cpu-model-expansion (Since: 2.8)</b></dt> 
<dd>Expands a given CPU model, <b>model</b>, (or a combination of CPU model + additional options) to different granularities, specified by <b>type</b>, allowing tooling to get an understanding what a specific CPU model looks like in QEMU under a certain configuration. <p>This interface can be used to query the &quot;host&quot; CPU model.</p> <p>The data returned by this command may be affected by:</p> </dd>
</dl> <ul> <li>QEMU version: CPU models may look different depending on the QEMU version. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>machine-type: CPU model may look different depending on the machine-type. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>machine options (including accelerator): in some architectures, CPU models may look different depending on machine and accelerator options. (Except for CPU models reported as &quot;static&quot; in <b>query-cpu-definitions</b>.)</li> <li>&quot;-cpu&quot; arguments and global properties: arguments to the -cpu option and global properties may affect expansion of CPU models. Using <b>query-cpu-model-expansion</b> while using these is not advised.</li>
</ul>
<p>Some architectures may not support all expansion types. s390x supports &quot;full&quot; and &quot;static&quot;. Arm only supports &quot;full&quot;.</p> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>model</b> (<b>CpuModelInfo</b>) -- description of the CPU model to expand</li> <li><b>type</b> (<b>CpuModelExpansionType</b>) -- expansion type, specifying how to expand the CPU model</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>CpuModelExpansionInfo</b> -- a <b>CpuModelExpansionInfo</b> describing the expanded CPU model</dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>if expanding CPU models is not supported</li> <li>if the model cannot be expanded</li> <li>if the model contains an unknown CPU definition name, unknown properties or properties with a wrong type</li> <li>if an expansion type is not supported</li>
</ul>

<dl> 
<dt><b>Object CpuDefinitionInfo (Since: 1.2)</b></dt> 
<dd>Virtual CPU definition.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the CPU definition</li> <li><b>migration-safe</b> (<b>boolean</b>, <i>optional</i>) -- whether a CPU definition can be safely used for migration in combination with a QEMU compatibility machine when migrating between different QEMU versions and between hosts with different sets of (hardware or software) capabilities. If not provided, information is not available and callers should not assume the CPU definition to be migration-safe. (since 2.8)</li> <li><b>static</b> (<b>boolean</b>) -- whether a CPU definition is static and will not change depending on QEMU version, machine type, machine options and accelerator options. A static model is always migration-safe. (since 2.8)</li> <li><b>unavailable-features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- List of properties that prevent the CPU model from running in the current host. (since 2.8)</li> <li><b>typename</b> (<b>string</b>) -- Type name that can be used as argument to <b>device-list-properties</b>, to introspect properties configurable using -cpu or -global. (since 2.9)</li> <li><b>alias-of</b> (<b>string</b>, <i>optional</i>) -- Name of CPU model this model is an alias for. The target of the CPU model alias may change depending on the machine type. Management software is supposed to translate CPU model aliases in the VM configuration, because aliases may stop being migration-safe in the future (since 4.1)</li> <li><b>deprecated</b> (<b>boolean</b>) -- If true, this CPU model is deprecated and may be removed in some future version of QEMU according to the QEMU deprecation policy. (since 5.2)</li>
</ul>
<p><b>unavailable-features</b> is a list of QOM property names that represent CPU model attributes that prevent the CPU from running. If the QOM property is read-only, that means there's no known way to make the CPU model run in the current host. Implementations that choose not to provide specific information return the property name &quot;type&quot;. If the property is read-write, it means that it MAY be possible to run the CPU model in the current host if that property is changed. Management software can use it as hints to suggest or choose an alternative for the user, or just to generate meaningful error messages explaining why the CPU model can't be used. If <b>unavailable-features</b> is an empty list, the CPU model is runnable using the current host and machine-type. If <b>unavailable-features</b> is not present, runnability information for the CPU is not available.</p><dl> 
<dt><b>Command query-cpu-definitions (Since: 1.2)</b></dt> 
<dd>Return a list of supported virtual CPU definitions</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>CpuDefinitionInfo</b><b>]</b></dd>
</dl>
<dl> 
<dt><b>Enum S390CpuPolarization (Since: 8.2)</b></dt> 
<dd>An enumeration of CPU polarization that can be assumed by a virtual S390 CPU</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>horizontal</b> -- Not documented</li> <li><b>vertical</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Command set-cpu-topology (Since: 8.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Modify the topology by moving the CPU inside the topology tree, or by changing a modifier attribute of a CPU. Absent values will not be modified.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>core-id</b> (<b>int</b>) -- the vCPU ID to be moved</li> <li><b>socket-id</b> (<b>int</b>, <i>optional</i>) -- destination socket to move the vCPU to</li> <li><b>book-id</b> (<b>int</b>, <i>optional</i>) -- destination book to move the vCPU to</li> <li><b>drawer-id</b> (<b>int</b>, <i>optional</i>) -- destination drawer to move the vCPU to</li> <li><b>entitlement</b> (<b>S390CpuEntitlement</b>, <i>optional</i>) -- entitlement to set</li> <li><b>dedicated</b> (<b>boolean</b>, <i>optional</i>) -- whether the provisioning of real to virtual CPU is dedicated</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
<dl> 
<dt><b>Event CPU_POLARIZATION_CHANGE (Since: 8.2)</b></dt> 
<dd>This event is unstable/experimental. <p>Emitted when the guest asks to change the polarization.</p> <p>The guest can tell the host (via the PTF instruction) whether the CPUs should be provisioned using horizontal or vertical polarization.</p> <p>On horizontal polarization the host is expected to provision all vCPUs equally.</p> <p>On vertical polarization the host can provision each vCPU differently. The guest will get information on the details of the provisioning the next time it uses the STSI(15) instruction.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>polarization</b> (<b>S390CpuPolarization</b>) -- polarization specified by the guest</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This event is experimental.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;CPU_POLARIZATION_CHANGE&quot;,
     &quot;data&quot;: { &quot;polarization&quot;: &quot;horizontal&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1401385907, &quot;microseconds&quot;: 422329 } }
</pre>
<dl> 
<dt><b>Object CpuPolarizationInfo (Since: 8.2)</b></dt> 
<dd>The result of a CPU polarization query.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>polarization</b> (<b>S390CpuPolarization</b>) -- the CPU polarization</dd>
</dl>
<dl> 
<dt><b>Command query-s390x-cpu-polarization (Since: 8.2)</b></dt> 
<dd>This command is unstable/experimental..INDENT 7.0</dd> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>CpuPolarizationInfo</b> -- the machine's CPU polarization</dd>
</dl><dl> 
<dt><b>Event SCLP_CPI_INFO_AVAILABLE (Since: 10.2)</b></dt> 
<dd>This event is unstable/experimental. <p>Emitted when the Control-Program Identification data is available in the QOM tree.</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This event is experimental.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;SCLP_CPI_INFO_AVAILABLE&quot;,
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1401385907, &quot;microseconds&quot;: 422329 } }
</pre>
<h2>RECORD/REPLAY</h2> <dl> 
<dt><b>Enum ReplayMode (Since: 2.5)</b></dt> 
<dd>Mode of the replay subsystem.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>none</b> -- normal execution mode. Replay or record are not enabled.</li> <li><b>record</b> -- record mode. All non-deterministic data is written into the replay log.</li> <li><b>play</b> -- replay mode. Non-deterministic data required for system execution is read from the log.</li>
</ul>
<dl> 
<dt><b>Object ReplayInfo (Since: 5.2)</b></dt> 
<dd>Record/replay information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mode</b> (<b>ReplayMode</b>) -- current mode.</li> <li><b>filename</b> (<b>string</b>, <i>optional</i>) -- name of the record/replay log file. It is present only in record or replay modes, when the log is recorded or replayed.</li> <li><b>icount</b> (<b>int</b>) -- current number of executed instructions.</li>
</ul>
<dl> 
<dt><b>Command query-replay (Since: 5.2)</b></dt> 
<dd>Retrieve the record/replay information. It includes current instruction count which may be used for <b>replay-break</b> and <b>replay-seek</b> commands.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>ReplayInfo</b> -- record/replay information.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-replay&quot; }
&lt;- { &quot;return&quot;: { &quot;mode&quot;: &quot;play&quot;, &quot;filename&quot;: &quot;log.rr&quot;, &quot;icount&quot;: 220414 } }
</pre>
<dl> 
<dt><b>Command replay-break (Since: 5.2)</b></dt> 
<dd>Set replay breakpoint at instruction count <b>icount</b>. Execution stops when the specified instruction is reached. There can be at most one breakpoint. When breakpoint is set, any prior one is removed. The breakpoint may be set only in replay mode and only &quot;in the future&quot;, i.e. at instruction counts greater than the current one. The current instruction count can be observed with <b>query-replay</b>.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>icount</b> (<b>int</b>) -- instruction count to stop at</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;replay-break&quot;, &quot;arguments&quot;: { &quot;icount&quot;: 220414 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command replay-delete-break (Since: 5.2)</b></dt> 
<dd>Remove replay breakpoint which was set with <b>replay-break</b>. The command is ignored when there are no replay breakpoints.</dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;replay-delete-break&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command replay-seek (Since: 5.2)</b></dt> 
<dd>Automatically proceed to the instruction count <b>icount</b>, when replaying the execution. The command automatically loads nearest snapshot and replays the execution to find the desired instruction. When there is no preceding snapshot or the execution is not replayed, then the command fails. Instruction count can be obtained with the <b>query-replay</b> command.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>icount</b> (<b>int</b>) -- target instruction count</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;replay-seek&quot;, &quot;arguments&quot;: { &quot;icount&quot;: 220414 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<h2>YANK FEATURE</h2> <dl> 
<dt><b>Enum YankInstanceType (Since: 6.0)</b></dt> 
<dd>An enumeration of yank instance types. See <b>YankInstance</b> for more information.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>block-node</b> -- Not documented</li> <li><b>chardev</b> -- Not documented</li> <li><b>migration</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object YankInstanceBlockNode (Since: 6.0)</b></dt> 
<dd>Specifies which block graph node to yank. See <b>YankInstance</b> for more information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>node-name</b> (<b>string</b>) -- the name of the block graph node</dd>
</dl>
<dl> 
<dt><b>Object YankInstanceChardev (Since: 6.0)</b></dt> 
<dd>Specifies which character device to yank. See <b>YankInstance</b> for more information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>id</b> (<b>string</b>) -- the chardev's ID</dd>
</dl>
<dl> 
<dt><b>Object YankInstance (Since: 6.0)</b></dt> 
<dd>A yank instance can be yanked with the <b>yank</b> qmp command to recover from a hanging QEMU.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>YankInstanceType</b>) -- yank instance type</li> <li>When <b>type</b> is <b>block-node</b>: The members of <b>YankInstanceBlockNode</b>.</li> <li>When <b>type</b> is <b>chardev</b>: The members of <b>YankInstanceChardev</b>.</li>
</ul>
<p>Currently implemented yank instances:</p> <ul> <li>nbd block device: Yanking it will shut down the connection to the nbd server without attempting to reconnect.</li> <li>socket chardev: Yanking it will shut down the connected socket.</li> <li>migration: Yanking it will shut down all migration connections. Unlike <b>migrate_cancel</b>, it will not notify the migration process, so migration will go into <b>failed</b> state, instead of <b>cancelled</b> state. <b>yank</b> should be used to recover from hangs.</li>
</ul>
<dl> 
<dt><b>Command yank (Since: 6.0)</b></dt> 
<dd>Try to recover from hanging QEMU by yanking the specified instances. See <b>YankInstance</b> for more information.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>instances</b> (<b>[</b><b>YankInstance</b><b>]</b>) -- the instances to be yanked</dd>
</dl>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If any of the YankInstances doesn't exist, DeviceNotFound</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;yank&quot;,
     &quot;arguments&quot;: {
         &quot;instances&quot;: [
              { &quot;type&quot;: &quot;block-node&quot;,
                &quot;node-name&quot;: &quot;nbd0&quot; }
         ] } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command query-yank (Since: 6.0)</b></dt> 
<dd>Query yank instances. See <b>YankInstance</b> for more information.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>YankInstance</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-yank&quot; }
&lt;- { &quot;return&quot;: [
         { &quot;type&quot;: &quot;block-node&quot;,
           &quot;node-name&quot;: &quot;nbd0&quot; }
     ] }
</pre>
<h2>MISCELLANEA</h2> <dl> 
<dt><b>Command add_client (Since: 0.14)</b></dt> 
<dd>Allow client connections for VNC, Spice and socket based character devices to be passed in to QEMU via SCM_RIGHTS. <p>If the FD associated with <b>fdname</b> is not a socket, the command will fail and the FD will be closed.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>protocol</b> (<b>string</b>) -- protocol name. Valid names are &quot;vnc&quot;, &quot;spice&quot;, &quot;<b>dbus-display</b>&quot; or the name of a character device (e.g. from -chardev id=XXXX)</li> <li><b>fdname</b> (<b>string</b>) -- file descriptor name previously passed via <b>getfd</b> command</li> <li><b>skipauth</b> (<b>boolean</b>, <i>optional</i>) -- whether to skip authentication. Only applies to &quot;vnc&quot; and &quot;spice&quot; protocols</li> <li><b>tls</b> (<b>boolean</b>, <i>optional</i>) -- whether to perform TLS. Only applies to the &quot;spice&quot; protocol</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;add_client&quot;, &quot;arguments&quot;: { &quot;protocol&quot;: &quot;vnc&quot;,
                                             &quot;fdname&quot;: &quot;myclient&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object NameInfo (Since: 0.14)</b></dt> 
<dd>Guest name information.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>name</b> (<b>string</b>, <i>optional</i>) -- The name of the guest</dd>
</dl>
<dl> 
<dt><b>Command query-name (Since: 0.14)</b></dt> 
<dd>Return the name information of a guest.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>NameInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-name&quot; }
&lt;- { &quot;return&quot;: { &quot;name&quot;: &quot;qemu-name&quot; } }
</pre>
<dl> 
<dt><b>Object IOThreadInfo (Since: 2.0)</b></dt> 
<dd>Information about an iothread</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the identifier of the iothread</li> <li><b>thread-id</b> (<b>int</b>) -- ID of the underlying host thread</li> <li><b>poll-max-ns</b> (<b>int</b>) -- maximum polling time in ns, 0 means polling is disabled (since 2.9)</li> <li><b>poll-grow</b> (<b>int</b>) -- how many ns will be added to polling time, 0 means that it's not configured (since 2.9)</li> <li><b>poll-shrink</b> (<b>int</b>) -- how many ns will be removed from polling time, 0 means that it's not configured (since 2.9)</li> <li><b>aio-max-batch</b> (<b>int</b>) -- maximum number of requests in a batch for the AIO engine, 0 means that the engine will use its default (since 6.1)</li>
</ul>
<dl> 
<dt><b>Command query-iothreads (Since: 2.0)</b></dt> 
<dd>Return a list of information about each iothread. <p><b>Note:</b></p> </dd>
</dl> <p>This list excludes the QEMU main loop thread, which is not declared using the <b>-object iothread</b> command-line option. It is always the main thread of the process.</p>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>IOThreadInfo</b><b>]</b> -- a list of info for each iothread</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-iothreads&quot; }
&lt;- { &quot;return&quot;: [
         {
            &quot;id&quot;:&quot;iothread0&quot;,
            &quot;thread-id&quot;:3134
         },
         {
            &quot;id&quot;:&quot;iothread1&quot;,
            &quot;thread-id&quot;:3135
         }
      ]
   }
</pre>
<dl> 
<dt><b>Command stop (Since: 0.14)</b></dt> 
<dd>Stop guest VM execution. <p><b>Note:</b></p> </dd>
</dl> <p>This function will succeed even if the guest is already in the stopped state. In &quot;inmigrate&quot; state, it will ensure that the guest remains paused once migration finishes, as if the <b>-S</b> option was passed on the command line.</p><p>In the &quot;suspended&quot; state, it will completely stop the VM and cause a transition to the &quot;paused&quot; state. (Since 9.0)</p>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;stop&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command cont (Since: 0.14)</b></dt> 
<dd>Resume guest VM execution. <p><b>Note:</b></p> </dd>
</dl> <p>This command will succeed if the guest is currently running. It will also succeed if the guest is in the &quot;inmigrate&quot; state; in this case, the effect of the command is to make sure the guest starts once migration finishes, removing the effect of the <b>-S</b> command line option if it was passed.</p><p>If the VM was previously suspended, and not been reset or woken, this command will transition back to the &quot;suspended&quot; state. (Since 9.0)</p>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;cont&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command x-exit-preconfig (Since: 3.0)</b></dt> 
<dd>This command is unstable/experimental. <p>Exit from &quot;preconfig&quot; state</p> <p>This command makes QEMU exit the preconfig state and proceed with VM initialization using configuration data provided on the command line and via the QMP monitor during the preconfig state. The command is only available during the preconfig state (i.e. when the --preconfig command line option was in use).</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-exit-preconfig&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command human-monitor-command (Since: 0.14)</b></dt> 
<dd>Execute a command on the human monitor and return the output.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>command-line</b> (<b>string</b>) -- the command to execute in the human monitor</li> <li><b>cpu-index</b> (<b>int</b>, <i>optional</i>) -- The CPU to use for commands that require an implicit CPU</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>savevm-monitor-nodes</b> -- If present, HMP command savevm only snapshots monitor-owned nodes if they have no parents. This allows the use of 'savevm' with -blockdev. (since 4.2)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>string</b> -- the output of the command as a string</dd>
</dl>
<p><b>Note:</b></p> <p>This command only exists as a stop-gap. Its use is highly discouraged. The semantics of this command are not guaranteed: this means that command names, arguments and responses can change or be removed at <b>any</b> time. Applications that rely on long term stability guarantees should <b>not</b> use this command.</p><p>Known limitations:</p> <ul> <li>This command is stateless, this means that commands that depend on state information (such as <b>getfd</b>) might not work.</li> <li>Commands that prompt the user for data don't currently work.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;human-monitor-command&quot;,
     &quot;arguments&quot;: { &quot;command-line&quot;: &quot;info kvm&quot; } }
&lt;- { &quot;return&quot;: &quot;kvm support: enabled\r\n&quot; }
</pre>
<dl> 
<dt><b>Command getfd (Since: 0.14)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_POSIX</b> <p>Receive a file descriptor via SCM rights and assign it a name</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>fdname</b> (<b>string</b>) -- file descriptor name</dd>
</dl>
<p><b>Note:</b></p> <p>If <b>fdname</b> already exists, the file descriptor assigned to it will be closed and replaced by the received file descriptor.</p><p>The <b>closefd</b> command can be used to explicitly close the file descriptor when it is no longer needed.</p>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;getfd&quot;, &quot;arguments&quot;: { &quot;fdname&quot;: &quot;fd1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command get-win32-socket (Since: 8.0)</b></dt> 
<dd><i>Availability</i>: <b>CONFIG_WIN32</b> <p>Add a socket that was duplicated to QEMU process with WSADuplicateSocketW() via WSASocket() &amp; WSAPROTOCOL_INFOW structure and assign it a name (the SOCKET is associated with a CRT file descriptor)</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>info</b> (<b>string</b>) -- the WSAPROTOCOL_INFOW structure (encoded in base64)</li> <li><b>fdname</b> (<b>string</b>) -- file descriptor name</li>
</ul>
<p><b>Note:</b></p> <p>If <b>fdname</b> already exists, the file descriptor assigned to it will be closed and replaced by the received file descriptor.</p><p>The <b>closefd</b> command can be used to explicitly close the file descriptor when it is no longer needed.</p>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;get-win32-socket&quot;,
     &quot;arguments&quot;: { &quot;info&quot;: &quot;abcd123..&quot;, &quot;fdname&quot;: &quot;skclient&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Command closefd (Since: 0.14)</b></dt> 
<dd>Close a file descriptor previously passed via SCM rights</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>fdname</b> (<b>string</b>) -- file descriptor name</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;closefd&quot;, &quot;arguments&quot;: { &quot;fdname&quot;: &quot;fd1&quot; } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object AddfdInfo (Since: 1.2)</b></dt> 
<dd>Information about a file descriptor that was added to an fd set.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fdset-id</b> (<b>int</b>) -- The ID of the fd set that <b>fd</b> was added to.</li> <li><b>fd</b> (<b>int</b>) -- The file descriptor that was received via SCM rights and added to the fd set.</li>
</ul>
<dl> 
<dt><b>Command add-fd (Since: 1.2)</b></dt> 
<dd>Add a file descriptor, that was passed via SCM rights, to an fd set.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>fdset-id</b> (<b>int</b>, <i>optional</i>) -- The ID of the fd set to add the file descriptor to.</li> <li><b>opaque</b> (<b>string</b>, <i>optional</i>) -- A free-form string that can be used to describe the fd.</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>AddfdInfo</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <ul> <li>If file descriptor was not received, GenericError</li> <li>If <b>fdset-id</b> is a negative value, GenericError</li>
</ul>

<p><b>Note:</b></p> <p>The list of fd sets is shared by all monitor connections.</p><p><b>Note:</b></p> <p>If <b>fdset-id</b> is not specified, a new fd set will be created.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;add-fd&quot;, &quot;arguments&quot;: { &quot;fdset-id&quot;: 1 } }
&lt;- { &quot;return&quot;: { &quot;fdset-id&quot;: 1, &quot;fd&quot;: 3 } }
</pre>
<dl> 
<dt><b>Command remove-fd (Since: 1.2)</b></dt> 
<dd>Remove a file descriptor from an fd set.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>fdset-id</b> (<b>int</b>) -- The ID of the fd set that the file descriptor belongs to.</li> <li><b>fd</b> (<b>int</b>, <i>optional</i>) -- The file descriptor that is to be removed.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If <b>fdset-id</b> or <b>fd</b> is not found, GenericError</dd>
</dl>

<p><b>Note:</b></p> <p>The list of fd sets is shared by all monitor connections.</p><p><b>Note:</b></p> <p>If <b>fd</b> is not specified, all file descriptors in <b>fdset-id</b> will be removed.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;remove-fd&quot;, &quot;arguments&quot;: { &quot;fdset-id&quot;: 1, &quot;fd&quot;: 3 } }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Object FdsetFdInfo (Since: 1.2)</b></dt> 
<dd>Information about a file descriptor that belongs to an fd set.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fd</b> (<b>int</b>) -- The file descriptor value.</li> <li><b>opaque</b> (<b>string</b>, <i>optional</i>) -- A free-form string that can be used to describe the fd.</li>
</ul>
<dl> 
<dt><b>Object FdsetInfo (Since: 1.2)</b></dt> 
<dd>Information about an fd set.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>fdset-id</b> (<b>int</b>) -- The ID of the fd set.</li> <li><b>fds</b> (<b>[</b><b>FdsetFdInfo</b><b>]</b>) -- A list of file descriptors that belong to this fd set.</li>
</ul>
<dl> 
<dt><b>Command query-fdsets (Since: 1.2)</b></dt> 
<dd>Return information describing all fd sets.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>FdsetInfo</b><b>]</b></dd>
</dl>
<p><b>Note:</b></p> <p>The list of fd sets is shared by all monitor connections.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-fdsets&quot; }
&lt;- { &quot;return&quot;: [
       {
         &quot;fds&quot;: [
           {
             &quot;fd&quot;: 30,
             &quot;opaque&quot;: &quot;rdonly:/path/to/file&quot;
           },
           {
             &quot;fd&quot;: 24,
             &quot;opaque&quot;: &quot;rdwr:/path/to/file&quot;
           }
         ],
         &quot;fdset-id&quot;: 1
       },
       {
         &quot;fds&quot;: [
           {
             &quot;fd&quot;: 28
           },
           {
             &quot;fd&quot;: 29
           }
         ],
         &quot;fdset-id&quot;: 0
       }
     ]
   }
</pre>
<dl> 
<dt><b>Enum CommandLineParameterType (Since: 1.5)</b></dt> 
<dd>Possible types for an option parameter.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>string</b> -- accepts a character string</li> <li><b>boolean</b> -- accepts &quot;on&quot; or &quot;off&quot;</li> <li><b>number</b> -- accepts a number</li> <li><b>size</b> -- accepts a number followed by an optional suffix (K)ilo, (M)ega, (G)iga, (T)era</li>
</ul>
<dl> 
<dt><b>Object CommandLineParameterInfo (Since: 1.5)</b></dt> 
<dd>Details about a single parameter of a command line option.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- parameter name</li> <li><b>type</b> (<b>CommandLineParameterType</b>) -- parameter <b>CommandLineParameterType</b></li> <li><b>help</b> (<b>string</b>, <i>optional</i>) -- human readable text string, not suitable for parsing.</li> <li><b>default</b> (<b>string</b>, <i>optional</i>) -- default value string (since 2.1)</li>
</ul>
<dl> 
<dt><b>Object CommandLineOptionInfo (Since: 1.5)</b></dt> 
<dd>Details about a command line option, including its list of parameter details</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>option</b> (<b>string</b>) -- option name</li> <li><b>parameters</b> (<b>[</b><b>CommandLineParameterInfo</b><b>]</b>) -- an array of <b>CommandLineParameterInfo</b></li>
</ul>
<dl> 
<dt><b>Command query-command-line-options (Since: 1.5)</b></dt> 
<dd>Query command line option schema.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>option</b> (<b>string</b>, <i>optional</i>) -- option name</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>CommandLineOptionInfo</b><b>]</b> -- list of objects for all options (or for the given <b>option</b>).</dd> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>if the given <b>option</b> doesn't exist</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-command-line-options&quot;,
     &quot;arguments&quot;: { &quot;option&quot;: &quot;option-rom&quot; } }
&lt;- { &quot;return&quot;: [
        {
            &quot;parameters&quot;: [
                {
                    &quot;name&quot;: &quot;romfile&quot;,
                    &quot;type&quot;: &quot;string&quot;
                },
                {
                    &quot;name&quot;: &quot;bootindex&quot;,
                    &quot;type&quot;: &quot;number&quot;
                }
            ],
            &quot;option&quot;: &quot;option-rom&quot;
        }
     ]
   }
</pre>
<dl> 
<dt><b>Event RTC_CHANGE (Since: 0.13)</b></dt> 
<dd>Emitted when the guest changes the RTC time.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>offset</b> (<b>int</b>) -- offset in seconds between base RTC clock (as specified by -rtc base), and new RTC clock value</li> <li><b>qom-path</b> (<b>string</b>) -- path to the RTC object in the QOM tree</li>
</ul>
<p><b>Note:</b></p> <p>This event is rate-limited. It is not guaranteed that the RTC in the system implements this event, or even that the system has an RTC at all.</p> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;RTC_CHANGE&quot;,
     &quot;data&quot;: { &quot;offset&quot;: 78 },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1267020223, &quot;microseconds&quot;: 435656 } }
</pre>
<dl> 
<dt><b>Event VFU_CLIENT_HANGUP (Since: 7.1)</b></dt> 
<dd>Emitted when the client of a TYPE_VFIO_USER_SERVER closes the communication channel</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>vfu-id</b> (<b>string</b>) -- ID of the TYPE_VFIO_USER_SERVER object. It is the last component of <b>vfu-qom-path</b> referenced below</li> <li><b>vfu-qom-path</b> (<b>string</b>) -- path to the TYPE_VFIO_USER_SERVER object in the QOM tree</li> <li><b>dev-id</b> (<b>string</b>) -- ID of attached PCI device</li> <li><b>dev-qom-path</b> (<b>string</b>) -- path to attached PCI device in the QOM tree</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;VFU_CLIENT_HANGUP&quot;,
     &quot;data&quot;: { &quot;vfu-id&quot;: &quot;vfu1&quot;,
               &quot;vfu-qom-path&quot;: &quot;/objects/vfu1&quot;,
               &quot;dev-id&quot;: &quot;sas1&quot;,
               &quot;dev-qom-path&quot;: &quot;/machine/peripheral/sas1&quot; },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<dl> 
<dt><b>Object GICCapability (Since: 2.6)</b></dt> 
<dd>The struct describes capability for a specific GIC (Generic Interrupt Controller) version. These bits are not only decided by QEMU/KVM software version, but also decided by the hardware that the program is running upon.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>version</b> (<b>int</b>) -- version of GIC to be described. Currently, only 2 and 3 are supported.</li> <li><b>emulated</b> (<b>boolean</b>) -- whether current QEMU/hardware supports emulated GIC device in user space.</li> <li><b>kernel</b> (<b>boolean</b>) -- whether current QEMU/hardware supports hardware accelerated GIC device in kernel.</li>
</ul>
<dl> 
<dt><b>Command query-gic-capabilities (Since: 2.6)</b></dt> 
<dd>It will return a list of <b>GICCapability</b> objects that describe its capability bits. <p>On non-ARM targets this command will report an error as the GIC technology is not applicable.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>GICCapability</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-gic-capabilities&quot; }
&lt;- { &quot;return&quot;: [{ &quot;version&quot;: 2, &quot;emulated&quot;: true, &quot;kernel&quot;: false },
                { &quot;version&quot;: 3, &quot;emulated&quot;: false, &quot;kernel&quot;: true } ] }
</pre>
<dl> 
<dt><b>Enum SsidSizeMode (Since: 11.0)</b></dt> 
<dd>SMMUv3 SubstreamID size configuration mode.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>auto</b> -- derive from host IOMMU capabilities</li> <li><b>0</b> -- Not documented</li> <li><b>1</b> -- Not documented</li> <li><b>2</b> -- Not documented</li> <li><b>3</b> -- Not documented</li> <li><b>4</b> -- Not documented</li> <li><b>5</b> -- Not documented</li> <li><b>6</b> -- Not documented</li> <li><b>7</b> -- Not documented</li> <li><b>8</b> -- Not documented</li> <li><b>9</b> -- Not documented</li> <li><b>10</b> -- Not documented</li> <li><b>11</b> -- Not documented</li> <li><b>12</b> -- Not documented</li> <li><b>13</b> -- Not documented</li> <li><b>14</b> -- Not documented</li> <li><b>15</b> -- Not documented</li> <li><b>16</b> -- Not documented</li> <li><b>17</b> -- Not documented</li> <li><b>18</b> -- Not documented</li> <li><b>19</b> -- Not documented</li> <li><b>20</b> -- Not documented</li>
</ul>
<p>Values 0-20: SSIDSIZE value in bits. 0 disables SubstreamID.</p><dl> 
<dt><b>Enum OasMode (Since: 11.0)</b></dt> 
<dd>SMMUv3 Output Address Size configuration mode.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>auto</b> -- derive from host IOMMU capabilities</li> <li><b>32</b> -- 32-bit output address size</li> <li><b>36</b> -- 36-bit output address size</li> <li><b>40</b> -- 40-bit output address size</li> <li><b>42</b> -- 42-bit output address size</li> <li><b>44</b> -- 44-bit output address size</li> <li><b>48</b> -- 48-bit output address size</li> <li><b>52</b> -- 52-bit output address size</li> <li><b>56</b> -- 56-bit output address size</li>
</ul>
<dl> 
<dt><b>Command rtc-reset-reinjection (Since: 2.1)</b></dt> 
<dd>Reset the RTC interrupt reinjection backlog. Can be used if another mechanism to synchronize guest time is in effect, for example QEMU guest agent's <b>guest-set-time</b> &lt;#command-QGA-qapi-schema.guest-set-time&gt; command. <p>Use of this command is only applicable for x86 machines with an RTC, and on other machines will silently return without performing any action.</p> </dd>
</dl> <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;rtc-reset-reinjection&quot; }
&lt;- { &quot;return&quot;: {} }
</pre>
<dl> 
<dt><b>Enum SevState (Since: 2.12)</b></dt> 
<dd>An enumeration of SEV state information used during <b>query-sev</b>.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>uninit</b> -- The guest is uninitialized.</li> <li><b>launch-update</b> -- The guest is currently being launched; plaintext data and register state is being imported.</li> <li><b>launch-secret</b> -- The guest is currently being launched; ciphertext data is being imported.</li> <li><b>running</b> -- The guest is fully launched or migrated in.</li> <li><b>send-update</b> -- The guest is currently being migrated out to another machine.</li> <li><b>receive-update</b> -- The guest is currently being migrated from another machine.</li>
</ul>
<dl> 
<dt><b>Enum SevGuestType (Since: 6.2)</b></dt> 
<dd>An enumeration indicating the type of SEV guest being run.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>sev</b> -- The guest is a legacy SEV or SEV-ES guest.</li> <li><b>sev-snp</b> -- The guest is an SEV-SNP guest.</li>
</ul>
<dl> 
<dt><b>Object SevGuestInfo (Since: 2.12)</b></dt> 
<dd>Information specific to legacy SEV/SEV-ES guests.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>policy</b> (<b>int</b>) -- SEV policy value</li> <li><b>handle</b> (<b>int</b>) -- SEV firmware handle</li>
</ul>
<dl> 
<dt><b>Object SevSnpGuestInfo (Since: 9.1)</b></dt> 
<dd>Information specific to SEV-SNP guests.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>snp-policy</b> (<b>int</b>) -- SEV-SNP policy value</dd>
</dl>
<dl> 
<dt><b>Object SevInfo (Since: 2.12)</b></dt> 
<dd>Information about Secure Encrypted Virtualization (SEV) support</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>enabled</b> (<b>boolean</b>) -- true if SEV is active</li> <li><b>api-major</b> (<b>int</b>) -- SEV API major version</li> <li><b>api-minor</b> (<b>int</b>) -- SEV API minor version</li> <li><b>build-id</b> (<b>int</b>) -- SEV FW build id</li> <li><b>state</b> (<b>SevState</b>) -- SEV guest state</li> <li><b>sev-type</b> (<b>SevGuestType</b>) -- Type of SEV guest being run</li> <li>When <b>sev-type</b> is <b>sev</b>: The members of <b>SevGuestInfo</b>.</li> <li>When <b>sev-type</b> is <b>sev-snp</b>: The members of <b>SevSnpGuestInfo</b>.</li>
</ul>
<dl> 
<dt><b>Command query-sev (Since: 2.12)</b></dt> 
<dd>Return information about SEV/SEV-ES/SEV-SNP. <p>If unavailable due to an incompatible configuration the returned <b>enabled</b> field is set to 'false' and the state of all other fields is unspecified.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>SevInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-sev&quot; }
&lt;- { &quot;return&quot;: { &quot;enabled&quot;: true, &quot;api-major&quot; : 0, &quot;api-minor&quot; : 0,
                 &quot;build-id&quot; : 0, &quot;policy&quot; : 0, &quot;state&quot; : &quot;running&quot;,
                 &quot;handle&quot; : 1 } }
</pre>
<dl> 
<dt><b>Object SevLaunchMeasureInfo (Since: 2.12)</b></dt> 
<dd>SEV Guest Launch measurement information</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>string</b>) -- the measurement value encoded in base64</dd>
</dl>
<dl> 
<dt><b>Command query-sev-launch-measure (Since: 2.12)</b></dt> 
<dd>Query the SEV/SEV-ES guest launch information. <p>This is only valid on x86 machines configured with KVM and the 'sev-guest' confidential virtualization object. The launch measurement for SEV-SNP guests is only available within the guest.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>SevLaunchMeasureInfo</b> -- The guest's SEV guest launch measurement info</dd> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If the launch measurement is unavailable, either due to an invalid guest configuration or if the guest has not reached the required SEV state, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-sev-launch-measure&quot; }
&lt;- { &quot;return&quot;: { &quot;data&quot;: &quot;4l8LXeNlSPUDlXPJG5966/8%YZ&quot; } }
</pre>
<dl> 
<dt><b>Object SevCapability (Since: 2.12)</b></dt> 
<dd>The struct describes capability for a Secure Encrypted Virtualization feature.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>pdh</b> (<b>string</b>) -- Platform Diffie-Hellman key (base64 encoded)</li> <li><b>cert-chain</b> (<b>string</b>) -- PDH certificate chain (base64 encoded)</li> <li><b>cpu0-id</b> (<b>string</b>) -- Unique ID of CPU0 (base64 encoded) (since 7.1)</li> <li><b>cbitpos</b> (<b>int</b>) -- C-bit location in page table entry</li> <li><b>reduced-phys-bits</b> (<b>int</b>) -- Number of physical address bit reduction when SEV is enabled</li>
</ul>
<dl> 
<dt><b>Command query-sev-capabilities (Since: 2.12)</b></dt> 
<dd>Get SEV capabilities. <p>This is only supported on AMD X86 platforms with KVM enabled.</p> </dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>SevCapability</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If SEV is not available on the platform, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-sev-capabilities&quot; }
&lt;- { &quot;return&quot;: { &quot;pdh&quot;: &quot;8CCDD8DDD&quot;, &quot;cert-chain&quot;: &quot;888CCCDDDEE&quot;,
                 &quot;cpu0-id&quot;: &quot;2lvmGwo+...61iEinw==&quot;,
                 &quot;cbitpos&quot;: 47, &quot;reduced-phys-bits&quot;: 1}}
</pre>
<dl> 
<dt><b>Command sev-inject-launch-secret (Since: 6.0)</b></dt> 
<dd>Inject a secret blob into a SEV/SEV-ES guest's memory. <p>This is only valid on x86 machines configured with KVM and the 'sev-guest' confidential virtualization object. SEV-SNP guests do not support launch secret injection.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>packet-header</b> (<b>string</b>) -- the launch secret packet header encoded in base64</li> <li><b>secret</b> (<b>string</b>) -- the launch secret data to be injected encoded in base64</li> <li><b>gpa</b> (<b>int</b>, <i>optional</i>) -- the guest physical address where secret will be injected.</li>
</ul>
<dl> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If launch secret injection is not possible, either due to an invalid guest configuration, or if the guest has not reached the required SEV state, GenericError</dd>
</dl>

<dl> 
<dt><b>Object SevAttestationReport (Since: 6.1)</b></dt> 
<dd>The struct describes attestation report for a Secure Encrypted Virtualization feature.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>data</b> (<b>string</b>) -- guest attestation report (base64 encoded)</dd>
</dl>
<dl> 
<dt><b>Command query-sev-attestation-report (Since: 6.1)</b></dt> 
<dd>Get the SEV attestation report. <p>This is only valid on x86 machines configured with KVM and the 'sev-guest' confidential virtualization object. The attestation report for SEV-SNP guests is only available within the guest.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>mnonce</b> (<b>string</b>) -- a random 16 bytes value encoded in base64 (it will be included in report)</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>SevAttestationReport</b></dd> 
<dt><b>Errors</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>If the attestation report is unavailable, either due to an invalid guest configuration or because the guest has not reached the required SEV state, GenericError</dd>
</dl>

 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot; : &quot;query-sev-attestation-report&quot;,
                 &quot;arguments&quot;: { &quot;mnonce&quot;: &quot;aaaaaaa&quot; } }
&lt;- { &quot;return&quot; : { &quot;data&quot;: &quot;aaaaaaaabbbddddd&quot;} }
</pre>
<dl> 
<dt><b>Object SgxEpcSection (Since: 7.0)</b></dt> 
<dd>Information about intel SGX EPC section</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>node</b> (<b>int</b>) -- the numa node</li> <li><b>size</b> (<b>int</b>) -- the size of EPC section</li>
</ul>
<dl> 
<dt><b>Object SgxInfo (Since: 6.2)</b></dt> 
<dd>Information about intel Safe Guard eXtension (SGX) support</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sgx</b> (<b>boolean</b>) -- true if SGX is supported</li> <li><b>sgx1</b> (<b>boolean</b>) -- true if SGX1 is supported</li> <li><b>sgx2</b> (<b>boolean</b>) -- true if SGX2 is supported</li> <li><b>flc</b> (<b>boolean</b>) -- true if FLC is supported</li> <li><b>sections</b> (<b>[</b><b>SgxEpcSection</b><b>]</b>) -- The EPC sections information (Since: 7.0)</li>
</ul>
<dl> 
<dt><b>Command query-sgx (Since: 6.2)</b></dt> 
<dd>Return information about configured SGX capabilities of guest</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>SgxInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-sgx&quot; }
&lt;- { &quot;return&quot;: { &quot;sgx&quot;: true, &quot;sgx1&quot; : true, &quot;sgx2&quot; : true,
                 &quot;flc&quot;: true,
                 &quot;sections&quot;: [{&quot;node&quot;: 0, &quot;size&quot;: 67108864},
                 {&quot;node&quot;: 1, &quot;size&quot;: 29360128}]} }
</pre>
<dl> 
<dt><b>Command query-sgx-capabilities (Since: 6.2)</b></dt> 
<dd>Return information about SGX capabilities of host</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>SgxInfo</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-sgx-capabilities&quot; }
&lt;- { &quot;return&quot;: { &quot;sgx&quot;: true, &quot;sgx1&quot; : true, &quot;sgx2&quot; : true,
                 &quot;flc&quot;: true,
                 &quot;section&quot; : [{&quot;node&quot;: 0, &quot;size&quot;: 67108864},
                 {&quot;node&quot;: 1, &quot;size&quot;: 29360128}]} }
</pre>
<dl> 
<dt><b>Enum EvtchnPortType (Since: 8.0)</b></dt> 
<dd>An enumeration of Xen event channel port types.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>closed</b> -- The port is unused.</li> <li><b>unbound</b> -- The port is allocated and ready to be bound.</li> <li><b>interdomain</b> -- The port is connected as an interdomain interrupt.</li> <li><b>pirq</b> -- The port is bound to a physical IRQ (PIRQ).</li> <li><b>virq</b> -- The port is bound to a virtual IRQ (VIRQ).</li> <li><b>ipi</b> -- The post is an inter-processor interrupt (IPI).</li>
</ul>
<dl> 
<dt><b>Object EvtchnInfo (Since: 8.0)</b></dt> 
<dd>Information about a Xen event channel port</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>port</b> (<b>int</b>) -- the port number</li> <li><b>vcpu</b> (<b>int</b>) -- target vCPU for this port</li> <li><b>type</b> (<b>EvtchnPortType</b>) -- the port type</li> <li><b>remote-domain</b> (<b>string</b>) -- remote domain for interdomain ports</li> <li><b>target</b> (<b>int</b>) -- remote port ID, or virq/pirq number</li> <li><b>pending</b> (<b>boolean</b>) -- port is currently active pending delivery</li> <li><b>masked</b> (<b>boolean</b>) -- port is masked</li>
</ul>
<dl> 
<dt><b>Command xen-event-list (Since: 8.0)</b></dt> 
<dd>Query the Xen event channels opened by the guest.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>EvtchnInfo</b><b>]</b> -- list of open event channel ports.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-event-list&quot; }
&lt;- { &quot;return&quot;: [
        {
            &quot;pending&quot;: false,
            &quot;port&quot;: 1,
            &quot;vcpu&quot;: 1,
            &quot;remote-domain&quot;: &quot;qemu&quot;,
            &quot;masked&quot;: false,
            &quot;type&quot;: &quot;interdomain&quot;,
            &quot;target&quot;: 1
        },
        {
            &quot;pending&quot;: false,
            &quot;port&quot;: 2,
            &quot;vcpu&quot;: 0,
            &quot;remote-domain&quot;: &quot;&quot;,
            &quot;masked&quot;: false,
            &quot;type&quot;: &quot;virq&quot;,
            &quot;target&quot;: 0
        }
     ]
   }
</pre>
<dl> 
<dt><b>Command xen-event-inject (Since: 8.0)</b></dt> 
<dd>Inject a Xen event channel port (interrupt) to the guest.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>port</b> (<b>int</b>) -- The port number</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;xen-event-inject&quot;, &quot;arguments&quot;: { &quot;port&quot;: 1 } }
&lt;- { &quot;return&quot;: { } }
</pre>
<h2>AUDIO</h2> <dl> 
<dt><b>Object AudiodevPerDirectionOptions (Since: 4.0)</b></dt> 
<dd>General audio backend options that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>mixing-engine</b> (<b>boolean</b>, <i>optional</i>) -- use QEMU's mixing engine to mix all streams inside QEMU and convert audio formats when not supported by the backend. When set to off, fixed-settings must be also off (default on, since 4.2)</li> <li><b>fixed-settings</b> (<b>boolean</b>, <i>optional</i>) -- use fixed settings for host input/output. When off, frequency, channels and format must not be specified (default true)</li> <li><b>frequency</b> (<b>int</b>, <i>optional</i>) -- frequency to use when using fixed settings (default 44100)</li> <li><b>channels</b> (<b>int</b>, <i>optional</i>) -- number of channels when using fixed settings (default 2)</li> <li><b>voices</b> (<b>int</b>, <i>optional</i>) -- number of voices to use (default 1)</li> <li><b>format</b> (<b>AudioFormat</b>, <i>optional</i>) -- sample format to use when using fixed settings (default s16)</li> <li><b>buffer-length</b> (<b>int</b>, <i>optional</i>) -- the buffer length in microseconds</li>
</ul>
<dl> 
<dt><b>Object AudiodevGenericOptions (Since: 4.0)</b></dt> 
<dd>Generic driver-specific options.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li>
</ul>
<dl> 
<dt><b>Object AudiodevDBusOptions (Since: 10.0)</b></dt> 
<dd>Options of the D-Bus audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>nsamples</b> (<b>int</b>, <i>optional</i>) -- set the number of samples per read/write calls (default to 480, 10ms at 48kHz).</li>
</ul>
<dl> 
<dt><b>Object AudiodevAlsaPerDirectionOptions (Since: 4.0)</b></dt> 
<dd>Options of the ALSA backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dev</b> (<b>string</b>, <i>optional</i>) -- the name of the ALSA device to use (default 'default')</li> <li><b>period-length</b> (<b>int</b>, <i>optional</i>) -- the period length in microseconds</li> <li><b>try-poll</b> (<b>boolean</b>, <i>optional</i>) -- attempt to use poll mode, falling back to non-polling access on failure (default false)</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevAlsaOptions (Since: 4.0)</b></dt> 
<dd>Options of the ALSA audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevAlsaPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevAlsaPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>threshold</b> (<b>int</b>, <i>optional</i>) -- set the threshold (in microseconds) when playback starts</li>
</ul>
<dl> 
<dt><b>Object AudiodevSndioOptions (Since: 7.2)</b></dt> 
<dd>Options of the sndio audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>dev</b> (<b>string</b>, <i>optional</i>) -- the name of the sndio device to use (default 'default')</li> <li><b>latency</b> (<b>int</b>, <i>optional</i>) -- play buffer size (in microseconds)</li>
</ul>
<dl> 
<dt><b>Object AudiodevCoreaudioPerDirectionOptions (Since: 4.0)</b></dt> 
<dd>Options of the Core Audio backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>buffer-count</b> (<b>int</b>, <i>optional</i>) -- number of buffers</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevCoreaudioOptions (Since: 4.0)</b></dt> 
<dd>Options of the coreaudio audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevCoreaudioPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevCoreaudioPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li>
</ul>
<dl> 
<dt><b>Object AudiodevDsoundOptions (Since: 4.0)</b></dt> 
<dd>Options of the DirectSound audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>latency</b> (<b>int</b>, <i>optional</i>) -- add extra latency to playback in microseconds (default 10000)</li>
</ul>
<dl> 
<dt><b>Object AudiodevJackPerDirectionOptions (Since: 5.1)</b></dt> 
<dd>Options of the JACK backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>server-name</b> (<b>string</b>, <i>optional</i>) -- select from among several possible concurrent server instances (default: environment variable $JACK_DEFAULT_SERVER if set, else &quot;default&quot;)</li> <li><b>client-name</b> (<b>string</b>, <i>optional</i>) -- the client name to use. The server will modify this name to create a unique variant, if needed unless <b>exact-name</b> is true (default: the guest's name)</li> <li><b>connect-ports</b> (<b>string</b>, <i>optional</i>) -- if set, a regular expression of JACK client port name(s) to monitor for and automatically connect to</li> <li><b>start-server</b> (<b>boolean</b>, <i>optional</i>) -- start a jack server process if one is not already present (default: false)</li> <li><b>exact-name</b> (<b>boolean</b>, <i>optional</i>) -- use the exact name requested otherwise JACK automatically generates a unique one, if needed (default: false)</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevJackOptions (Since: 5.1)</b></dt> 
<dd>Options of the JACK audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevJackPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevJackPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li>
</ul>
<dl> 
<dt><b>Object AudiodevOssPerDirectionOptions (Since: 4.0)</b></dt> 
<dd>Options of the OSS backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dev</b> (<b>string</b>, <i>optional</i>) -- file name of the OSS device (default '/dev/dsp')</li> <li><b>buffer-count</b> (<b>int</b>, <i>optional</i>) -- number of buffers</li> <li><b>try-poll</b> (<b>boolean</b>, <i>optional</i>) -- attempt to use poll mode, falling back to non-polling access on failure (default true)</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevOssOptions (Since: 4.0)</b></dt> 
<dd>Options of the OSS audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevOssPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevOssPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>try-mmap</b> (<b>boolean</b>, <i>optional</i>) -- try using memory-mapped access, falling back to non-memory-mapped access on failure (default true)</li> <li><b>exclusive</b> (<b>boolean</b>, <i>optional</i>) -- open device in exclusive mode (vmix won't work) (default false)</li> <li><b>dsp-policy</b> (<b>int</b>, <i>optional</i>) -- set the timing policy of the device (between 0 and 10, where smaller number means smaller latency but higher CPU usage) or -1 to use fragment mode (option ignored on some platforms) (default 5)</li>
</ul>
<dl> 
<dt><b>Object AudiodevPaPerDirectionOptions (Since: 4.0)</b></dt> 
<dd>Options of the Pulseaudio backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- name of the sink/source to use</li> <li><b>stream-name</b> (<b>string</b>, <i>optional</i>) -- name of the PulseAudio stream created by QEMU. Can be used to identify the stream in PulseAudio when you create multiple PulseAudio devices or run multiple QEMU instances (default: audiodev's id, since 4.2)</li> <li><b>latency</b> (<b>int</b>, <i>optional</i>) -- latency you want PulseAudio to achieve in microseconds (default 15000)</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevPaOptions (Since: 4.0)</b></dt> 
<dd>Options of the PulseAudio audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPaPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPaPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>server</b> (<b>string</b>, <i>optional</i>) -- PulseAudio server address (default: let PulseAudio choose)</li>
</ul>
<dl> 
<dt><b>Object AudiodevPipewirePerDirectionOptions (Since: 8.1)</b></dt> 
<dd>Options of the PipeWire backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>, <i>optional</i>) -- name of the sink/source to use</li> <li><b>stream-name</b> (<b>string</b>, <i>optional</i>) -- name of the PipeWire stream created by QEMU. Can be used to identify the stream in PipeWire when you create multiple PipeWire devices or run multiple QEMU instances (default: audiodev's id)</li> <li><b>latency</b> (<b>int</b>, <i>optional</i>) -- latency you want PipeWire to achieve in microseconds (default 46000)</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevPipewireOptions (Since: 8.1)</b></dt> 
<dd>Options of the PipeWire audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPipewirePerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPipewirePerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li>
</ul>
<dl> 
<dt><b>Object AudiodevSdlPerDirectionOptions (Since: 6.0)</b></dt> 
<dd>Options of the SDL audio backend that are used for both playback and recording.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>buffer-count</b> (<b>int</b>, <i>optional</i>) -- number of buffers (default 4)</li> <li>The members of <b>AudiodevPerDirectionOptions</b>.</li>
</ul>
<dl> 
<dt><b>Object AudiodevSdlOptions (Since: 6.0)</b></dt> 
<dd>Options of the SDL audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevSdlPerDirectionOptions</b>, <i>optional</i>) -- options of the recording stream</li> <li><b>out</b> (<b>AudiodevSdlPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li>
</ul>
<dl> 
<dt><b>Object AudiodevWavOptions (Since: 4.0)</b></dt> 
<dd>Options of the wav audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>in</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the capture stream</li> <li><b>out</b> (<b>AudiodevPerDirectionOptions</b>, <i>optional</i>) -- options of the playback stream</li> <li><b>path</b> (<b>string</b>, <i>optional</i>) -- name of the wav file to record (default 'qemu.wav')</li>
</ul>
<dl> 
<dt><b>Enum AudioFormat (Since: 4.0)</b></dt> 
<dd>An enumeration of possible audio formats.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>u8</b> -- unsigned 8 bit integer</li> <li><b>s8</b> -- signed 8 bit integer</li> <li><b>u16</b> -- unsigned 16 bit integer</li> <li><b>s16</b> -- signed 16 bit integer</li> <li><b>u32</b> -- unsigned 32 bit integer</li> <li><b>s32</b> -- signed 32 bit integer</li> <li><b>f32</b> -- single precision floating-point (since 5.0)</li>
</ul>
<dl> 
<dt><b>Enum AudiodevDriver (Since: 4.0)</b></dt> 
<dd>An enumeration of possible audio backend drivers.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>jack</b> -- JACK audio backend (since 5.1)</li> <li><b>none</b> -- Not documented</li> <li><b>alsa</b> -- Not documented</li> <li><b>coreaudio</b> -- Not documented</li> <li><b>dbus</b> -- Not documented</li> <li><b>dsound</b> -- Not documented</li> <li><b>oss</b> -- Not documented</li> <li><b>pa</b> -- Not documented</li> <li><b>pipewire</b> -- Not documented</li> <li><b>sdl</b> -- Not documented</li> <li><b>sndio</b> -- Not documented</li> <li><b>spice</b> -- Not documented</li> <li><b>wav</b> -- Not documented</li>
</ul>
<dl> 
<dt><b>Object Audiodev (Since: 4.0)</b></dt> 
<dd>Options of an audio backend.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- identifier of the backend</li> <li><b>driver</b> (<b>AudiodevDriver</b>) -- the backend driver to use</li> <li><b>timer-period</b> (<b>int</b>, <i>optional</i>) -- timer period (in microseconds, 0: use lowest possible)</li> <li>When <b>driver</b> is <b>none</b>: The members of <b>AudiodevGenericOptions</b>.</li> <li>When <b>driver</b> is <b>alsa</b>: The members of <b>AudiodevAlsaOptions</b>.</li> <li>When <b>driver</b> is <b>coreaudio</b>: The members of <b>AudiodevCoreaudioOptions</b>.</li> <li>When <b>driver</b> is <b>dbus</b>: The members of <b>AudiodevDBusOptions</b>.</li> <li>When <b>driver</b> is <b>dsound</b>: The members of <b>AudiodevDsoundOptions</b>.</li> <li>When <b>driver</b> is <b>jack</b>: The members of <b>AudiodevJackOptions</b>.</li> <li>When <b>driver</b> is <b>oss</b>: The members of <b>AudiodevOssOptions</b>.</li> <li>When <b>driver</b> is <b>pa</b>: The members of <b>AudiodevPaOptions</b>.</li> <li>When <b>driver</b> is <b>pipewire</b>: The members of <b>AudiodevPipewireOptions</b>.</li> <li>When <b>driver</b> is <b>sdl</b>: The members of <b>AudiodevSdlOptions</b>.</li> <li>When <b>driver</b> is <b>sndio</b>: The members of <b>AudiodevSndioOptions</b>.</li> <li>When <b>driver</b> is <b>spice</b>: The members of <b>AudiodevGenericOptions</b>.</li> <li>When <b>driver</b> is <b>wav</b>: The members of <b>AudiodevWavOptions</b>.</li>
</ul>
<dl> 
<dt><b>Command query-audiodevs (Since: 8.0)</b></dt> 
<dd>Return information about audiodev configuration</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>Audiodev</b><b>]</b></dd>
</dl>
<h2>ACPI</h2> <dl> 
<dt><b>Object AcpiTableOptions (Since: 1.5)</b></dt> 
<dd>Specify an ACPI table on the command line to load. <p>At most one of <b>file</b> and <b>data</b> can be specified. The list of files specified by any one of them is loaded and concatenated in order. If both are omitted, <b>data</b> is implied.</p> <p>Other fields / optargs can be used to override fields of the generic ACPI table header; refer to the ACPI specification 5.0, section 5.2.6 System Description Table Header. If a header field is not overridden, then the corresponding value from the concatenated blob is used (in case of <b>file</b>), or it is filled in with a hard-coded value (in case of <b>data</b>).</p> <p>String fields are copied into the matching ACPI member from lowest address upwards, and silently truncated / NUL-padded to length.</p> </dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>sig</b> (<b>string</b>, <i>optional</i>) -- table signature / identifier (4 bytes)</li> <li><b>rev</b> (<b>int</b>, <i>optional</i>) -- table revision number (dependent on signature, 1 byte)</li> <li><b>oem_id</b> (<b>string</b>, <i>optional</i>) -- OEM identifier (6 bytes)</li> <li><b>oem_table_id</b> (<b>string</b>, <i>optional</i>) -- OEM table identifier (8 bytes)</li> <li><b>oem_rev</b> (<b>int</b>, <i>optional</i>) -- OEM-supplied revision number (4 bytes)</li> <li><b>asl_compiler_id</b> (<b>string</b>, <i>optional</i>) -- identifier of the utility that created the table (4 bytes)</li> <li><b>asl_compiler_rev</b> (<b>int</b>, <i>optional</i>) -- revision number of the utility that created the table (4 bytes)</li> <li><b>file</b> (<b>string</b>, <i>optional</i>) -- colon (:) separated list of pathnames to load and concatenate as table data. The resultant binary blob is expected to have an ACPI table header. At least one file is required. This field excludes <b>data</b>.</li> <li><b>data</b> (<b>string</b>, <i>optional</i>) -- colon (:) separated list of pathnames to load and concatenate as table data. The resultant binary blob must not have an ACPI table header. At least one file is required. This field excludes <b>file</b>.</li>
</ul>
<dl> 
<dt><b>Enum ACPISlotType</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>DIMM</b> -- memory slot</li> <li><b>CPU</b> -- logical CPU slot (since 2.7)</li>
</ul>
<dl> 
<dt><b>Object ACPIOSTInfo (Since: 2.1)</b></dt> 
<dd>OSPM Status Indication for a device. For description of possible values of <b>source</b> and <b>status</b> fields see &quot;_OST (OSPM Status Indication)&quot; chapter of ACPI5.0 spec.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>string</b>, <i>optional</i>) -- device ID associated with slot</li> <li><b>slot</b> (<b>string</b>) -- slot ID, unique per slot of a given <b>slot-type</b></li> <li><b>slot-type</b> (<b>ACPISlotType</b>) -- type of the slot</li> <li><b>source</b> (<b>int</b>) -- an integer containing the source event</li> <li><b>status</b> (<b>int</b>) -- an integer containing the status code</li>
</ul>
<dl> 
<dt><b>Command query-acpi-ospm-status (Since: 2.1)</b></dt> 
<dd>Return a list of <b>ACPIOSTInfo</b> for devices that support status reporting via ACPI _OST method.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>ACPIOSTInfo</b><b>]</b></dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-acpi-ospm-status&quot; }
&lt;- { &quot;return&quot;: [ { &quot;device&quot;: &quot;d1&quot;, &quot;slot&quot;: &quot;0&quot;, &quot;slot-type&quot;: &quot;DIMM&quot;, &quot;source&quot;: 1, &quot;status&quot;: 0},
                 { &quot;slot&quot;: &quot;1&quot;, &quot;slot-type&quot;: &quot;DIMM&quot;, &quot;source&quot;: 0, &quot;status&quot;: 0},
                 { &quot;slot&quot;: &quot;2&quot;, &quot;slot-type&quot;: &quot;DIMM&quot;, &quot;source&quot;: 0, &quot;status&quot;: 0},
                 { &quot;slot&quot;: &quot;3&quot;, &quot;slot-type&quot;: &quot;DIMM&quot;, &quot;source&quot;: 0, &quot;status&quot;: 0}
   ]}
</pre>
<dl> 
<dt><b>Event ACPI_DEVICE_OST (Since: 2.1)</b></dt> 
<dd>Emitted when guest executes ACPI _OST method.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>info</b> (<b>ACPIOSTInfo</b>) -- OSPM Status Indication</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;event&quot;: &quot;ACPI_DEVICE_OST&quot;,
     &quot;data&quot;: { &quot;info&quot;: { &quot;device&quot;: &quot;d1&quot;, &quot;slot&quot;: &quot;0&quot;,
                         &quot;slot-type&quot;: &quot;DIMM&quot;, &quot;source&quot;: 1, &quot;status&quot;: 0 } },
     &quot;timestamp&quot;: { &quot;seconds&quot;: 1265044230, &quot;microseconds&quot;: 450486 } }
</pre>
<p>== GHESv2 CPER Error Injection</p>
<p>Defined since ACPI Specification 6.1, section 18.3.2.8 Generic Hardware Error Source version 2. See:</p>
<p>&lt;https://uefi.org/sites/default/files/resources/ACPI_6_1.pdf&gt;</p> <dl> 
<dt><b>Command inject-ghes-v2-error (Since: 10.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Inject an error with additional ACPI 6.1 GHESv2 error information</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>cper</b> (<b>string</b>) -- contains a base64 encoded string with raw data for a single CPER record with Generic Error Status Block, Generic Error Data Entry and generic error data payload, as described at &lt;https://uefi.org/specs/UEFI/2.10/Apx_N_Common_Platform_Error_Record.html#format&gt;</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is experimental.</dd>
</dl>
<h2>PCI</h2> <dl> 
<dt><b>Object PciMemoryRange (Since: 0.14)</b></dt> 
<dd>A PCI device memory region</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>base</b> (<b>int</b>) -- the starting address (guest physical)</li> <li><b>limit</b> (<b>int</b>) -- the ending address (guest physical)</li>
</ul>
<dl> 
<dt><b>Object PciMemoryRegion (Since: 0.14)</b></dt> 
<dd>Information about a PCI device I/O region.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bar</b> (<b>int</b>) -- the index of the Base Address Register for this region</li> <li><b>type</b> (<b>string</b>) -- .INDENT 2.0</li> <li>'io' if the region is a PIO region</li> <li>'memory' if the region is a MMIO region</li>
</ul>

<ul> <li><b>address</b> (<b>int</b>) -- memory address</li> <li><b>size</b> (<b>int</b>) -- memory size</li> <li><b>prefetch</b> (<b>boolean</b>, <i>optional</i>) -- if <b>type</b> is 'memory', true if the memory is prefetchable</li> <li><b>mem_type_64</b> (<b>boolean</b>, <i>optional</i>) -- if <b>type</b> is 'memory', true if the BAR is 64-bit</li>
</ul>
<dl> 
<dt><b>Object PciBusInfo (Since: 2.4)</b></dt> 
<dd>Information about a bus of a PCI Bridge device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>number</b> (<b>int</b>) -- primary bus interface number. This should be the number of the bus the device resides on.</li> <li><b>secondary</b> (<b>int</b>) -- secondary bus interface number. This is the number of the main bus for the bridge</li> <li><b>subordinate</b> (<b>int</b>) -- This is the highest number bus that resides below the bridge.</li> <li><b>io_range</b> (<b>PciMemoryRange</b>) -- The PIO range for all devices on this bridge</li> <li><b>memory_range</b> (<b>PciMemoryRange</b>) -- The MMIO range for all devices on this bridge</li> <li><b>prefetchable_range</b> (<b>PciMemoryRange</b>) -- The range of prefetchable MMIO for all devices on this bridge</li>
</ul>
<dl> 
<dt><b>Object PciBridgeInfo (Since: 0.14)</b></dt> 
<dd>Information about a PCI Bridge device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bus</b> (<b>PciBusInfo</b>) -- information about the bus the device resides on</li> <li><b>devices</b> (<b>[</b><b>PciDeviceInfo</b><b>]</b>, <i>optional</i>) -- a list of <b>PciDeviceInfo</b> for each device on this bridge</li>
</ul>
<dl> 
<dt><b>Object PciDeviceClass (Since: 2.4)</b></dt> 
<dd>Information about the Class of a PCI device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>desc</b> (<b>string</b>, <i>optional</i>) -- a string description of the device's class (not stable, and should only be treated as informational)</li> <li><b>class</b> (<b>int</b>) -- the class code of the device</li>
</ul>
<dl> 
<dt><b>Object PciDeviceId (Since: 2.4)</b></dt> 
<dd>Information about the Id of a PCI device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device</b> (<b>int</b>) -- the PCI device id</li> <li><b>vendor</b> (<b>int</b>) -- the PCI vendor id</li> <li><b>subsystem</b> (<b>int</b>, <i>optional</i>) -- the PCI subsystem id (since 3.1)</li> <li><b>subsystem-vendor</b> (<b>int</b>, <i>optional</i>) -- the PCI subsystem vendor id (since 3.1)</li>
</ul>
<dl> 
<dt><b>Object PciDeviceInfo (Since: 0.14)</b></dt> 
<dd>Information about a PCI device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bus</b> (<b>int</b>) -- the bus number of the device</li> <li><b>slot</b> (<b>int</b>) -- the slot the device is located in</li> <li><b>function</b> (<b>int</b>) -- the function of the slot used by the device</li> <li><b>class_info</b> (<b>PciDeviceClass</b>) -- the class of the device</li> <li><b>id</b> (<b>PciDeviceId</b>) -- the PCI device id</li> <li><b>irq</b> (<b>int</b>, <i>optional</i>) -- if an IRQ is assigned to the device, the IRQ number</li> <li><b>irq_pin</b> (<b>int</b>) -- the IRQ pin, zero means no IRQ (since 5.1)</li> <li><b>qdev_id</b> (<b>string</b>) -- the device name of the PCI device</li> <li><b>pci_bridge</b> (<b>PciBridgeInfo</b>, <i>optional</i>) -- if the device is a PCI bridge, the bridge information</li> <li><b>regions</b> (<b>[</b><b>PciMemoryRegion</b><b>]</b>) -- a list of the PCI I/O regions associated with the device</li>
</ul>
<dl> 
<dt><b>Object PciInfo (Since: 0.14)</b></dt> 
<dd>Information about a PCI bus</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>bus</b> (<b>int</b>) -- the bus index</li> <li><b>devices</b> (<b>[</b><b>PciDeviceInfo</b><b>]</b>) -- a list of devices on this bus</li>
</ul>
<dl> 
<dt><b>Command query-pci (Since: 0.14)</b></dt> 
<dd>Return information about the PCI bus topology of the guest.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>PciInfo</b><b>]</b> -- a list of info for each PCI bus. Each bus is represented by a json-object, which has a key with a json-array of all PCI devices attached to it. Each device is represented by a json-object.</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;query-pci&quot; }
&lt;- { &quot;return&quot;: [
         {
            &quot;bus&quot;: 0,
            &quot;devices&quot;: [
               {
                  &quot;bus&quot;: 0,
                  &quot;qdev_id&quot;: &quot;&quot;,
                  &quot;slot&quot;: 0,
                  &quot;class_info&quot;: {
                     &quot;class&quot;: 1536,
                     &quot;desc&quot;: &quot;Host bridge&quot;
                  },
                  &quot;id&quot;: {
                     &quot;device&quot;: 32902,
                     &quot;vendor&quot;: 4663
                  },
                  &quot;function&quot;: 0,
                  &quot;regions&quot;: [
                  ]
               },
               {
                  &quot;bus&quot;: 0,
                  &quot;qdev_id&quot;: &quot;&quot;,
                  &quot;slot&quot;: 1,
                  &quot;class_info&quot;: {
                     &quot;class&quot;: 1537,
                     &quot;desc&quot;: &quot;ISA bridge&quot;
                  },
                  &quot;id&quot;: {
                     &quot;device&quot;: 32902,
                     &quot;vendor&quot;: 28672
                  },
                  &quot;function&quot;: 0,
                  &quot;regions&quot;: [
                  ]
               },
               {
                  &quot;bus&quot;: 0,
                  &quot;qdev_id&quot;: &quot;&quot;,
                  &quot;slot&quot;: 1,
                  &quot;class_info&quot;: {
                     &quot;class&quot;: 257,
                     &quot;desc&quot;: &quot;IDE controller&quot;
                  },
                  &quot;id&quot;: {
                     &quot;device&quot;: 32902,
                     &quot;vendor&quot;: 28688
                  },
                  &quot;function&quot;: 1,
                  &quot;regions&quot;: [
                     {
                        &quot;bar&quot;: 4,
                        &quot;size&quot;: 16,
                        &quot;address&quot;: 49152,
                        &quot;type&quot;: &quot;io&quot;
                     }
                  ]
               },
               {
                  &quot;bus&quot;: 0,
                  &quot;qdev_id&quot;: &quot;&quot;,
                  &quot;slot&quot;: 2,
                  &quot;class_info&quot;: {
                     &quot;class&quot;: 768,
                     &quot;desc&quot;: &quot;VGA controller&quot;
                  },
                  &quot;id&quot;: {
                     &quot;device&quot;: 4115,
                     &quot;vendor&quot;: 184
                  },
                  &quot;function&quot;: 0,
                  &quot;regions&quot;: [
                     {
                        &quot;prefetch&quot;: true,
                        &quot;mem_type_64&quot;: false,
                        &quot;bar&quot;: 0,
                        &quot;size&quot;: 33554432,
                        &quot;address&quot;: 4026531840,
                        &quot;type&quot;: &quot;memory&quot;
                     },
                     {
                        &quot;prefetch&quot;: false,
                        &quot;mem_type_64&quot;: false,
                        &quot;bar&quot;: 1,
                        &quot;size&quot;: 4096,
                        &quot;address&quot;: 4060086272,
                        &quot;type&quot;: &quot;memory&quot;
                     },
                     {
                        &quot;prefetch&quot;: false,
                        &quot;mem_type_64&quot;: false,
                        &quot;bar&quot;: 6,
                        &quot;size&quot;: 65536,
                        &quot;address&quot;: -1,
                        &quot;type&quot;: &quot;memory&quot;
                     }
                  ]
               },
               {
                  &quot;bus&quot;: 0,
                  &quot;qdev_id&quot;: &quot;&quot;,
                  &quot;irq&quot;: 11,
                  &quot;slot&quot;: 4,
                  &quot;class_info&quot;: {
                     &quot;class&quot;: 1280,
                     &quot;desc&quot;: &quot;RAM controller&quot;
                  },
                  &quot;id&quot;: {
                     &quot;device&quot;: 6900,
                     &quot;vendor&quot;: 4098
                  },
                  &quot;function&quot;: 0,
                  &quot;regions&quot;: [
                     {
                        &quot;bar&quot;: 0,
                        &quot;size&quot;: 32,
                        &quot;address&quot;: 49280,
                        &quot;type&quot;: &quot;io&quot;
                     }
                  ]
               }
            ]
         }
      ]
   }
</pre>
<p>This example has been shortened as the real response is too long.</p><h2>STATISTICS</h2> <dl> 
<dt><b>Enum StatsType (Since: 7.1)</b></dt> 
<dd>Enumeration of statistics types</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cumulative</b> -- stat is cumulative; value can only increase.</li> <li><b>instant</b> -- stat is instantaneous; value can increase or decrease.</li> <li><b>peak</b> -- stat is the peak value; value can only increase.</li> <li><b>linear-histogram</b> -- stat is a linear histogram.</li> <li><b>log2-histogram</b> -- stat is a logarithmic histogram, with one bucket for each power of two.</li>
</ul>
<dl> 
<dt><b>Enum StatsUnit (Since: 7.1)</b></dt> 
<dd>Enumeration of unit of measurement for statistics</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>bytes</b> -- stat reported in bytes.</li> <li><b>seconds</b> -- stat reported in seconds.</li> <li><b>cycles</b> -- stat reported in clock cycles.</li> <li><b>boolean</b> -- stat is a boolean value.</li>
</ul>
<dl> 
<dt><b>Enum StatsProvider (Since: 7.1)</b></dt> 
<dd>Enumeration of statistics providers.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>kvm</b> -- since 7.1</li> <li><b>cryptodev</b> -- since 8.0</li>
</ul>
<dl> 
<dt><b>Enum StatsTarget (Since: 7.1)</b></dt> 
<dd>The kinds of objects on which one can request statistics.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>vm</b> -- statistics that apply to the entire virtual machine or the entire QEMU process.</li> <li><b>vcpu</b> -- statistics that apply to a single virtual CPU.</li> <li><b>cryptodev</b> -- statistics that apply to a crypto device (since 8.0)</li>
</ul>
<dl> 
<dt><b>Object StatsRequest (Since: 7.1)</b></dt> 
<dd>Indicates a set of statistics that should be returned by <b>query-stats</b>.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>provider</b> (<b>StatsProvider</b>) -- provider for which to return statistics.</li> <li><b>names</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- statistics to be returned (all if omitted).</li>
</ul>
<dl> 
<dt><b>Object StatsVCPUFilter (Since: 7.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>vcpus</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- list of QOM paths for the desired vCPU objects.</dd>
</dl>
<dl> 
<dt><b>Object StatsFilter (Since: 7.1)</b></dt> 
<dd>The arguments to the <b>query-stats</b> command; specifies a target for which to request statistics and optionally the required subset of information for that target.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>target</b> (<b>StatsTarget</b>) -- the kind of objects to query. Note that each possible target may enable additional filtering options</li> <li><b>providers</b> (<b>[</b><b>StatsRequest</b><b>]</b>, <i>optional</i>) -- which providers to request statistics from, and optionally which named values to return within each provider</li> <li>When <b>target</b> is <b>vcpu</b>: The members of <b>StatsVCPUFilter</b>.</li>
</ul>
<dl> 
<dt><b>Alternate StatsValue (Since: 7.1)</b></dt> 

</dl> <dl> 
<dt><b>Alternatives</b></dt> 

</dl> <ul> <li><b>scalar</b> (<b>int</b>) -- single unsigned 64-bit integers.</li> <li><b>boolean</b> (<b>boolean</b>) -- single boolean value.</li> <li><b>list</b> (<b>[</b><b>int</b><b>]</b>) -- list of unsigned 64-bit integers (used for histograms).</li>
</ul>
<dl> 
<dt><b>Object Stats (Since: 7.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- name of stat.</li> <li><b>value</b> (<b>StatsValue</b>) -- stat value.</li>
</ul>
<dl> 
<dt><b>Object StatsResult (Since: 7.1)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>provider</b> (<b>StatsProvider</b>) -- provider for this set of statistics.</li> <li><b>qom-path</b> (<b>string</b>, <i>optional</i>) -- Path to the object for which the statistics are returned, if the object is exposed in the QOM tree</li> <li><b>stats</b> (<b>[</b><b>Stats</b><b>]</b>) -- list of statistics.</li>
</ul>
<dl> 
<dt><b>Command query-stats (Since: 7.1)</b></dt> 
<dd>Return runtime-collected statistics for objects such as the VM or its vCPUs. <p>The arguments are a <b>StatsFilter</b> and specify the provider and objects to return statistics about.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>StatsFilter</b>.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>StatsResult</b><b>]</b> -- a list of statistics, one for each provider and object (e.g., for each vCPU).</dd>
</dl>
<dl> 
<dt><b>Object StatsSchemaValue (Since: 7.1)</b></dt> 
<dd>Schema for a single statistic.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- name of the statistic; each element of the schema is uniquely identified by a target, a provider (both available in <b>StatsSchema</b>) and the name.</li> <li><b>type</b> (<b>StatsType</b>) -- kind of statistic.</li> <li><b>unit</b> (<b>StatsUnit</b>, <i>optional</i>) -- basic unit of measure for the statistic; if missing, the statistic is a simple number or counter.</li> <li><b>base</b> (<b>int</b>, <i>optional</i>) -- base for the multiple of <b>unit</b> in which the statistic is measured. Only present if <b>exponent</b> is non-zero; <b>base</b> and <b>exponent</b> together form a SI prefix (e.g., _nano-_ for <b>base=10</b> and <b>exponent=-9</b>) or IEC binary prefix (e.g. _kibi-_ for <b>base=2</b> and <b>exponent=10</b>)</li> <li><b>exponent</b> (<b>int</b>) -- exponent for the multiple of <b>unit</b> in which the statistic is expressed, or 0 for the basic unit</li> <li><b>bucket-size</b> (<b>int</b>, <i>optional</i>) -- Present when <b>type</b> is &quot;linear-histogram&quot;, contains the width of each bucket of the histogram.</li>
</ul>
<dl> 
<dt><b>Object StatsSchema (Since: 7.1)</b></dt> 
<dd>Schema for all available statistics for a provider and target.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>provider</b> (<b>StatsProvider</b>) -- provider for this set of statistics.</li> <li><b>target</b> (<b>StatsTarget</b>) -- the kind of object that can be queried through the provider.</li> <li><b>stats</b> (<b>[</b><b>StatsSchemaValue</b><b>]</b>) -- list of statistics.</li>
</ul>
<dl> 
<dt><b>Command query-stats-schemas (Since: 7.1)</b></dt> 
<dd>Return the schema for all available runtime-collected statistics.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>provider</b> (<b>StatsProvider</b>, <i>optional</i>) -- a provider to restrict the query to.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>StatsSchema</b><b>]</b></dd>
</dl>
<p><b>Note:</b></p> <p>Runtime-collected statistics and their names fall outside QEMU's usual deprecation policies. QEMU will try to keep the set of available data stable, together with their names, but will not guarantee stability at all costs; the same is true of providers that source statistics externally, e.g. from Linux. For example, if the same value is being tracked with different names on different architectures or by different providers, one of them might be renamed. A statistic might go away if an algorithm is changed or some code is removed; changing a default might cause previously useful statistics to always report 0. Such changes, however, are expected to be rare.</p><h2>VIRTIO DEVICES</h2> <dl> 
<dt><b>Object VirtioInfo (Since: 7.2)</b></dt> 
<dd>Basic information about a given VirtIODevice</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- The VirtIODevice's canonical QOM path</li> <li><b>name</b> (<b>string</b>) -- Name of the VirtIODevice</li>
</ul>
<dl> 
<dt><b>Command x-query-virtio (Since: 7.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Return a list of all realized VirtIODevices</p> </dd>
</dl> <dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>VirtioInfo</b><b>]</b> -- List of gathered VirtIODevices</dd>
</dl>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-query-virtio&quot; }
&lt;- { &quot;return&quot;: [
         {
             &quot;name&quot;: &quot;virtio-input&quot;,
             &quot;path&quot;: &quot;/machine/peripheral-anon/device[4]/virtio-backend&quot;
         },
         {
             &quot;name&quot;: &quot;virtio-crypto&quot;,
             &quot;path&quot;: &quot;/machine/peripheral/crypto0/virtio-backend&quot;
         },
         {
             &quot;name&quot;: &quot;virtio-scsi&quot;,
             &quot;path&quot;: &quot;/machine/peripheral-anon/device[2]/virtio-backend&quot;
         },
         {
             &quot;name&quot;: &quot;virtio-net&quot;,
             &quot;path&quot;: &quot;/machine/peripheral-anon/device[1]/virtio-backend&quot;
         },
         {
             &quot;name&quot;: &quot;virtio-serial&quot;,
             &quot;path&quot;: &quot;/machine/peripheral-anon/device[0]/virtio-backend&quot;
         }
     ]
   }
</pre>
<dl> 
<dt><b>Object VhostStatus (Since: 7.2)</b></dt> 
<dd>Information about a vhost device. This information will only be displayed if the vhost device is active.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>n-mem-sections</b> (<b>int</b>) -- vhost_dev n_mem_sections</li> <li><b>n-tmp-sections</b> (<b>int</b>) -- vhost_dev n_tmp_sections</li> <li><b>nvqs</b> (<b>int</b>) -- vhost_dev nvqs (number of virtqueues being used)</li> <li><b>vq-index</b> (<b>int</b>) -- vhost_dev vq_index</li> <li><b>features</b> (<b>VirtioDeviceFeatures</b>) -- vhost_dev features</li> <li><b>acked-features</b> (<b>VirtioDeviceFeatures</b>) -- vhost_dev acked_features</li> <li><b>backend-features</b> (<b>VirtioDeviceFeatures</b>) -- vhost_dev backend_features</li> <li><b>protocol-features</b> (<b>VhostDeviceProtocols</b>) -- vhost_dev protocol_features</li> <li><b>max-queues</b> (<b>int</b>) -- vhost_dev max_queues</li> <li><b>backend-cap</b> (<b>int</b>) -- vhost_dev backend_cap</li> <li><b>log-enabled</b> (<b>boolean</b>) -- vhost_dev log_enabled flag</li> <li><b>log-size</b> (<b>int</b>) -- vhost_dev log_size</li>
</ul>
<dl> 
<dt><b>Object VirtioStatus (Since: 7.2)</b></dt> 
<dd>Full status of the virtio device with most VirtIODevice members. Also includes the full status of the corresponding vhost device if the vhost device is active.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- VirtIODevice name</li> <li><b>device-id</b> (<b>int</b>) -- VirtIODevice ID</li> <li><b>vhost-started</b> (<b>boolean</b>) -- VirtIODevice vhost_started flag</li> <li><b>guest-features</b> (<b>VirtioDeviceFeatures</b>) -- VirtIODevice guest_features</li> <li><b>host-features</b> (<b>VirtioDeviceFeatures</b>) -- VirtIODevice host_features</li> <li><b>backend-features</b> (<b>VirtioDeviceFeatures</b>) -- VirtIODevice backend_features</li> <li><b>device-endian</b> (<b>string</b>) -- VirtIODevice device_endian</li> <li><b>num-vqs</b> (<b>int</b>) -- VirtIODevice virtqueue count. This is the number of active virtqueues being used by the VirtIODevice.</li> <li><b>status</b> (<b>VirtioDeviceStatus</b>) -- VirtIODevice configuration status (<b>VirtioDeviceStatus</b>)</li> <li><b>isr</b> (<b>int</b>) -- VirtIODevice ISR</li> <li><b>queue-sel</b> (<b>int</b>) -- VirtIODevice queue_sel</li> <li><b>vm-running</b> (<b>boolean</b>) -- VirtIODevice vm_running flag</li> <li><b>broken</b> (<b>boolean</b>) -- VirtIODevice broken flag</li> <li><b>disabled</b> (<b>boolean</b>) -- VirtIODevice disabled flag</li> <li><b>use-started</b> (<b>boolean</b>) -- VirtIODevice use_started flag</li> <li><b>started</b> (<b>boolean</b>) -- VirtIODevice started flag</li> <li><b>start-on-kick</b> (<b>boolean</b>) -- VirtIODevice start_on_kick flag</li> <li><b>disable-legacy-check</b> (<b>boolean</b>) -- VirtIODevice disabled_legacy_check flag</li> <li><b>bus-name</b> (<b>string</b>) -- VirtIODevice bus_name</li> <li><b>use-guest-notifier-mask</b> (<b>boolean</b>) -- VirtIODevice use_guest_notifier_mask flag</li> <li><b>vhost-dev</b> (<b>VhostStatus</b>, <i>optional</i>) -- Corresponding vhost device info for a given VirtIODevice. Present if the given VirtIODevice has an active vhost device.</li>
</ul>
<dl> 
<dt><b>Command x-query-virtio-status (Since: 7.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Poll for a comprehensive status of a given virtio device</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>path</b> (<b>string</b>) -- Canonical QOM path of the VirtIODevice</dd>
</dl>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>VirtioStatus</b> -- Status of the virtio device</dd>
</dl>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Poll for the status of virtio-crypto (no vhost-crypto active)</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-query-virtio-status&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral/crypto0/virtio-backend&quot; }
   }
&lt;- { &quot;return&quot;: {
         &quot;device-endian&quot;: &quot;little&quot;,
         &quot;bus-name&quot;: &quot;&quot;,
         &quot;disable-legacy-check&quot;: false,
         &quot;name&quot;: &quot;virtio-crypto&quot;,
         &quot;started&quot;: true,
         &quot;device-id&quot;: 20,
         &quot;backend-features&quot;: {
             &quot;transports&quot;: [],
             &quot;dev-features&quot;: []
         },
         &quot;start-on-kick&quot;: false,
         &quot;isr&quot;: 1,
         &quot;broken&quot;: false,
         &quot;status&quot;: {
             &quot;statuses&quot;: [
                 &quot;VIRTIO_CONFIG_S_ACKNOWLEDGE: Valid virtio device found&quot;,
                 &quot;VIRTIO_CONFIG_S_DRIVER: Guest OS compatible with device&quot;,
                 &quot;VIRTIO_CONFIG_S_FEATURES_OK: Feature negotiation complete&quot;,
                 &quot;VIRTIO_CONFIG_S_DRIVER_OK: Driver setup and ready&quot;
             ]
         },
         &quot;num-vqs&quot;: 2,
         &quot;guest-features&quot;: {
             &quot;dev-features&quot;: [],
             &quot;transports&quot;: [
                 &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                 &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                 &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;
             ]
         },
         &quot;host-features&quot;: {
             &quot;unknown-dev-features&quot;: 1073741824,
             &quot;unknown-dev-features2&quot;: 0,
             &quot;dev-features&quot;: [],
             &quot;transports&quot;: [
                 &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                 &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                 &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;,
                 &quot;VIRTIO_F_ANY_LAYOUT: Device accepts arbitrary desc. layouts&quot;,
                 &quot;VIRTIO_F_NOTIFY_ON_EMPTY: Notify when device runs out of avail. descs. on VQ&quot;
             ]
         },
         &quot;use-guest-notifier-mask&quot;: true,
         &quot;vm-running&quot;: true,
         &quot;queue-sel&quot;: 1,
         &quot;disabled&quot;: false,
         &quot;vhost-started&quot;: false,
         &quot;use-started&quot;: true
     }
   }
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Poll for the status of virtio-net (vhost-net is active)</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-query-virtio-status&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral-anon/device[1]/virtio-backend&quot; }
   }
&lt;- { &quot;return&quot;: {
         &quot;device-endian&quot;: &quot;little&quot;,
         &quot;bus-name&quot;: &quot;&quot;,
         &quot;disabled-legacy-check&quot;: false,
         &quot;name&quot;: &quot;virtio-net&quot;,
         &quot;started&quot;: true,
         &quot;device-id&quot;: 1,
         &quot;vhost-dev&quot;: {
             &quot;n-tmp-sections&quot;: 4,
             &quot;n-mem-sections&quot;: 4,
             &quot;max-queues&quot;: 1,
             &quot;backend-cap&quot;: 2,
             &quot;log-size&quot;: 0,
             &quot;backend-features&quot;: {
                 &quot;dev-features&quot;: [],
                 &quot;transports&quot;: []
             },
             &quot;nvqs&quot;: 2,
             &quot;protocol-features&quot;: {
                 &quot;protocols&quot;: []
             },
             &quot;vq-index&quot;: 0,
             &quot;log-enabled&quot;: false,
             &quot;acked-features&quot;: {
                 &quot;dev-features&quot;: [
                     &quot;VIRTIO_NET_F_MRG_RXBUF: Driver can merge receive buffers&quot;
                 ],
                 &quot;transports&quot;: [
                     &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                     &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                     &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;
                 ]
             },
             &quot;features&quot;: {
                 &quot;dev-features&quot;: [
                     &quot;VHOST_F_LOG_ALL: Logging write descriptors supported&quot;,
                     &quot;VIRTIO_NET_F_MRG_RXBUF: Driver can merge receive buffers&quot;
                 ],
                 &quot;transports&quot;: [
                     &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                     &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                     &quot;VIRTIO_F_IOMMU_PLATFORM: Device can be used on IOMMU platform&quot;,
                     &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;,
                     &quot;VIRTIO_F_ANY_LAYOUT: Device accepts arbitrary desc. layouts&quot;,
                     &quot;VIRTIO_F_NOTIFY_ON_EMPTY: Notify when device runs out of avail. descs. on VQ&quot;
                 ]
             }
         },
         &quot;backend-features&quot;: {
             &quot;dev-features&quot;: [
                 &quot;VHOST_USER_F_PROTOCOL_FEATURES: Vhost-user protocol features negotiation supported&quot;,
                 &quot;VIRTIO_NET_F_GSO: Handling GSO-type packets supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_MAC_ADDR: MAC address set through control channel&quot;,
                 &quot;VIRTIO_NET_F_GUEST_ANNOUNCE: Driver sending gratuitous packets supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_RX_EXTRA: Extra RX mode control supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_VLAN: Control channel VLAN filtering supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_RX: Control channel RX mode supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_VQ: Control channel available&quot;,
                 &quot;VIRTIO_NET_F_STATUS: Configuration status field available&quot;,
                 &quot;VIRTIO_NET_F_MRG_RXBUF: Driver can merge receive buffers&quot;,
                 &quot;VIRTIO_NET_F_HOST_UFO: Device can receive UFO&quot;,
                 &quot;VIRTIO_NET_F_HOST_ECN: Device can receive TSO with ECN&quot;,
                 &quot;VIRTIO_NET_F_HOST_TSO6: Device can receive TSOv6&quot;,
                 &quot;VIRTIO_NET_F_HOST_TSO4: Device can receive TSOv4&quot;,
                 &quot;VIRTIO_NET_F_GUEST_UFO: Driver can receive UFO&quot;,
                 &quot;VIRTIO_NET_F_GUEST_ECN: Driver can receive TSO with ECN&quot;,
                 &quot;VIRTIO_NET_F_GUEST_TSO6: Driver can receive TSOv6&quot;,
                 &quot;VIRTIO_NET_F_GUEST_TSO4: Driver can receive TSOv4&quot;,
                 &quot;VIRTIO_NET_F_MAC: Device has given MAC address&quot;,
                 &quot;VIRTIO_NET_F_CTRL_GUEST_OFFLOADS: Control channel offloading reconfig. supported&quot;,
                 &quot;VIRTIO_NET_F_GUEST_CSUM: Driver handling packets with partial checksum supported&quot;,
                 &quot;VIRTIO_NET_F_CSUM: Device handling packets with partial checksum supported&quot;
             ],
             &quot;transports&quot;: [
                 &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                 &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                 &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;,
                 &quot;VIRTIO_F_ANY_LAYOUT: Device accepts arbitrary desc. layouts&quot;,
                 &quot;VIRTIO_F_NOTIFY_ON_EMPTY: Notify when device runs out of avail. descs. on VQ&quot;
             ]
         },
         &quot;start-on-kick&quot;: false,
         &quot;isr&quot;: 1,
         &quot;broken&quot;: false,
         &quot;status&quot;: {
             &quot;statuses&quot;: [
                 &quot;VIRTIO_CONFIG_S_ACKNOWLEDGE: Valid virtio device found&quot;,
                 &quot;VIRTIO_CONFIG_S_DRIVER: Guest OS compatible with device&quot;,
                 &quot;VIRTIO_CONFIG_S_FEATURES_OK: Feature negotiation complete&quot;,
                 &quot;VIRTIO_CONFIG_S_DRIVER_OK: Driver setup and ready&quot;
             ]
         },
         &quot;num-vqs&quot;: 3,
         &quot;guest-features&quot;: {
             &quot;dev-features&quot;: [
                 &quot;VIRTIO_NET_F_CTRL_MAC_ADDR: MAC address set through control channel&quot;,
                 &quot;VIRTIO_NET_F_GUEST_ANNOUNCE: Driver sending gratuitous packets supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_VLAN: Control channel VLAN filtering supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_RX: Control channel RX mode supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_VQ: Control channel available&quot;,
                 &quot;VIRTIO_NET_F_STATUS: Configuration status field available&quot;,
                 &quot;VIRTIO_NET_F_MRG_RXBUF: Driver can merge receive buffers&quot;,
                 &quot;VIRTIO_NET_F_HOST_UFO: Device can receive UFO&quot;,
                 &quot;VIRTIO_NET_F_HOST_ECN: Device can receive TSO with ECN&quot;,
                 &quot;VIRTIO_NET_F_HOST_TSO6: Device can receive TSOv6&quot;,
                 &quot;VIRTIO_NET_F_HOST_TSO4: Device can receive TSOv4&quot;,
                 &quot;VIRTIO_NET_F_GUEST_UFO: Driver can receive UFO&quot;,
                 &quot;VIRTIO_NET_F_GUEST_ECN: Driver can receive TSO with ECN&quot;,
                 &quot;VIRTIO_NET_F_GUEST_TSO6: Driver can receive TSOv6&quot;,
                 &quot;VIRTIO_NET_F_GUEST_TSO4: Driver can receive TSOv4&quot;,
                 &quot;VIRTIO_NET_F_MAC: Device has given MAC address&quot;,
                 &quot;VIRTIO_NET_F_CTRL_GUEST_OFFLOADS: Control channel offloading reconfig. supported&quot;,
                 &quot;VIRTIO_NET_F_GUEST_CSUM: Driver handling packets with partial checksum supported&quot;,
                 &quot;VIRTIO_NET_F_CSUM: Device handling packets with partial checksum supported&quot;
             ],
             &quot;transports&quot;: [
                 &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                 &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                 &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;
            ]
         },
         &quot;host-features&quot;: {
             &quot;dev-features&quot;: [
                 &quot;VHOST_USER_F_PROTOCOL_FEATURES: Vhost-user protocol features negotiation supported&quot;,
                 &quot;VIRTIO_NET_F_GSO: Handling GSO-type packets supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_MAC_ADDR: MAC address set through control channel&quot;,
                 &quot;VIRTIO_NET_F_GUEST_ANNOUNCE: Driver sending gratuitous packets supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_RX_EXTRA: Extra RX mode control supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_VLAN: Control channel VLAN filtering supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_RX: Control channel RX mode supported&quot;,
                 &quot;VIRTIO_NET_F_CTRL_VQ: Control channel available&quot;,
                 &quot;VIRTIO_NET_F_STATUS: Configuration status field available&quot;,
                 &quot;VIRTIO_NET_F_MRG_RXBUF: Driver can merge receive buffers&quot;,
                 &quot;VIRTIO_NET_F_HOST_UFO: Device can receive UFO&quot;,
                 &quot;VIRTIO_NET_F_HOST_ECN: Device can receive TSO with ECN&quot;,
                 &quot;VIRTIO_NET_F_HOST_TSO6: Device can receive TSOv6&quot;,
                 &quot;VIRTIO_NET_F_HOST_TSO4: Device can receive TSOv4&quot;,
                 &quot;VIRTIO_NET_F_GUEST_UFO: Driver can receive UFO&quot;,
                 &quot;VIRTIO_NET_F_GUEST_ECN: Driver can receive TSO with ECN&quot;,
                 &quot;VIRTIO_NET_F_GUEST_TSO6: Driver can receive TSOv6&quot;,
                 &quot;VIRTIO_NET_F_GUEST_TSO4: Driver can receive TSOv4&quot;,
                 &quot;VIRTIO_NET_F_MAC: Device has given MAC address&quot;,
                 &quot;VIRTIO_NET_F_CTRL_GUEST_OFFLOADS: Control channel offloading reconfig. supported&quot;,
                 &quot;VIRTIO_NET_F_GUEST_CSUM: Driver handling packets with partial checksum supported&quot;,
                 &quot;VIRTIO_NET_F_CSUM: Device handling packets with partial checksum supported&quot;
             ],
             &quot;transports&quot;: [
                 &quot;VIRTIO_RING_F_EVENT_IDX: Used &amp; avail. event fields enabled&quot;,
                 &quot;VIRTIO_RING_F_INDIRECT_DESC: Indirect descriptors supported&quot;,
                 &quot;VIRTIO_F_VERSION_1: Device compliant for v1 spec (legacy)&quot;,
                 &quot;VIRTIO_F_ANY_LAYOUT: Device accepts arbitrary desc. layouts&quot;,
                 &quot;VIRTIO_F_NOTIFY_ON_EMPTY: Notify when device runs out of avail. descs. on VQ&quot;
            ]
         },
         &quot;use-guest-notifier-mask&quot;: true,
         &quot;vm-running&quot;: true,
         &quot;queue-sel&quot;: 2,
         &quot;disabled&quot;: false,
         &quot;vhost-started&quot;: true,
         &quot;use-started&quot;: true
     }
   }
</pre>
<dl> 
<dt><b>Object VirtioDeviceStatus (Since: 7.2)</b></dt> 
<dd>A structure defined to list the configuration statuses of a virtio device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>statuses</b> (<b>[</b><b>string</b><b>]</b>) -- List of decoded configuration statuses of the virtio device</li> <li><b>unknown-statuses</b> (<b>int</b>, <i>optional</i>) -- Virtio device statuses bitmap that have not been decoded</li>
</ul>
<dl> 
<dt><b>Object VhostDeviceProtocols (Since: 7.2)</b></dt> 
<dd>A structure defined to list the vhost user protocol features of a Vhost User device</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>protocols</b> (<b>[</b><b>string</b><b>]</b>) -- List of decoded vhost user protocol features of a vhost user device</li> <li><b>unknown-protocols</b> (<b>int</b>, <i>optional</i>) -- Vhost user device protocol features bitmap that have not been decoded</li>
</ul>
<dl> 
<dt><b>Object VirtioDeviceFeatures (Since: 7.2)</b></dt> 
<dd>The common fields that apply to most Virtio devices. Some devices may not have their own device-specific features (e.g. virtio-rng).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>transports</b> (<b>[</b><b>string</b><b>]</b>) -- List of transport features of the virtio device</li> <li><b>dev-features</b> (<b>[</b><b>string</b><b>]</b>, <i>optional</i>) -- List of device-specific features (if the device has unique features)</li> <li><b>unknown-dev-features</b> (<b>int</b>, <i>optional</i>) -- Virtio device features bitmap that have not been decoded (bits 0-63)</li> <li><b>unknown-dev-features2</b> (<b>int</b>, <i>optional</i>) -- Virtio device features bitmap that have not been decoded (bits 64-127) (since 10.2)</li>
</ul>
<dl> 
<dt><b>Object VirtQueueStatus (Since: 7.2)</b></dt> 
<dd>Information of a VirtIODevice VirtQueue, including most members of the VirtQueue data structure.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Name of the VirtIODevice that uses this VirtQueue</li> <li><b>queue-index</b> (<b>int</b>) -- VirtQueue queue_index</li> <li><b>inuse</b> (<b>int</b>) -- VirtQueue inuse</li> <li><b>vring-num</b> (<b>int</b>) -- VirtQueue vring.num</li> <li><b>vring-num-default</b> (<b>int</b>) -- VirtQueue vring.num_default</li> <li><b>vring-align</b> (<b>int</b>) -- VirtQueue vring.align</li> <li><b>vring-desc</b> (<b>int</b>) -- VirtQueue vring.desc (descriptor area)</li> <li><b>vring-avail</b> (<b>int</b>) -- VirtQueue vring.avail (driver area)</li> <li><b>vring-used</b> (<b>int</b>) -- VirtQueue vring.used (device area)</li> <li><b>last-avail-idx</b> (<b>int</b>, <i>optional</i>) -- VirtQueue last_avail_idx or return of vhost_dev vhost_get_vring_base (if vhost active)</li> <li><b>shadow-avail-idx</b> (<b>int</b>, <i>optional</i>) -- VirtQueue shadow_avail_idx</li> <li><b>used-idx</b> (<b>int</b>) -- VirtQueue used_idx</li> <li><b>signalled-used</b> (<b>int</b>) -- VirtQueue signalled_used</li> <li><b>signalled-used-valid</b> (<b>boolean</b>) -- VirtQueue signalled_used_valid flag</li>
</ul>
<dl> 
<dt><b>Command x-query-virtio-queue-status (Since: 7.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Return the status of a given VirtIODevice's VirtQueue</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- VirtIODevice canonical QOM path</li> <li><b>queue</b> (<b>int</b>) -- VirtQueue index to examine</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>VirtQueueStatus</b> -- Status of the queue</dd>
</dl>
<p><b>Note:</b></p> <p>last_avail_idx will not be displayed in the case where the selected VirtIODevice has a running vhost device and the VirtIODevice VirtQueue index (queue) does not exist for the corresponding vhost device vhost_virtqueue. Also, shadow_avail_idx will not be displayed in the case where the selected VirtIODevice has a running vhost device.</p> <dl> 
<dt>Example:</dt> 
<dd> <p>Get <b>VirtQueueStatus</b> for virtio-vsock (vhost-vsock running)</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-query-virtio-queue-status&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral/vsock0/virtio-backend&quot;,
                    &quot;queue&quot;: 1 }
   }
&lt;- { &quot;return&quot;: {
         &quot;signalled-used&quot;: 0,
         &quot;inuse&quot;: 0,
         &quot;name&quot;: &quot;vhost-vsock&quot;,
         &quot;vring-align&quot;: 4096,
         &quot;vring-desc&quot;: 5217370112,
         &quot;signalled-used-valid&quot;: false,
         &quot;vring-num-default&quot;: 128,
         &quot;vring-avail&quot;: 5217372160,
         &quot;queue-index&quot;: 1,
         &quot;last-avail-idx&quot;: 0,
         &quot;vring-used&quot;: 5217372480,
         &quot;used-idx&quot;: 0,
         &quot;vring-num&quot;: 128
     }
   }
</pre>
 <dl> 
<dt>Example:</dt> 
<dd> <p>Get <b>VirtQueueStatus</b> for virtio-serial (no vhost)</p> </dd>
</dl> 
<pre>-&gt; { &quot;execute&quot;: &quot;x-query-virtio-queue-status&quot;,
     &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral-anon/device[0]/virtio-backend&quot;,
                    &quot;queue&quot;: 20 }
   }
&lt;- { &quot;return&quot;: {
         &quot;signalled-used&quot;: 0,
         &quot;inuse&quot;: 0,
         &quot;name&quot;: &quot;virtio-serial&quot;,
         &quot;vring-align&quot;: 4096,
         &quot;vring-desc&quot;: 5182074880,
         &quot;signalled-used-valid&quot;: false,
         &quot;vring-num-default&quot;: 128,
         &quot;vring-avail&quot;: 5182076928,
         &quot;queue-index&quot;: 20,
         &quot;last-avail-idx&quot;: 0,
         &quot;vring-used&quot;: 5182077248,
         &quot;used-idx&quot;: 0,
         &quot;shadow-avail-idx&quot;: 0,
         &quot;vring-num&quot;: 128
     }
   }
</pre>
<dl> 
<dt><b>Object VirtVhostQueueStatus (Since: 7.2)</b></dt> 
<dd>Information of a vhost device's vhost_virtqueue, including most members of the vhost_dev vhost_virtqueue data structure.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Name of the VirtIODevice that uses this vhost_virtqueue</li> <li><b>kick</b> (<b>int</b>) -- vhost_virtqueue kick</li> <li><b>call</b> (<b>int</b>) -- vhost_virtqueue call</li> <li><b>desc</b> (<b>int</b>) -- vhost_virtqueue desc</li> <li><b>avail</b> (<b>int</b>) -- vhost_virtqueue avail</li> <li><b>used</b> (<b>int</b>) -- vhost_virtqueue used</li> <li><b>num</b> (<b>int</b>) -- vhost_virtqueue num</li> <li><b>desc-phys</b> (<b>int</b>) -- vhost_virtqueue desc_phys (descriptor area physical address)</li> <li><b>desc-size</b> (<b>int</b>) -- vhost_virtqueue desc_size</li> <li><b>avail-phys</b> (<b>int</b>) -- vhost_virtqueue avail_phys (driver area physical address)</li> <li><b>avail-size</b> (<b>int</b>) -- vhost_virtqueue avail_size</li> <li><b>used-phys</b> (<b>int</b>) -- vhost_virtqueue used_phys (device area physical address)</li> <li><b>used-size</b> (<b>int</b>) -- vhost_virtqueue used_size</li>
</ul>
<dl> 
<dt><b>Command x-query-virtio-vhost-queue-status (Since: 7.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Return information of a given vhost device's vhost_virtqueue</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- VirtIODevice canonical QOM path</li> <li><b>queue</b> (<b>int</b>) -- vhost_virtqueue index to examine</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>VirtVhostQueueStatus</b> -- Status of the vhost_virtqueue</dd>
</dl>
 <dl> 
<dt>Example: Get vhost_virtqueue status for vhost-crypto</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-query-virtio-vhost-queue-status&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral/crypto0/virtio-backend&quot;,
                     &quot;queue&quot;: 0 }
    }
 &lt;- { &quot;return&quot;: {
          &quot;avail-phys&quot;: 5216124928,
          &quot;name&quot;: &quot;virtio-crypto&quot;,
          &quot;used-phys&quot;: 5216127040,
          &quot;avail-size&quot;: 2054,
          &quot;desc-size&quot;: 16384,
          &quot;used-size&quot;: 8198,
          &quot;desc&quot;: 140141447430144,
          &quot;num&quot;: 1024,
          &quot;call&quot;: 0,
          &quot;avail&quot;: 140141447446528,
          &quot;desc-phys&quot;: 5216108544,
          &quot;used&quot;: 140141447448640,
          &quot;kick&quot;: 0
      }
    }
</pre>
 <dl> 
<dt>Example: Get vhost_virtqueue status for vhost-vsock</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-query-virtio-vhost-queue-status&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral/vsock0/virtio-backend&quot;,
                     &quot;queue&quot;: 0 }
    }
 &lt;- { &quot;return&quot;: {
          &quot;avail-phys&quot;: 5182261248,
          &quot;name&quot;: &quot;vhost-vsock&quot;,
          &quot;used-phys&quot;: 5182261568,
          &quot;avail-size&quot;: 262,
          &quot;desc-size&quot;: 2048,
          &quot;used-size&quot;: 1030,
          &quot;desc&quot;: 140141413580800,
          &quot;num&quot;: 128,
          &quot;call&quot;: 0,
          &quot;avail&quot;: 140141413582848,
          &quot;desc-phys&quot;: 5182259200,
          &quot;used&quot;: 140141413583168,
          &quot;kick&quot;: 0
      }
    }
</pre>
<dl> 
<dt><b>Object VirtioRingDesc (Since: 7.2)</b></dt> 
<dd>Information regarding the vring descriptor area</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>addr</b> (<b>int</b>) -- Guest physical address of the descriptor area</li> <li><b>len</b> (<b>int</b>) -- Length of the descriptor area</li> <li><b>flags</b> (<b>[</b><b>string</b><b>]</b>) -- List of descriptor flags</li>
</ul>
<dl> 
<dt><b>Object VirtioRingAvail (Since: 7.2)</b></dt> 
<dd>Information regarding the avail vring (a.k.a. driver area)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>flags</b> (<b>int</b>) -- VRingAvail flags</li> <li><b>idx</b> (<b>int</b>) -- VRingAvail index</li> <li><b>ring</b> (<b>int</b>) -- VRingAvail ring[] entry at provided index</li>
</ul>
<dl> 
<dt><b>Object VirtioRingUsed (Since: 7.2)</b></dt> 
<dd>Information regarding the used vring (a.k.a. device area)</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>flags</b> (<b>int</b>) -- VRingUsed flags</li> <li><b>idx</b> (<b>int</b>) -- VRingUsed index</li>
</ul>
<dl> 
<dt><b>Object VirtioQueueElement (Since: 7.2)</b></dt> 
<dd>Information regarding a VirtQueue's VirtQueueElement including descriptor, driver, and device areas</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- Name of the VirtIODevice that uses this VirtQueue</li> <li><b>index</b> (<b>int</b>) -- Index of the element in the queue</li> <li><b>descs</b> (<b>[</b><b>VirtioRingDesc</b><b>]</b>) -- List of descriptors (<b>VirtioRingDesc</b>)</li> <li><b>avail</b> (<b>VirtioRingAvail</b>) -- VRingAvail info</li> <li><b>used</b> (<b>VirtioRingUsed</b>) -- VRingUsed info</li>
</ul>
<dl> 
<dt><b>Command x-query-virtio-queue-element (Since: 7.2)</b></dt> 
<dd>This command is unstable/experimental. <p>Return the information about a VirtQueue's VirtQueueElement</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- VirtIODevice canonical QOM path</li> <li><b>queue</b> (<b>int</b>) -- VirtQueue index to examine</li> <li><b>index</b> (<b>int</b>, <i>optional</i>) -- Index of the element in the queue (default: head of the queue)</li>
</ul>
<dl> 
<dt><b>Return</b></dt> 
<dd><b>VirtioQueueElement</b></dd> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- This command is meant for debugging.</dd>
</dl>
 <dl> 
<dt>Example: Introspect on virtio-net's VirtQueue 0 at index 5</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-query-virtio-queue-element&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral-anon/device[1]/virtio-backend&quot;,
                     &quot;queue&quot;: 0,
                     &quot;index&quot;: 5 }
    }
 &lt;- { &quot;return&quot;: {
          &quot;index&quot;: 5,
          &quot;name&quot;: &quot;virtio-net&quot;,
          &quot;descs&quot;: [
              {
                  &quot;flags&quot;: [&quot;write&quot;],
                  &quot;len&quot;: 1536,
                  &quot;addr&quot;: 5257305600
              }
          ],
          &quot;avail&quot;: {
              &quot;idx&quot;: 256,
              &quot;flags&quot;: 0,
              &quot;ring&quot;: 5
          },
          &quot;used&quot;: {
              &quot;idx&quot;: 13,
              &quot;flags&quot;: 0
          }
      }
    }
</pre>
 <dl> 
<dt>Example: Introspect on virtio-crypto's VirtQueue 1 at head</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-query-virtio-queue-element&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral/crypto0/virtio-backend&quot;,
                     &quot;queue&quot;: 1 }
    }
 &lt;- { &quot;return&quot;: {
          &quot;index&quot;: 0,
          &quot;name&quot;: &quot;virtio-crypto&quot;,
          &quot;descs&quot;: [
              {
                  &quot;flags&quot;: [],
                  &quot;len&quot;: 0,
                  &quot;addr&quot;: 8080268923184214134
              }
          ],
          &quot;avail&quot;: {
              &quot;idx&quot;: 280,
              &quot;flags&quot;: 0,
              &quot;ring&quot;: 0
          },
          &quot;used&quot;: {
              &quot;idx&quot;: 280,
              &quot;flags&quot;: 0
          }
      }
    }
</pre>
 <dl> 
<dt>Example: Introspect on virtio-scsi's VirtQueue 2 at head</dt> 

</dl> 
<pre> -&gt; { &quot;execute&quot;: &quot;x-query-virtio-queue-element&quot;,
      &quot;arguments&quot;: { &quot;path&quot;: &quot;/machine/peripheral-anon/device[2]/virtio-backend&quot;,
                     &quot;queue&quot;: 2 }
    }
 &lt;- { &quot;return&quot;: {
          &quot;index&quot;: 19,
          &quot;name&quot;: &quot;virtio-scsi&quot;,
          &quot;descs&quot;: [
              {
                  &quot;flags&quot;: [&quot;used&quot;, &quot;indirect&quot;, &quot;write&quot;],
                  &quot;len&quot;: 4099327944,
                  &quot;addr&quot;: 12055409292258155293
              }
          ],
          &quot;avail&quot;: {
              &quot;idx&quot;: 1147,
              &quot;flags&quot;: 0,
              &quot;ring&quot;: 19
          },
          &quot;used&quot;: {
              &quot;idx&quot;: 280,
              &quot;flags&quot;: 0
          }
      }
    }
</pre>
<dl> 
<dt><b>Object IOThreadVirtQueueMapping (Since: 9.0)</b></dt> 
<dd>Describes the subset of virtqueues assigned to an IOThread.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>iothread</b> (<b>string</b>) -- the id of IOThread object</li> <li><b>vqs</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- an optional array of virtqueue indices that will be handled by this IOThread. When absent, virtqueues are assigned round-robin across all IOThreadVirtQueueMappings provided. Either all IOThreadVirtQueueMappings must have <b>vqs</b> or none of them must have it.</li>
</ul>
<dl> 
<dt><b>Object VirtIOGPUOutput (Since: 10.1)</b></dt> 
<dd>Describes configuration of a VirtIO GPU output. If both <b>xres</b> and <b>yres</b> are set, they take precedence over root virtio-gpu resolution configuration and enable the corresponding output. If none of <b>xres</b> and <b>yres</b> are set, root virtio-gpu resolution configuration takes precedence and only the first output is enabled. Only setting one of <b>xres</b> or <b>yres</b> is an error.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>name</b> (<b>string</b>) -- the name of the output</li> <li><b>xres</b> (<b>int</b>, <i>optional</i>) -- horizontal resolution of the output in pixels (since 11.0)</li> <li><b>yres</b> (<b>int</b>, <i>optional</i>) -- vertical resolution of the output in pixels (since 11.0)</li>
</ul>
<dl> 
<dt><b>Object DummyVirtioForceArrays (Since: 9.0)</b></dt> 
<dd>Not used by QMP; hack to let us use IOThreadVirtQueueMappingList and VirtIOGPUOutputList internally</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>unused-iothread-vq-mapping</b> (<b>[</b><b>IOThreadVirtQueueMapping</b><b>]</b>) -- Not documented</li> <li><b>unused-virtio-gpu-output</b> (<b>[</b><b>VirtIOGPUOutput</b><b>]</b>) -- Not documented</li>
</ul>
<dl> 
<dt><b>Enum GranuleMode (Since: 9.0)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>4k</b> -- granule page size of 4KiB</li> <li><b>8k</b> -- granule page size of 8KiB</li> <li><b>16k</b> -- granule page size of 16KiB</li> <li><b>64k</b> -- granule page size of 64KiB</li> <li><b>host</b> -- granule matches the host page size</li>
</ul>
<dl> 
<dt><b>Enum VMAppleVirtioBlkVariant (Since: 9.2)</b></dt> 

</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>unspecified</b> -- The default, not a valid setting.</li> <li><b>root</b> -- Block device holding the root volume</li> <li><b>aux</b> -- Block device holding auxiliary data required for boot</li>
</ul>
<h2>VFIO DEVICES</h2> <dl> 
<dt><b>Enum QapiVfioMigrationState (Since: 9.1)</b></dt> 
<dd>An enumeration of the VFIO device migration states. In addition to the regular states, there are prepare states (with 'prepare' suffix) which indicate that the device is just about to transition to the corresponding state. Note that seeing a prepare state for state X doesn't guarantee that the next state will be X, as the state transition can fail and the device may transition to a different state instead.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>stop</b> -- The device is stopped.</li> <li><b>running</b> -- The device is running.</li> <li><b>stop-copy</b> -- The device is stopped and its internal state is available for reading.</li> <li><b>resuming</b> -- The device is stopped and its internal state is available for writing.</li> <li><b>running-p2p</b> -- The device is running in the P2P quiescent state.</li> <li><b>pre-copy</b> -- The device is running, tracking its internal state and its internal state is available for reading.</li> <li><b>pre-copy-p2p</b> -- The device is running in the P2P quiescent state, tracking its internal state and its internal state is available for reading.</li> <li><b>pre-copy-p2p-prepare</b> -- The device is just about to move to pre-copy-p2p state. (since 11.0)</li>
</ul>
<dl> 
<dt><b>Event VFIO_MIGRATION (Since: 9.1)</b></dt> 
<dd>This event is emitted when a VFIO device migration state is changed.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>device-id</b> (<b>string</b>) -- The device's id, if it has one.</li> <li><b>qom-path</b> (<b>string</b>) -- The device's QOM path.</li> <li><b>device-state</b> (<b>QapiVfioMigrationState</b>) -- The new changed device migration state.</li>
</ul>
 <dl> 
<dt>Example:</dt> 

</dl> 
<pre>&lt;- { &quot;timestamp&quot;: { &quot;seconds&quot;: 1713771323, &quot;microseconds&quot;: 212268 },
     &quot;event&quot;: &quot;VFIO_MIGRATION&quot;,
     &quot;data&quot;: {
         &quot;device-id&quot;: &quot;vfio_dev1&quot;,
         &quot;qom-path&quot;: &quot;/machine/peripheral/vfio_dev1&quot;,
         &quot;device-state&quot;: &quot;stop&quot; } }
</pre>
<h2>CRYPTOGRAPHY DEVICES</h2> <dl> 
<dt><b>Enum QCryptodevBackendAlgoType (Since: 8.0)</b></dt> 
<dd>The supported algorithm types of a crypto device.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>sym</b> -- symmetric encryption</li> <li><b>asym</b> -- asymmetric encryption</li>
</ul>
<dl> 
<dt><b>Enum QCryptodevBackendServiceType (Since: 8.0)</b></dt> 
<dd>The supported service types of a crypto device.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cipher</b> -- Symmetric Key Cipher service</li> <li><b>hash</b> -- Hash service</li> <li><b>mac</b> -- Message Authentication Codes service</li> <li><b>aead</b> -- Authenticated Encryption with Associated Data service</li> <li><b>akcipher</b> -- Asymmetric Key Cipher service</li>
</ul>
<dl> 
<dt><b>Enum QCryptodevBackendType (Since: 8.0)</b></dt> 
<dd>The crypto device backend type</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>builtin</b> -- the QEMU builtin support</li> <li><b>vhost-user</b> -- vhost-user</li> <li><b>lkcf</b> -- Linux kernel cryptographic framework</li>
</ul>
<dl> 
<dt><b>Object QCryptodevBackendClient (Since: 8.0)</b></dt> 
<dd>Information about a queue of crypto device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>queue</b> (<b>int</b>) -- the queue index of the crypto device</li> <li><b>type</b> (<b>QCryptodevBackendType</b>) -- the type of the crypto device</li>
</ul>
<dl> 
<dt><b>Object QCryptodevInfo (Since: 8.0)</b></dt> 
<dd>Information about a crypto device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>id</b> (<b>string</b>) -- the id of the crypto device</li> <li><b>service</b> (<b>[</b><b>QCryptodevBackendServiceType</b><b>]</b>) -- supported service types of a crypto device</li> <li><b>client</b> (<b>[</b><b>QCryptodevBackendClient</b><b>]</b>) -- the additional information of the crypto device</li>
</ul>
<dl> 
<dt><b>Command query-cryptodev (Since: 8.0)</b></dt> 
<dd>Return information about current crypto devices.</dd>
</dl> <dl> 
<dt><b>Return</b></dt> 
<dd><b>[</b><b>QCryptodevInfo</b><b>]</b></dd>
</dl>
<h2>CXL DEVICES</h2> <dl> 
<dt><b>Enum CxlEventLog (Since: 8.1)</b></dt> 
<dd>CXL has a number of separate event logs for different types of events. Each such event log is handled and signaled independently.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>informational</b> -- Information Event Log</li> <li><b>warning</b> -- Warning Event Log</li> <li><b>failure</b> -- Failure Event Log</li> <li><b>fatal</b> -- Fatal Event Log</li>
</ul>
<dl> 
<dt><b>Object CXLCommonEventBase (Since: 8.1)</b></dt> 
<dd>Common event base for a CXL Event (CXL r3.2 8.2.10.2.1 Table 8-55 Common Event Record Format).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- CXL type 3 device canonical QOM path</li> <li><b>log</b> (<b>CxlEventLog</b>) -- event log to add the event to</li> <li><b>flags</b> (<b>int</b>) -- Event Record Flags. See CXL r3.2 Table 8-55 Common Event Record Format, Event Record Flags for subfield definitions.</li> <li><b>maint-op-class</b> (<b>int</b>, <i>optional</i>) -- Maintenance operation class the device requests to initiate.</li> <li><b>maint-op-subclass</b> (<b>int</b>, <i>optional</i>) -- Maintenance operation subclass the device requests to initiate.</li> <li><b>ld-id</b> (<b>int</b>, <i>optional</i>) -- Logical Device (LD) ID of LD from where the event originated.</li> <li><b>head-id</b> (<b>int</b>, <i>optional</i>) -- ID of the device head from where the event originated.</li>
</ul>
<dl> 
<dt><b>Object CXLGeneralMediaEvent (Since: 8.1)</b></dt> 
<dd>Event record for a General Media Event (CXL r3.2 8.2.10.2.1.1).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dpa</b> (<b>int</b>) -- Device Physical Address (relative to <b>path</b> device). Note lower bits include some flags. See CXL r3.2 Table 8-57 General Media Event Record, Physical Address.</li> <li><b>descriptor</b> (<b>int</b>) -- Memory Event Descriptor with additional memory event information. See CXL r3.2 Table 8-57 General Media Event Record, Memory Event Descriptor for bit definitions.</li> <li><b>type</b> (<b>int</b>) -- Type of memory event that occurred. See CXL r3.2 Table 8-57 General Media Event Record, Memory Event Type for possible values.</li> <li><b>transaction-type</b> (<b>int</b>) -- Type of first transaction that caused the event to occur. See CXL r3-2 Table 8-57 General Media Event Record, Transaction Type for possible values.</li> <li><b>channel</b> (<b>int</b>, <i>optional</i>) -- The channel of the memory event location. A channel is an interface that can be independently accessed for a transaction.</li> <li><b>rank</b> (<b>int</b>, <i>optional</i>) -- The rank of the memory event location. A rank is a set of memory devices on a channel that together execute a transaction.</li> <li><b>device</b> (<b>int</b>, <i>optional</i>) -- Bitmask that represents all devices in the rank associated with the memory event location.</li> <li><b>component-id</b> (<b>string</b>, <i>optional</i>) -- Device specific component identifier for the event. May describe a field replaceable sub-component of the device.</li> <li><b>is-comp-id-pldm</b> (<b>boolean</b>, <i>optional</i>) -- This flag specifies whether the device-specific component identifier format follows PLDM.</li> <li><b>cme-ev-flags</b> (<b>int</b>, <i>optional</i>) -- Advanced programmable corrected memory error threshold event flags.</li> <li><b>cme-count</b> (<b>int</b>, <i>optional</i>) -- Corrected memory error count at event.</li> <li><b>sub-type</b> (<b>int</b>) -- Memory event sub-type.</li> <li>The members of <b>CXLCommonEventBase</b>.</li>
</ul>
<dl> 
<dt><b>Command cxl-inject-general-media-event (Since: 8.1)</b></dt> 
<dd>Inject an event record for a General Media Event (CXL r3.2 8.2.10.2.1.1). This event type is reported via one of the event logs specified via the log parameter.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>CXLGeneralMediaEvent</b>.</dd>
</dl>
<dl> 
<dt><b>Object CXLDRAMEvent (Since: 8.1)</b></dt> 
<dd>Event record for a DRAM Event (CXL r3.2 8.2.10.2.1.2).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>dpa</b> (<b>int</b>) -- Device Physical Address (relative to <b>path</b> device). Note lower bits include some flags. See CXL r3.2 Table 8-58 DRAM Event Record, Physical Address.</li> <li><b>descriptor</b> (<b>int</b>) -- Memory Event Descriptor with additional memory event information. See CXL r3.2 Table 8-58 DRAM Event Record, Memory Event Descriptor for bit definitions.</li> <li><b>type</b> (<b>int</b>) -- Type of memory event that occurred. See CXL r3.2 Table 8-58 DRAM Event Record, Memory Event Type for possible values.</li> <li><b>transaction-type</b> (<b>int</b>) -- Type of first transaction that caused the event to occur. See CXL r3.2 Table 8-58 DRAM Event Record, Transaction Type for possible values.</li> <li><b>channel</b> (<b>int</b>, <i>optional</i>) -- The channel of the memory event location. A channel is an interface that can be independently accessed for a transaction.</li> <li><b>rank</b> (<b>int</b>, <i>optional</i>) -- The rank of the memory event location. A rank is a set of memory devices on a channel that together execute a transaction.</li> <li><b>nibble-mask</b> (<b>int</b>, <i>optional</i>) -- Identifies one or more nibbles that the error affects</li> <li><b>bank-group</b> (<b>int</b>, <i>optional</i>) -- Bank group of the memory event location, incorporating a number of banks.</li> <li><b>bank</b> (<b>int</b>, <i>optional</i>) -- Bank of the memory event location. A single bank is accessed per read or write of the memory.</li> <li><b>row</b> (<b>int</b>, <i>optional</i>) -- Row address within the DRAM.</li> <li><b>column</b> (<b>int</b>, <i>optional</i>) -- Column address within the DRAM.</li> <li><b>correction-mask</b> (<b>[</b><b>int</b><b>]</b>, <i>optional</i>) -- Bits within each nibble. Used in order of bits set in the nibble-mask. Up to 4 nibbles may be covered.</li> <li><b>component-id</b> (<b>string</b>, <i>optional</i>) -- Device specific component identifier for the event. May describe a field replaceable sub-component of the device.</li> <li><b>is-comp-id-pldm</b> (<b>boolean</b>, <i>optional</i>) -- This flag specifies whether the device-specific component identifier format follows PLDM.</li> <li><b>sub-channel</b> (<b>int</b>, <i>optional</i>) -- The sub-channel of the memory event location.</li> <li><b>cme-ev-flags</b> (<b>int</b>, <i>optional</i>) -- Advanced programmable corrected memory error threshold event flags.</li> <li><b>cvme-count</b> (<b>int</b>, <i>optional</i>) -- Corrected volatile memory error count at event.</li> <li><b>sub-type</b> (<b>int</b>) -- Memory event sub-type.</li> <li>The members of <b>CXLCommonEventBase</b>.</li>
</ul>
<dl> 
<dt><b>Command cxl-inject-dram-event (Since: 8.1)</b></dt> 
<dd>Inject an event record for a DRAM Event (CXL r3.2 8.2.10.2.1.2). This event type is reported via one of the event logs specified via the log parameter.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>CXLDRAMEvent</b>.</dd>
</dl>
<dl> 
<dt><b>Object CXLMemModuleEvent (Since: 8.1)</b></dt> 
<dd>Event record for a Memory Module Event (CXL r3.2 8.2.10.2.1.3).</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>int</b>) -- Device Event Type. See CXL r3.2 Table 8-59 Memory Module Event Record for bit definitions for bit definiions.</li> <li><b>health-status</b> (<b>int</b>) -- Overall health summary bitmap. See CXL r3.2 Table 8-148 Get Health Info Output Payload, Health Status for bit definitions.</li> <li><b>media-status</b> (<b>int</b>) -- Overall media health summary. See CXL r3.2 Table 8-148 Get Health Info Output Payload, Media Status for bit definitions.</li> <li><b>additional-status</b> (<b>int</b>) -- See CXL r3.2 Table 8-148 Get Health Info Output Payload, Additional Status for subfield definitions.</li> <li><b>life-used</b> (<b>int</b>) -- Percentage (0-100) of factory expected life span.</li> <li><b>temperature</b> (<b>int</b>) -- Device temperature in degrees Celsius.</li> <li><b>dirty-shutdown-count</b> (<b>int</b>) -- Number of times the device has been unable to determine whether data loss may have occurred.</li> <li><b>corrected-volatile-error-count</b> (<b>int</b>) -- Total number of correctable errors in volatile memory.</li> <li><b>corrected-persistent-error-count</b> (<b>int</b>) -- Total number of correctable errors in persistent memory</li> <li><b>component-id</b> (<b>string</b>, <i>optional</i>) -- Device specific component identifier for the event. May describe a field replaceable sub-component of the device.</li> <li><b>is-comp-id-pldm</b> (<b>boolean</b>, <i>optional</i>) -- This flag specifies whether the device-specific component identifier format follows PLDM.</li> <li><b>sub-type</b> (<b>int</b>) -- Device event sub-type.</li> <li>The members of <b>CXLCommonEventBase</b>.</li>
</ul>
<dl> 
<dt><b>Command cxl-inject-memory-module-event (Since: 8.1)</b></dt> 
<dd>Inject an event record for a Memory Module Event (CXL r3.2 8.2.10.2.1.3). This event includes a copy of the Device Health info at the time of the event.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The members of <b>CXLMemModuleEvent</b>.</dd>
</dl>
<dl> 
<dt><b>Command cxl-inject-poison (Since: 8.1)</b></dt> 
<dd>Poison records indicate that a CXL memory device knows that a particular memory region may be corrupted. This may be because of locally detected errors (e.g. ECC failure) or poisoned writes received from other components in the system. This injection mechanism enables testing of the OS handling of poison records which may be queried via the CXL mailbox.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- CXL type 3 device canonical QOM path</li> <li><b>start</b> (<b>int</b>) -- Start address; must be 64 byte aligned.</li> <li><b>length</b> (<b>int</b>) -- Length of poison to inject; must be a multiple of 64 bytes.</li>
</ul>
<dl> 
<dt><b>Enum CxlUncorErrorType (Since: 8.0)</b></dt> 
<dd>Type of uncorrectable CXL error to inject. These errors are reported via an AER uncorrectable internal error with additional information logged at the CXL device.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cache-data-parity</b> -- Data error such as data parity or data ECC error CXL.cache</li> <li><b>cache-address-parity</b> -- Address parity or other errors associated with the address field on CXL.cache</li> <li><b>cache-be-parity</b> -- Byte enable parity or other byte enable errors on CXL.cache</li> <li><b>cache-data-ecc</b> -- ECC error on CXL.cache</li> <li><b>mem-data-parity</b> -- Data error such as data parity or data ECC error on CXL.mem</li> <li><b>mem-address-parity</b> -- Address parity or other errors associated with the address field on CXL.mem</li> <li><b>mem-be-parity</b> -- Byte enable parity or other byte enable errors on CXL.mem.</li> <li><b>mem-data-ecc</b> -- Data ECC error on CXL.mem.</li> <li><b>reinit-threshold</b> -- REINIT threshold hit.</li> <li><b>rsvd-encoding</b> -- Received unrecognized encoding.</li> <li><b>poison-received</b> -- Received poison from the peer.</li> <li><b>receiver-overflow</b> -- Buffer overflows (first 3 bits of header log indicate which)</li> <li><b>internal</b> -- Component specific error</li> <li><b>cxl-ide-tx</b> -- Integrity and data encryption tx error.</li> <li><b>cxl-ide-rx</b> -- Integrity and data encryption rx error.</li>
</ul>
<dl> 
<dt><b>Object CXLUncorErrorRecord (Since: 8.0)</b></dt> 
<dd>Record of a single error including header log.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>type</b> (<b>CxlUncorErrorType</b>) -- Type of error</li> <li><b>header</b> (<b>[</b><b>int</b><b>]</b>) -- 16 DWORD of header.</li>
</ul>
<dl> 
<dt><b>Command cxl-inject-uncorrectable-errors (Since: 8.0)</b></dt> 
<dd>Command to allow injection of multiple errors in one go. This allows testing of multiple header log handling in the OS.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- CXL Type 3 device canonical QOM path</li> <li><b>errors</b> (<b>[</b><b>CXLUncorErrorRecord</b><b>]</b>) -- Errors to inject</li>
</ul>
<dl> 
<dt><b>Enum CxlCorErrorType (Since: 8.0)</b></dt> 
<dd>Type of CXL correctable error to inject</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>cache-data-ecc</b> -- Data ECC error on CXL.cache</li> <li><b>mem-data-ecc</b> -- Data ECC error on CXL.mem</li> <li><b>crc-threshold</b> -- Component specific and applicable to 68 byte Flit mode only.</li> <li><b>retry-threshold</b> -- Retry threshold hit in the Local Retry State Machine, 68B Flits only.</li> <li><b>cache-poison-received</b> -- Received poison from a peer on CXL.cache.</li> <li><b>mem-poison-received</b> -- Received poison from a peer on CXL.mem</li> <li><b>physical</b> -- Received error indication from the physical layer.</li>
</ul>
<dl> 
<dt><b>Command cxl-inject-correctable-error (Since: 8.0)</b></dt> 
<dd>Command to inject a single correctable error. Multiple error injection of this error type is not interesting as there is no associated header log. These errors are reported via AER as a correctable internal error, with additional detail available from the CXL device.</dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- CXL Type 3 device canonical QOM path</li> <li><b>type</b> (<b>CxlCorErrorType</b>) -- Type of error.</li>
</ul>
<dl> 
<dt><b>Object CxlDynamicCapacityExtent (Since: 9.1)</b></dt> 
<dd>A single dynamic capacity extent. This is a contiguous allocation of memory by Device Physical Address within a single Dynamic Capacity Region on a CXL Type 3 Device.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>offset</b> (<b>int</b>) -- The offset (in bytes) to the start of the region where the extent belongs to.</li> <li><b>len</b> (<b>int</b>) -- The length of the extent in bytes.</li>
</ul>
<dl> 
<dt><b>Enum CxlExtentSelectionPolicy (Since: 9.1)</b></dt> 
<dd>The policy to use for selecting which extents comprise the added capacity, as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-70.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>free</b> -- Device is responsible for allocating the requested memory capacity and is free to do this using any combination of supported extents.</li> <li><b>contiguous</b> -- Device is responsible for allocating the requested memory capacity but must do so as a single contiguous extent.</li> <li><b>prescriptive</b> -- The precise set of extents to be allocated is specified by the command. Thus allocation is being managed by the issuer of the allocation command, not the device.</li> <li><b>enable-shared-access</b> -- Capacity has already been allocated to a different host using free, contiguous or prescriptive policy with a known tag. This policy then instructs the device to make the capacity with the specified tag available to an additional host. Capacity is implicit as it matches that already associated with the tag. Note that the extent list (and hence Device Physical Addresses) used are per host, so a device may use different representations on each host. The ordering of the extents provided to each host is indicated to the host using per extent sequence numbers generated by the device. Has a similar meaning for temporal sharing, but in that case there may be only one host involved.</li>
</ul>
<dl> 
<dt><b>Command cxl-add-dynamic-capacity (Since: 9.1)</b></dt> 
<dd>This command is unstable/experimental. <p>Initiate adding dynamic capacity extents to a host. This simulates operations defined in Compute Express Link (CXL) Specification, Revision 3.1, Section 7.6.7.6.5. Note that, currently, establishing success or failure of the full Add Dynamic Capacity flow requires out of band communication with the OS of the CXL host.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- path to the CXL Dynamic Capacity Device in the QOM tree.</li> <li><b>host-id</b> (<b>int</b>) -- The &quot;Host ID&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-70.</li> <li><b>selection-policy</b> (<b>CxlExtentSelectionPolicy</b>) -- The &quot;Selection Policy&quot; bits as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-70. It specifies the policy to use for selecting which extents comprise the added capacity.</li> <li><b>region</b> (<b>int</b>) -- The &quot;Region Number&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-70. Valid range is from 0-7.</li> <li><b>tag</b> (<b>string</b>, <i>optional</i>) -- The &quot;Tag&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-70.</li> <li><b>extents</b> (<b>[</b><b>CxlDynamicCapacityExtent</b><b>]</b>) -- The &quot;Extent List&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-70.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- For now this command is subject to change.</dd>
</dl>
<dl> 
<dt><b>Enum CxlExtentRemovalPolicy (Since: 9.1)</b></dt> 
<dd>The policy to use for selecting which extents comprise the released capacity, defined in the &quot;Flags&quot; field in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71.</dd>
</dl> <dl> 
<dt><b>Values</b></dt> 

</dl> <ul> <li><b>tag-based</b> -- Extents are selected by the device based on tag, with no requirement for contiguous extents.</li> <li><b>prescriptive</b> -- Extent list of capacity to release is included in the request payload.</li>
</ul>
<dl> 
<dt><b>Command cxl-release-dynamic-capacity (Since: 9.1)</b></dt> 
<dd>This command is unstable/experimental. <p>Initiate release of dynamic capacity extents from a host. This simulates operations defined in Compute Express Link (CXL) Specification, Revision 3.1, Section 7.6.7.6.6. Note that, currently, success or failure of the full Release Dynamic Capacity flow requires out of band communication with the OS of the CXL host.</p> </dd>
</dl> <dl> 
<dt><b>Arguments</b></dt> 

</dl> <ul> <li><b>path</b> (<b>string</b>) -- path to the CXL Dynamic Capacity Device in the QOM tree.</li> <li><b>host-id</b> (<b>int</b>) -- The &quot;Host ID&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71.</li> <li><b>removal-policy</b> (<b>CxlExtentRemovalPolicy</b>) -- Bit[3:0] of the &quot;Flags&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71.</li> <li><b>forced-removal</b> (<b>boolean</b>, <i>optional</i>) -- Bit[4] of the &quot;Flags&quot; field in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71. When set, the device does not wait for a Release Dynamic Capacity command from the host. Instead, the host immediately looses access to the released capacity.</li> <li><b>sanitize-on-release</b> (<b>boolean</b>, <i>optional</i>) -- Bit[5] of the &quot;Flags&quot; field in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71. When set, the device should sanitize all released capacity as a result of this request. This ensures that all user data and metadata is made permanently unavailable by whatever means is appropriate for the media type. Note that changing encryption keys is not sufficient.</li> <li><b>region</b> (<b>int</b>) -- The &quot;Region Number&quot; field as defined in Compute Express Link Specification, Revision 3.1, Table 7-71. Valid range is from 0-7.</li> <li><b>tag</b> (<b>string</b>, <i>optional</i>) -- The &quot;Tag&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71.</li> <li><b>extents</b> (<b>[</b><b>CxlDynamicCapacityExtent</b><b>]</b>) -- The &quot;Extent List&quot; field as defined in Compute Express Link (CXL) Specification, Revision 3.1, Table 7-71.</li>
</ul>
<dl> 
<dt><b>Features</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><b>unstable</b> -- For now this command is subject to change.</dd>
</dl>
<h2>UEFI VARIABLE STORE</h2>
<p>The QEMU efi variable store implementation (hw/uefi/) uses this to store non-volatile variables in json format on disk.</p>
<p>This is an existing format already supported by (at least) two other projects, specifically &lt;https://gitlab.com/kraxel/virt-firmware&gt; and &lt;https://github.com/awslabs/python-uefivars&gt;.</p> <dl> 
<dt><b>Object UefiVariable (Since: 10.0)</b></dt> 
<dd>UEFI Variable. Check the UEFI specification for more detailed information on the fields.</dd>
</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>guid</b> (<b>string</b>) -- variable namespace GUID</li> <li><b>name</b> (<b>string</b>) -- variable name, in UTF-8 encoding.</li> <li><b>attr</b> (<b>int</b>) -- variable attributes.</li> <li><b>data</b> (<b>string</b>) -- variable value, encoded as hex string.</li> <li><b>time</b> (<b>string</b>, <i>optional</i>) -- variable modification time. EFI_TIME struct, encoded as hex string. Used only for authenticated variables, where the EFI_VARIABLE_TIME_BASED_AUTHENTICATED_WRITE_ACCESS attribute bit is set.</li> <li><b>digest</b> (<b>string</b>, <i>optional</i>) -- variable certificate digest. Used to verify the signature of updates for authenticated variables. UEFI has two kinds of authenticated variables. The secure boot variables ('PK', 'KEK', 'db' and 'dbx') have hard coded signature checking rules. For other authenticated variables the firmware stores a digest of the signing certificate at variable creation time, and any updates must be signed with the same certificate.</li>
</ul>
<dl> 
<dt><b>Object UefiVarStore (Since: 10.0)</b></dt> 

</dl> <dl> 
<dt><b>Members</b></dt> 

</dl> <ul> <li><b>version</b> (<b>int</b>) -- currently always 2</li> <li><b>variables</b> (<b>[</b><b>UefiVariable</b><b>]</b>) -- list of UEFI variables</li>
</ul>
<h2>Copyright</h2>
<p>2026, The QEMU Project Developers</p>
