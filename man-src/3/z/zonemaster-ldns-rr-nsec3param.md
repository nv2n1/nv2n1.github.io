---
title: "Zonemaster::LDNS::RR::NSEC3PARAM(3)"
name: "zonemaster-ldns-rr-nsec3param"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-nsec3param/"
description: "Zonemaster::LDNS::RR::NSEC3PARAM – Type NSEC3PARAM record"
---

<p>Zonemaster::LDNS::RR::NSEC3PARAM – Type NSEC3PARAM record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>algorithm()</b></dt> 
<dd>Returns the algorithm number.</dd> 
<dt><b>flags()</b></dt> 
<dd>Returns the flags field.</dd> 
<dt><b>iterations()</b></dt> 
<dd>Returns the iteration count.</dd> 
<dt><b>salt()</b></dt> 
<dd>Returns the contents of the salt field as a binary string, if non-empty; otherwise, returns an empty string.</dd> 
<dt>hash_name($name)</dt> 
<dd>Computes and returns a hash, in canonical form, of the given name using the parameters (algorithm, iterations, salt) of the resource record.</dd>
</dl>
