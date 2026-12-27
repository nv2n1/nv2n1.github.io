---
title: "pcap_set_immediate_mode(3)"
name: "pcap_set_immediate_mode"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_set_immediate_mode/"
description: "pcap_set_immediate_mode – set immediate mode for a not-yet-activated capture handle"
---

<p>pcap_set_immediate_mode – set immediate mode for a not-yet-activated capture handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
int pcap_set_immediate_mode(pcap_t *p, int immediate_mode);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_set_immediate_mode</b>() sets whether immediate mode should be set on a capture handle when the handle is activated. In immediate mode, packets are always delivered as soon as they arrive, with no buffering. If <i>immediate_mode</i> is non-zero, immediate mode will be set, otherwise it will not be set.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_set_immediate_mode</b>() returns <b>0</b> on success or <b>PCAP_ERROR_ACTIVATED</b> if called on a capture handle that has been activated.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p>This function became available in libpcap release 1.5.0. In previous releases, if immediate delivery of packets is required:</p>
<dl> 
 
<dd>on FreeBSD, NetBSD, OpenBSD, DragonFly BSD, macOS, and Solaris 11, immediate mode must be turned on with a <b>BIOCIMMEDIATE</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), as documented in <b>bpf</b>(4), on the descriptor returned by <b>pcap_fileno</b>(3PCAP), after <b>pcap_activate</b>(3PCAP) is called;</dd> 
 
<dd>on Solaris 10 and earlier versions of Solaris, immediate mode must be turned on by using a read timeout of 0 when opening the device (this will not provide immediate delivery of packets on other platforms, so don't assume it's sufficient);</dd> 
 
<dd>on Digital UNIX/Tru64 UNIX, immediate mode must be turned on by doing a <b>BIOCMBIC</b> <b>ioctl</b>(), as documented in <b>packetfilter</b>(7), to clear the <b>ENBATCH</b> flag on the descriptor returned by <b>pcap_fileno</b>(3PCAP), after <b>pcap_activate</b>(3PCAP) is called;</dd> 
 
<dd>on Windows, immediate mode must be turned on by calling <b>pcap_setmintocopy</b>() with a size of 0.</dd>
</dl>
<p>On Linux, with previous releases of libpcap, capture devices are always in immediate mode; however, in 1.5.0 and later, they are, by default, <b>not</b> in immediate mode, so if <b>pcap_set_immediate_mode</b>() is available, it should be used.</p>
<p>On other platforms, capture devices are always in immediate mode.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b>pcap_create</b>(3PCAP), <b>pcap_activate</b>(3PCAP)</p>
