---
title: "ip-tcp_metrics(8)"
name: "ip-tcp_metrics"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-tcp_metrics/"
description: "ip-tcp_metrics – management for TCP Metrics"
---

<p>ip-tcp_metrics – management for TCP Metrics</p> <h2>SYNOPSIS</h2>
<p>ip [ OPTIONS ] tcp_metrics { COMMAND | help }</p><p>ip tcp_metrics { show | flush } SELECTOR</p><p>ip tcp_metrics delete [ address ] ADDRESS</p><p>SELECTOR := [ [ address ] PREFIX ]</p><h2>DESCRIPTION</h2>
<p><b>ip tcp_metrics</b> is used to manipulate entries in the kernel that keep TCP information for IPv4 and IPv6 destinations. The entries are created when TCP sockets want to share information for destinations and are stored in a cache keyed by the destination address. The saved information may include values for metrics (initially obtained from routes), recent TSVAL for TIME-WAIT recycling purposes, state for the Fast Open feature, etc. For performance reasons the cache can not grow above configured limit and the older entries are replaced with fresh information, sometimes reclaimed and used for new destinations. The kernel never removes entries, they can be flushed only with this tool.</p>
 <h3>ip tcp_metrics show - show cached entries</h3>
<dl> 
<dt><b>address</b><i> PREFIX </i><b>(default)</b></dt> 
<dd>IPv4/IPv6 prefix or address. If no prefix is provided all entries are shown.  </dd>
</dl>
<p>The output may contain the following information:</p>
<p><b>age</b><i> &lt;S.MMM&gt;</i><b>sec</b> - time after the entry was created, reset or updated with metrics from sockets. The entry is reset and refreshed on use with metrics from route if the metrics are not updated in last hour. Not all cached values reset the age on update.</p>
<p><b>cwnd</b><i> &lt;N&gt;</i> - CWND metric value</p>
<p><b>fo_cookie</b><i> &lt;HEX-STRING&gt;</i> - Cookie value received in SYN-ACK to be used by Fast Open for next SYNs</p>
<p><b>fo_mss</b><i> &lt;N&gt;</i> - MSS value received in SYN-ACK to be used by Fast Open for next SYNs</p>
<p><b>fo_syn_drops</b><i> &lt;N&gt;/&lt;S.MMM&gt;</i><b>sec ago</b> - Number of drops of initial outgoing Fast Open SYNs with data detected by monitoring the received SYN-ACK after SYN retransmission. The seconds show the time after last SYN drop and together with the drop count can be used to disable Fast Open for some time.</p>
<p><b>reordering</b><i> &lt;N&gt;</i> - Reordering metric value</p>
<p><b>rtt</b><i> &lt;N&gt;</i><b>us</b> - RTT metric value</p>
<p><b>rttvar</b><i> &lt;N&gt;</i><b>us</b> - RTTVAR metric value</p>
<p><b>ssthresh</b><i> &lt;SSTHRESH&gt;</i> - SSTHRESH metric value</p>
<p><b>tw_ts</b><i> &lt;TSVAL&gt;/&lt;SEC&gt;</i><b>sec ago</b> - recent TSVAL and the seconds after saving it into TIME-WAIT socket</p>
 <h3>ip tcp_metrics delete - delete single entry</h3>
<dl> 
<dt><b>address</b><i> ADDRESS </i><b>(default)</b></dt> 
<dd>IPv4/IPv6 address. The address is a required argument.  </dd>
</dl> <h3>ip tcp_metrics flush - flush entries</h3>
<p>This command flushes the entries selected by some criteria.</p>

<p>This command has the same arguments as <b>show.</b></p>
 <h2>EXAMPLES</h2>
<p>ip tcp_metrics show address 192.168.0.0/24</p>
<p>Shows the entries for destinations from subnet</p>
<p>ip tcp_metrics show 192.168.0.0/24</p>
<p>The same but address keyword is optional</p>
<p>ip tcp_metrics</p>
<p>Show all is the default action</p>
<p>ip tcp_metrics delete 192.168.0.1</p>
<p>Removes the entry for 192.168.0.1 from cache.</p>
<p>ip tcp_metrics flush 192.168.0.0/24</p>
<p>Removes entries for destinations from subnet</p>
<p>ip tcp_metrics flush all</p>
<p>Removes all entries from cache</p>
<p>ip -6 tcp_metrics flush all</p>
<p>Removes all IPv6 entries from cache keeping the IPv4 entries.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip/">ip</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>Original Manpage by Julian Anastasov &lt;ja@ssi.bg&gt;</p>
