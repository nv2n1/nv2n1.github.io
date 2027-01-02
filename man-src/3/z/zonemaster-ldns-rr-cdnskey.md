---
title: "Zonemaster::LDNS::RR::CDNSKEY(3)"
name: "zonemaster-ldns-rr-cdnskey"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-cdnskey/"
description: "Zonemaster::LDNS::RR::CDNSKEY – Type CDNSKEY record"
---

<p>Zonemaster::LDNS::RR::CDNSKEY – Type CDNSKEY record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR::DNSKEY, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<p>No other specific methods implemented.</p>
<p>Note that the inherited parent methods &quot;<b>keytag()</b>&quot; in Zonemaster::LDNS::RR::DNSKEY and &quot;ds($hash)&quot; in Zonemaster::LDNS::RR::DNSKEY will always return 0, as LDNS currently only supports the DNSKEY RR type for those methods.</p>
