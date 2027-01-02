---
title: "Zonemaster::LDNS::RR::SIG(3)"
name: "zonemaster-ldns-rr-sig"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-sig/"
description: "Zonemaster::LDNS::RR::SIG – Type SIG record"
---

<p>Zonemaster::LDNS::RR::SIG – Type SIG record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>typecovered()</b></dt> 
<dd>Returns a string with the name of the RR type this signature covers.</dd> 
<dt><b>algorithm()</b></dt> 
<dd>Returns the algorithm number.</dd> 
<dt><b>labels()</b></dt> 
<dd>Returns the number of labels that was used to calculate the signature.</dd> 
<dt><b>origttl()</b></dt> 
<dd>Returns the original TTL value.</dd> 
<dt><b>expiration()</b></dt> 
<dd>Returns the expiration time, as a time_t.</dd> 
<dt><b>inception()</b></dt> 
<dd>Returns the inception time, as a time_t.</dd> 
<dt><b>keytag()</b></dt> 
<dd>Returns the keytag.</dd> 
<dt><b>signer()</b></dt> 
<dd>Returns the signer name.</dd> 
<dt><b>signature()</b></dt> 
<dd>Returns the cryptographic signture in binary form.</dd>
</dl>
