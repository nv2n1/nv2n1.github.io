---
title: "Net::LDNS::RR::DNSKEY(3)"
name: "net-ldns-rr-dnskey"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldns-rr-dnskey/"
description: "Net::LDNS::RR::DNSKEY – Type DNSKEY record"
---

<p>Net::LDNS::RR::DNSKEY – Type DNSKEY record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Net::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>flags()</b></dt> 
<dd>Returns the flag field as a number.</dd> 
<dt><b>protocol()</b></dt> 
<dd>Returns the protocol number.</dd> 
<dt><b>algorithm()</b></dt> 
<dd>Returns the algorithm number.</dd> 
<dt><b>keydata()</b></dt> 
<dd>Returns the cryptographic key in binary form.</dd> 
<dt>ds($hash)</dt> 
<dd>Returns a Net::LDNS::RR::DS record matching this key. The argument must be one of the strings 'sha1', 'sha256', 'sha384' or 'gost'. GOST may not be available, depending on how you ldns library was compiled.</dd> 
<dt><b>keysize()</b></dt> 
<dd>The size of the key stored in the record. For RSA variants, it's the length in bits of the prime number. For DSA variants, it's the key's &quot;T&quot; value (see RFC2536). For DH, it's the value of the &quot;prime length&quot; field (and probably useless, since DH keys can't have signature records).</dd>
</dl>
