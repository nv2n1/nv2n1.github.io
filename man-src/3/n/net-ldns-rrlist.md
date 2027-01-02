---
title: "Net::LDNS::RRList(3)"
name: "net-ldns-rrlist"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldns-rrlist/"
description: "Net::LDNS::RR – common baseclass for all classes representing resource records."
---

<p>Net::LDNS::RR – common baseclass for all classes representing resource records.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rrlist = $packet-&gt;all;</code></pre><h2>INSTANCE METHODS</h2>
<dl> 
<dt><b>count()</b></dt> 
<dd>Returns the number of items in the list.</dd> 
<dt>push($rr)</dt> 
<dd>Pushes an RR onto the list.</dd> 
<dt><b>pop()</b></dt> 
<dd>Pops an RR off the list.</dd> 
<dt><b>is_rrset()</b></dt> 
<dd>Returns true or false depending on if the list is an RRset or not.</dd>
</dl>
