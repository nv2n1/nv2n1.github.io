---
title: "Zonemaster::LDNS::RR::DS(3)"
name: "zonemaster-ldns-rr-ds"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-ds/"
description: "Zonemaster::LDNS::RR::DS – Type DS record"
---

<p>Zonemaster::LDNS::RR::DS – Type DS record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>keytag()</b></dt> 
<dd>Returns the keytag value.</dd> 
<dt><b>algorithm()</b></dt> 
<dd>Returns the algorithm number.</dd> 
<dt><b>digtype()</b></dt> 
<dd>Returns the numeric digest type.</dd> 
<dt><b>digest()</b></dt> 
<dd>Returns the cryptographic digest in binary form.</dd> 
<dt><b>hexdigest()</b></dt> 
<dd>Returns the cryptographic digest as a hexadecimal string.</dd> 
<dt>verify($other)</dt> 
<dd>Checks if the current object is derived from the other object (if it's a DNSKEY) or was derived from the same DNSKEY as the other object (if it's a DS). If used with any other type of RR, it always returns false.</dd>
</dl>
