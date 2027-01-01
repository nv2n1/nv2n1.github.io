---
title: "nsec3dig(1)"
name: "nsec3dig"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nsec3dig/"
description: "nsec3dig – Show and validate NSEC3 proofs"
---

<p>nsec3dig – Show and validate NSEC3 proofs</p> <h2>SYNOPSIS</h2>
<pre><code>nsec3dig IPADDRESS PORT QNAME QTYPE [recurse]</code></pre><h2>DESCRIPTION</h2>
<p><b>nsec3dig</b> sends a query for <i>QNAME</i> and <i>QTYPE</i> to the nameserver at <i>IPADDRESS</i> on port <i>PORT</i> and prints whether and why the NSEC3 proofs are correct. Using the 'recurse' option sets the Recursion Desired (RD) bit in the query.</p> <h2>EXAMPLE</h2>
<p><b>nsec3dig 8.8.8.8 53 doesnotexist.isoc.nl TXT recurse</b></p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
