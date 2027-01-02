---
title: "Zonemaster::LDNS::RR::SPF(3)"
name: "zonemaster-ldns-rr-spf"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-spf/"
description: "Zonemaster::LDNS::RR::SPF – Type SPF record"
---

<p>Zonemaster::LDNS::RR::SPF – Type SPF record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>spfdata()</b></dt> 
<dd>Returns the concatenation of all the strings composing the data of the resource record. <p>For example, if an SPF resource record has the following presentation format:</p>  <pre>    test.example. 3600 IN SPF &quot;v=spf1 &quot; &quot;mx &quot; &quot;a &quot; &quot;-all&quot;
    </pre> <p>then spfdata() returns the string &quot;v=spf1 mx a -all&quot;.</p> </dd>
</dl>
