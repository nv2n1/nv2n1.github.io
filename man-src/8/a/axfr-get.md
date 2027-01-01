---
title: "axfr-get(8)"
name: "axfr-get"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axfr-get/"
description: "axfr-get – a DNS zone-transfer client."
---

<p>axfr-get – a DNS zone-transfer client.</p>
<p>It sends a zone-transfer request in DNS-over-TCP format to descriptor 7, reads the results from descriptor 6, and saves the results in a file.</p>
 <h2>SYNOPSIS</h2>
<p>Normally axfr-get is run under <a href="/docs/linux/man/1-tcpclient/">tcpclient</a>(1), which sets up descriptors 6 and 7 as a TCP connection to a remote host.</p><p>axfr-get z fn fn.tmp</p><h2>DESCRIPTION</h2>
<p><b>axfr-get</b> performs a zone transfer for domain <i>z</i>. It writes the results to <i>fn.tmp</i> in a format that can be used as input to <b>tinydns-data</b>(8). If the zone transfer completes successfully, <b>axfr-get</b> atomically renames <i>fn.tmp</i> as <i>fn</i>.</p>
<p><i>fn.tmp</i> and <i>fn</i> must be on the same filesystem.</p>
<p><b>axfr-get</b> writes the zone serial number as a comment at the top of <i>fn.tmp</i>. It skips the zone transfer, leaving <i>fn</i> alone, if <i>fn</i> already exists,</p>
<p><i>fn</i> has a serial number matching the zone serial number, and both serial numbers are nonzero.</p>
<p>Zone transfers often include duplicate records. You should feed the <b>axfr-get</b> results through sort -u.</p>
<p><b>axfr-get</b> discards all records outside the domain <i>z</i>. It accepts records in child zones, but it marks all child zones as non-authoritative, so <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) will not report those records except as glue. If you plan to merge the <b>axfr-get</b> results for a domain and a child of the same domain, creating a file authoritative for both zones, make sure to eliminate records in the first output that are within the child zone.</p>
<p><b>axfr-get</b> will accept arbitrarily large zone transfers. To limit the maximum file size to 1 megabyte, run <b>axfr-get</b> under <b>softlimit</b> -f 1048576.</p>
 <h2>Compatibility notes</h2>
<p><b>axfr-get</b> handles BIND's RFC-1034-violating multiple-answers zone-transfer format.</p>
<p><b>axfr-get</b> does not precisely simulate BIND's handling of <i>*.dom</i>. Under BIND, records for <i>*.dom</i> do not apply to <i>y.dom</i> or <i>anything.y.dom</i> if there is a normal record for <i>x.y.dom</i>. With <b>axfr-get</b> and <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8), the records apply to <i>y.dom</i> and <i>anything.y.dom</i> except <i>x.y.dom</i>.</p>
<p><b>axfr-get</b> does not precisely simulate BIND's handling of multiple IP addresses for a single name. When there are more than 8 addresses, <b><a href="/docs/linux/man/8-tinydns/">tinydns</a></b>(8) selects a random set of 8 for each query.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-axfrdns/">axfrdns</a>(8), <a href="/docs/linux/man/8-tinydns/">tinydns</a>(8), tinydns-data(8), <a href="/docs/linux/man/1-tcpclient/">tcpclient</a>(1), softlimit(8) http://cr.yp.to/djbdns.html</p>
