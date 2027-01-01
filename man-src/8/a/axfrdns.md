---

title: "axfrdns(8)"
name: "axfrdns"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axfrdns/"
description: "axfrdns – a DNS zone-transfer server."
---

<p>axfrdns – a DNS zone-transfer server.</p>
 <h2>DESCRIPTION</h2>
<p><b>axfrdns</b> reads a zone-transfer request in DNS-over-TCP format from its standard input, and responds with locally configured information.</p>
 <h2>Configuration</h2>
<p>Normally <b>axfrdns</b> is set up by the <b>axfrdns-conf</b>(8) program.</p>
<p><b>axfrdns</b> runs chrooted in the directory specified by the <i>$ROOT</i> environment variable, under the uid and gid specified by the <i>$UID</i> and <i>$GID</i> environment variables.</p>
<p>Normally <b>axfrdns</b> runs under <b>tcpserver</b>(1) to handle TCP connections on port 53 of a local IP address.</p>
<p><b>tcpserver</b>(1) is responsible for rejecting connections from hosts not authorized to perform zone transfers.</p>
<p><b>axfrdns</b> can also run under secure connection tools offering an UCSPI-compliant interface.</p>
<p><b>axfrdns</b> looks up zone-transfer results in <i>data.cdb</i>, a binary file created by <b>tinydns-data</b>(8). It also responds to normal client queries, such as SOA queries, which usually precede zone-transfer requests.</p>
<p><b>axfrdns</b> allows zone transfers for any zone listed in the <i>$AXFR</i> environment variable.</p>
<p><i>$AXFR</i> is a slash-separated list of domain names. If <i>$AXFR</i> is not set, <b>axfrdns</b> allows zone transfers for all zones available in <i>data.cdb</i>.</p>
<p><b>axfrdns</b> aborts if it runs out of memory, or has trouble reading <i>data.cdb</i>, or receives a request larger than 512 bytes, or receives a truncated request, or receives a zone-transfer request disallowed by <i>$AXFR</i>, or receives a request not answered by <i>data.cdb</i>, or waits 60 seconds with nothing happening.</p>
 <h2>Further notes on zone transfers</h2>
<p><b>axfrdns</b> provides every record it can find inside the target domain. This may include records in child zones. Some of these records (such as glue inside a child zone) are essential; others are not. It is up to the client to decide which out-of-zone records to keep.</p>
<p><b>axfrdns</b> does not provide glue records outside the target domain.</p>
<p>The zone-transfer protocol does not support timestamps. If a record is scheduled to be created in the future, <b>axfrdns</b> does not send it; after the starting time, the zone-transfer client will continue claiming that the record doesn't exist, until it contacts <b>axfrdns</b> again. Similarly, if a record is scheduled to die in the future, <b>axfrdns</b> sends it (with a 2-second TTL); after the ending time, the zone-transfer client will continue providing the old record, until it contacts <b>axfrdns</b> again.</p>
<p>Zone-transfer clients rely on zone serial numbers changing for every zone modification.</p>
<p><b>tinydns-data</b>(8) uses the modification time of the <i>data</i> file as its serial number for all zones. Do not make more than one modification per second.</p>
<p>BIND's zone-transfer client, <b>named-xfer</b>, converts zone-transfer data to zone-file format. Beware that zone-file format has no generic mechanism to express records of arbitrary types;</p>
<p><b>named-xfer</b> chokes if it does not recognize a record type used in <i>data.cdb</i>.</p>
 <h2>SEE ALSO</h2>
<p>axfrdns-conf(8), tinydns-data(8), tcpserver(1)</p>
<p>http://cr.yp.to/djbdns.html</p>
