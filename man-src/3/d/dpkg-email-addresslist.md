---
title: "Dpkg::Email::AddressList(3)"
name: "dpkg-email-addresslist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-email-addresslist/"
description: "Dpkg::Email::AddressList – manage email address lists"
---

<p>Dpkg::Email::AddressList – manage email address lists</p> <h2>DESCRIPTION</h2>
<p>It provides a class which is able to manage email address lists, as used in <b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5) data.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$regex = <b>PARSE_REGEX()</b></dt> 
<dd>Returns the regex used to parse email address lists. <p>Matches on a single entire email address.</p> </dd> 
<dt>$regex = <b>CHECK_REGEX()</b></dt> 
<dd>Returns the regex used to validate email address lists.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$addrlist = Dpkg::Email::AddressList-&gt;new($string)</dt> 
<dd>Create a new object that can hold an email address list.</dd> 
<dt>@addrlist = $addrlist-&gt;<b>addrlist()</b></dt> 
<dd>Returns a list of Dpkg::Email::Address objects that art part of this email address list object.</dd> 
<dt>$bool = $addrlist-&gt;parse($string)</dt> 
<dd>Parses $string into the current object replacing the current address list. <p>Will die on parse errors.</p> </dd> 
<dt>$bool = $addrlist-&gt;contains($addr)</dt> 
<dd>Checks whether the $addr Dpkg::Email::Address is present in the email address list.</dd> 
<dt>$string = $addrlist-&gt;<b>as_string()</b></dt> 
<dd>Returns the email address list formatted as a string of email addresses separated by commas.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
