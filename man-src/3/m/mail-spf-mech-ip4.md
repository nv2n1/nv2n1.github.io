---
title: "Mail::SPF::Mech::IP4(3)"
name: "mail-spf-mech-ip4"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mech-ip4/"
description: "Mail::SPF::Mech::IP4 – SPF record \"ip4\" mechanism class"
---

<p>Mail::SPF::Mech::IP4 – SPF record &quot;ip4&quot; mechanism class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mech::IP4</b> represents an SPF record mechanism of type &quot;ip4&quot;.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mech::IP4</i></dt> 
<dd>Creates a new SPF record &quot;ip4&quot; mechanism object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>qualifier</b></dt> 
 
<dt><b>ip_network</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Mech.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mech::IP4</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMech</i></dt> 
<dd>Creates a new SPF record &quot;ip4&quot; mechanism object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>default_qualifier</b></dt> 
 
<dt><b>default_ipv4_prefix_length</b></dt> 
 
<dt><b>qualifier_pattern</b></dt> 
<dd>See &quot;Class methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'ip4'</b>.</dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a mechanism name of <b>'ip4'</b>.</dd>
</dl>
<p>See Mail::SPF::Mech for other supported class methods.</p> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b></dt> 
 
<dt><b>qualifier</b></dt> 
 
<dt><b>params</b></dt> 
 
<dt><b>stringify</b></dt> 
<dd>See &quot;Instance methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>ip_network</b>: returns <i>NetAddr::IP</i></dt> 
<dd>Returns the IP address network parameter of the mechanism.</dd> 
<dt><b>match($server, </b><b>$request</b><b>)</b>: returns <i>boolean</i></dt> 
<dd>Returns <b>true</b> if the mechanism's &quot;ip_network&quot; equals or contains the given request's IP address, or <b>false</b> otherwise. See RFC 4408, 5.6, for details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term, Mail::SPF::Mech</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
