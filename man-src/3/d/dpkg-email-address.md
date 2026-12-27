---
title: "Dpkg::Email::Address(3)"
name: "dpkg-email-address"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-email-address/"
description: "Dpkg::Email::Address – manage an email address"
---

<p>Dpkg::Email::Address – manage an email address</p> <h2>DESCRIPTION</h2>
<p>It provides a class which is able to manage an email address, as used in <b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5) data.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$regex = <b>REGEX()</b></dt> 
<dd>Returns the regex used to parse and validate an email address. <p>It matches two parts, the name and the email.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$addr = Dpkg::Email::Address-&gt;new($string)</dt> 
<dd>Create a new object that can hold an email address.</dd> 
<dt>$name = $addr-&gt;name([$name])</dt> 
<dd>Get and optionally set the email address name. <p>Returns the current or new email name.</p> </dd> 
<dt>$email = $addr-&gt;email([$email])</dt> 
<dd>Get and optionally set the email address email. <p>Returns the current or new email.</p> </dd> 
<dt>$bool = $addr-&gt;parse($string)</dt> 
<dd>Parses $string into the current object replacing the current address. <p>Will die on parse errors.</p> </dd> 
<dt>$string = $addr-&gt;<b>as_string()</b></dt> 
<dd>Returns the email address formatted as a string.</dd> 
<dt>$hashref = $addr-&gt;<b>as_struct()</b></dt> 
<dd>Returns the email address in a hashref with name and email keys.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 0.xx</h3>
<p>This is a private module.</p>
