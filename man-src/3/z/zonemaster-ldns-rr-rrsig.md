---
title: "Zonemaster::LDNS::RR::RRSIG(3)"
name: "zonemaster-ldns-rr-rrsig"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-rrsig/"
description: "Zonemaster::LDNS::RR::RRSIG – Type RRSIG record"
---

<p>Zonemaster::LDNS::RR::RRSIG – Type RRSIG record</p> <h2>DESCRIPTION</h2>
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
<dt>verify($rrset_ref, $key_ref)</dt> 
<dd>Cryptographically verifies that the signature in this object matches the given RRset and at least one of the given keys. $rrset_ref should be a reference to an array of RR objects, and $key_ref a reference to an array of Zonemaster::LDNS::RR::DNSKEY objects. This method simply returns a true or false value, depending on the result och the check.</dd> 
<dt>verify_str($rrset_ref, $key_ref)</dt> 
<dd>Takes exactly the same arguments as <b>verify()</b> and performs the same action, but instead of true/false it returns a string describing the result. In the case of a successful result the message will be &quot;All OK&quot;. For negative results, the string will describe the reason the verification failed.</dd> 
<dt>verify_time($rrset_ref, $key_ref, $time, $msg)</dt> 
<dd>This is the XS method doing the work for the previous two methods. $rrset_ref and $key_ref are the same as for the other methods. $time is the &quot;time_t&quot; value for which the validation should be made (for the previous two methods it is set to the current computer time). $msg should be a writable scalar, and the string message describing the result will be but in it. The return value from the method is true/false.</dd>
</dl>
