---
title: "NetSNMP::OID(3)"
name: "netsnmp-oid"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsnmp-oid/"
description: "NetSNMP::OID – Perl extension for manipulating OIDs"
---

<p>NetSNMP::OID – Perl extension for manipulating OIDs</p> <h2>SYNOPSIS</h2>
<pre><code>  use NetSNMP::OID;
  my $oid = new NetSNMP::OID('sysContact.0');
  if ($oid &lt; new NetSNMP::OID('ifTable')) {
      do_something();
  }
  my @numarray = $oid-&gt;to_array();
  # appending oids
  $oid = new NetSNMP::OID('.1.3');
  $oid += ".6.1";
  # -&gt; .1.3.6.1
  # appending index strings
  $oid2 = $oid + "\"wes\"";
  # -&gt; .1.3.6.1.3.119.101.115
  $oid3 = $oid + "\'wes\'";
  # -&gt; .1.3.6.1.119.101.115
  $len = $oid3-&gt;length();
  # -&gt; 7
  # retrieving indexes from an oid:
  $arrayref = $tableoid-&gt;get_indexes()</code></pre><h2>DESCRIPTION</h2>
<p>The NetSNMP::OID module is a simple wrapper around a C-based net-snmp oid (which is an array of unsigned integers). The OID is internally stored as a C array of integers for speed purposes when doing comparisons, etc.</p>
<p>The standard logical expression operators (&lt;, &gt;, ==, ...) are overloaded such that lexographical comparisons may be done with them.</p>
<p>The + operator is overloaded to allow you to append stuff on to the end of a OID, like index segments of a table, for example.</p> <h3>EXPORT</h3>
<p>int snmp_oid_compare(oid1, oid2) int compare(oid1, oid2)</p> <h2>AUTHOR</h2>
<p>Wes Hardaker, &lt;hardaker@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p>SNMP, perl.</p> <h2>Copyright</h2>
<p>Copyright (c) 2002 Networks Associates Technology, Inc. All Rights Reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
