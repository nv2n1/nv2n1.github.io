---
title: "Zonemaster::LDNS::RR::TXT(3)"
name: "zonemaster-ldns-rr-txt"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zonemaster-ldns-rr-txt/"
description: "Zonemaster::LDNS::RR::TXT – Type TXT record"
---

<p>Zonemaster::LDNS::RR::TXT – Type TXT record</p> <h2>DESCRIPTION</h2>
<p>A subclass of Zonemaster::LDNS::RR, so it has all the methods of that class available in addition to the ones documented here.</p> <h2>METHODS</h2>
<dl> 
<dt><b>txtdata()</b></dt> 
<dd>Returns the concatenation of all the strings composing the data of the resource record. <p>For example, if a TXT resource record has the following presentation format:</p>  <pre>    txt.test.example. 3600 IN TXT &quot;I &quot; &quot;am &quot; &quot;split up in &quot; &quot;lit&quot; &quot;tle pieces&quot;
    </pre> <p>then txtdata() returns the string &quot;I am split up in little pieces&quot;.</p> </dd>
</dl>
