---
title: "NetSNMP::ASN(3)"
name: "netsnmp-asn"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsnmp-asn/"
description: "NetSNMP::ASN – Perl extension for SNMP ASN.1 types"
---

<p>NetSNMP::ASN – Perl extension for SNMP ASN.1 types</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetSNMP::ASN qw(:all);
  my $asn_int = ASN_INTEGER;</code></pre><h2>DESCRIPTION</h2>
<p>The NetSNMP::ASN module provides the ASN.1 types for SNMP.</p> <h3>EXPORT</h3>
<p>None by default.</p> <h3>Exportable constants</h3>
<pre>  ASN_APPLICATION
  ASN_BIT_STR
  ASN_BOOLEAN
  ASN_COUNTER
  ASN_COUNTER64
  ASN_DOUBLE
  ASN_FLOAT
  ASN_GAUGE
  ASN_INTEGER
  ASN_INTEGER64
  ASN_IPADDRESS
  ASN_NULL
  ASN_OBJECT_ID
  ASN_OCTET_STR
  ASN_OPAQUE
  ASN_SEQUENCE
  ASN_SET
  ASN_TIMETICKS
  ASN_UNSIGNED
  ASN_UNSIGNED64
</pre> <h2>AUTHOR</h2>
<p>Wes Hardaker, &lt;hardaker@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-snmp/">SNMP</a></b>(3pm), <b>NetSNMP::OID</b>(3pm)</p>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
