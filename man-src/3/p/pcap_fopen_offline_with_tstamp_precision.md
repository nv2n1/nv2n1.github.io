---
title: "pcap_fopen_offline_with_tstamp_precision(3)"
name: "pcap_fopen_offline_with_tstamp_precision"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcap_fopen_offline_with_tstamp_precision/"
description: "pcap_open_offline, pcap_open_offline_with_tstamp_precision, pcap_fopen_offline, pcap_fopen_offline_with_tstamp_precision – open a saved capture file for reading"
---

<p>pcap_open_offline, pcap_open_offline_with_tstamp_precision, pcap_fopen_offline, pcap_fopen_offline_with_tstamp_precision – open a saved capture file for reading</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pcap/pcap.h&gt;
char errbuf[PCAP_ERRBUF_SIZE];
pcap_t *pcap_open_offline(const char *fname, char *errbuf);
pcap_t *pcap_open_offline_with_tstamp_precision(const char *fname,
    u_int precision, char *errbuf);
pcap_t *pcap_fopen_offline(FILE *fp, char *errbuf);
pcap_t *pcap_fopen_offline_with_tstamp_precision(FILE *fp,
    u_int precision, char *errbuf);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcap_open_offline</b>() and <b>pcap_open_offline_with_tstamp_precision</b>() are called to open a ``savefile'' for reading.</p>
<p><i>fname</i> specifies the name of the file to open. The file can have the pcap file format as described in <b><a href="/docs/linux/man/5-pcap-savefile/">pcap-savefile</a></b>(5), which is the file format used by, among other programs, <b>tcpdump</b>(1) and <b>tcpslice</b>(1), or can have the pcapng file format, although not all pcapng files can be read. The name &quot;-&quot; is a synonym for <b>stdin</b>.</p>
<p><b>pcap_open_offline_with_tstamp_precision</b>() takes an additional <i>precision</i> argument specifying the time stamp precision desired; if <b>PCAP_TSTAMP_PRECISION_MICRO</b> is specified, packet time stamps will be supplied in seconds and microseconds, and if <b>PCAP_TSTAMP_PRECISION_NANO</b> is specified, packet time stamps will be supplied in seconds and nanoseconds. If the time stamps in the file do not have the same precision as the requested precision, they will be scaled up or down as necessary before being supplied.</p>
<p>Alternatively, you may call <b>pcap_fopen_offline</b>() or <b>pcap_fopen_offline_with_tstamp_precision</b>() to read dumped data from an existing open stream <i>fp</i>; this stream will be closed by a subsequent call to <b>pcap_close</b>(3PCAP) unless it is <b>stdin</b>. <b>pcap_fopen_offline_with_tstamp_precision</b>() takes an additional <i>precision</i> argument as described above. Note that on Windows, that stream should be opened in binary mode.</p>
<p><i>errbuf</i> is a buffer large enough to hold at least <b>PCAP_ERRBUF_SIZE</b> chars.</p> <h2>RETURN VALUE</h2>
<p><b>pcap_open_offline</b>(), <b>pcap_open_offline_with_tstamp_precision</b>(), <b>pcap_fopen_offline</b>(), and <b>pcap_fopen_offline_with_tstamp_precision</b>() return a <b>pcap_t *</b> on success and <b>NULL</b> on failure. If <b>NULL</b> is returned, <i>errbuf</i> is filled in with an appropriate error message.</p> <h2>BACKWARD COMPATIBILITY</h2>
<p><b>pcap_open_offline_with_tstamp_precision</b>() and <b>pcap_fopen_offline_with_tstamp_precision</b>() became available in libpcap release 1.5.1. In previous releases, time stamps from a savefile are always given in seconds and microseconds.</p> <h2>SEE ALSO</h2>
<p><b>pcap</b>(3PCAP), <b><a href="/docs/linux/man/5-pcap-savefile/">pcap-savefile</a></b>(5)</p>
