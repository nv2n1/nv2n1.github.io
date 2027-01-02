---
title: "Net::LDNS::RR::NSEC3(3)"
name: "net-ldns-rr-nsec3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldns-rr-nsec3/"
description: "Net::LDNS::RR::NSEC3 – Type NSEC3 record"
---

<p>Net::LDNS::RR::NSEC3 – Type NSEC3 record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Net::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>algorithm()</b></dt> 
<dd>Returns the algorithm number.</dd> 
<dt><b>flags()</b></dt> 
<dd>Returns the flags field.</dd> 
<dt><b>optout()</b></dt> 
<dd>Returns the optout flag.</dd> 
<dt><b>iterations()</b></dt> 
<dd>Returns the iteration count.</dd> 
<dt><b>salt()</b></dt> 
<dd>Returns the cryptographic salt, in binary form.</dd> 
<dt><b>next_owner()</b></dt> 
<dd>Returns the next owner field.</dd> 
<dt><b>typelist()</b></dt> 
<dd>Returns the typelist as a space-separated string.</dd> 
<dt><b>typehref()</b></dt> 
<dd>Returns the typelist as a reference to a hash where the included types are keys storing true values.</dd> 
<dt>covers($name)</dt> 
<dd>Returns true or false depending on if the record covers the given name or not.</dd>
</dl>
