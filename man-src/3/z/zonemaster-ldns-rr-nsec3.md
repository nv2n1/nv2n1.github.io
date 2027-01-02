---
title: "Zonemaster::LDNS::RR::NSEC3(3)"
name: "zonemaster-ldns-rr-nsec3"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-nsec3/"
description: "Zonemaster::LDNS::RR::NSEC3 – Type NSEC3 record"
---

<p>Zonemaster::LDNS::RR::NSEC3 – Type NSEC3 record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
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
<dd>Returns the contents of the salt field as a binary string, if non-empty; otherwise, returns an empty string. If there was a problem accessing the salt field, returns undef.</dd> 
<dt><b>next_owner()</b></dt> 
<dd>Returns the next hashed owner name field, in binary form. To convert the return value to the human-readable presentation format, use &quot;encode_base32hex&quot; in MIME::Base32.</dd> 
<dt><b>typelist()</b></dt> 
<dd>Returns the typelist as a space-separated string.</dd> 
<dt><b>typehref()</b></dt> 
<dd>Returns the typelist as a reference to a hash where the included types are keys storing true values.</dd> 
<dt>covers($name)</dt> 
<dd>Returns true or false depending on if the record covers the given name or not.</dd> 
<dt>hash_name($name)</dt> 
<dd>Computes and returns a hash, in canonical form, of the given name using the parameters (algorithm, iterations, salt) of the resource record.</dd>
</dl>
