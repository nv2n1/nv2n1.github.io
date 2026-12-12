---

title: "pcap-config(1)"
name: "pcap-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcap-config/"
description: "pcap-config – write libpcap compiler and linker flags to standard output"
---

<p> pcap-config &#8211; write libpcap compiler and linker flags to standard output</p>
<h2>SYNOPSIS</h2>
<p> <code>pcap-config</code> [ <code>--static</code> ] [ <code>--cflags | --libs | --additional-libs</code> ]</p>
<h2>DESCRIPTION</h2>
<p> When run with the <code>--cflags</code> option, <i>pcap-config</i> writes to the standard output the <code>-I</code> compiler flags required to include libpcap&#8217;s header files. When run with the <code>--libs</code> option, <i>pcap-config</i> writes to the standard output the <code>-L</code> and <code>-l</code> linker flags required to link with libpcap, including <code>-l</code> flags for libraries required by libpcap. When run with the <code>--additional-libs</code> option, <i>pcap-config</i> writes to the standard output the <code>-L</code> and <code>-l</code> flags for libraries required by libpcap, but not the <code>-lpcap</code> flag to link with libpcap itself. </p>
<p> By default, it writes flags appropriate for compiling with a dynamically-linked version of libpcap; the <code>--static</code> flag causes it to write flags appropriate for compiling with a statically-linked version of libpcap.</p>
<h2>SEE ALSO</h2>
<p> pcap(3PCAP) </p>
