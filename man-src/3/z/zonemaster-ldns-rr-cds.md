---
title: "Zonemaster::LDNS::RR::CDS(3)"
name: "zonemaster-ldns-rr-cds"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-cds/"
description: "Zonemaster::LDNS::RR::CDS – Type CDS record"
---

<p>Zonemaster::LDNS::RR::CDS – Type CDS record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR::DS, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<p>No other specific methods implemented.</p>
<p>Note that the inherited parent methods &quot;verify($other)&quot; in Zonemaster::LDNS::RR::DS will always return false, as LDNS currently only supports the DS and DNSKEY RR types for this method.</p>
