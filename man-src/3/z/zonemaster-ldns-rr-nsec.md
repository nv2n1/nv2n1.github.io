---
title: "Zonemaster::LDNS::RR::NSEC(3)"
name: "zonemaster-ldns-rr-nsec"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-nsec/"
description: "Zonemaster::LDNS::RR::NSEC – Type NSEC record"
---

<p>Zonemaster::LDNS::RR::NSEC – Type NSEC record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>next()</b></dt> 
<dd>Returns the next name.</dd> 
<dt><b>nxtdname()</b></dt> 
<dd>Alias for next().</dd> 
<dt><b>typelist()</b></dt> 
<dd>Returns a string with the typelist. The string has the type names separated by spaces.</dd> 
<dt><b>typehref()</b></dt> 
<dd>Returns a reference to a hash, where the keys are the type names and the corresponding values are true. That is, if you look for a type in this hash you get a true value back if the record covers it and false if not.</dd> 
<dt>covers($name)</dt> 
<dd>Returns true or false depending on if the record covers the given name or not.</dd>
</dl>
