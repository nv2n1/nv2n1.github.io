---
title: "Mail::SPF::Mech::MX(3)"
name: "mail-spf-mech-mx"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mech-mx/"
description: "Mail::SPF::Mech::MX – SPF record \"mx\" mechanism class"
---

<p>Mail::SPF::Mech::MX – SPF record &quot;mx&quot; mechanism class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mech::MX</b> represents an SPF record mechanism of type &quot;mx&quot;.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mech::MX</i></dt> 
<dd>Creates a new SPF record &quot;mx&quot; mechanism object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>qualifier</b></dt> 
 
<dt><b>domain_spec</b></dt> 
 
<dt><b>ipv4_prefix_length</b></dt> 
 
<dt><b>ipv6_prefix_length</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Mech.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mech::MX</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMech</i></dt> 
<dd>Creates a new SPF record &quot;mx&quot; mechanism object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>default_qualifier</b></dt> 
 
<dt><b>default_ipv4_prefix_length</b></dt> 
 
<dt><b>default_ipv6_prefix_length</b></dt> 
 
<dt><b>qualifier_pattern</b></dt> 
<dd>See &quot;Class methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'mx'</b>.</dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a mechanism name of <b>'mx'</b>.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b></dt> 
 
<dt><b>qualifier</b></dt> 
 
<dt><b>params</b></dt> 
 
<dt><b>stringify</b></dt> 
 
<dt><b>domain</b></dt> 
 
<dt><b>match_in_domain</b></dt> 
<dd>See &quot;Instance methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>domain_spec</b>: returns <i>Mail::SPF::MacroString</i></dt> 
<dd>Returns the &quot;domain-spec&quot; parameter of the mechanism.</dd> 
<dt><b>ipv4_prefix_length</b>: returns <i>integer</i></dt> 
<dd>Returns the IPv4 network prefix length of the mechanism.</dd> 
<dt><b>ipv6_prefix_length</b>: returns <i>integer</i></dt> 
<dd>Returns the IPv6 network prefix length of the mechanism.</dd> 
<dt><b>match($server, </b><b>$request</b><b>)</b>: returns <i>boolean</i></dt> 
<dd>Checks whether any MX hosts of the mechanism's target domain name (that is, any of the host addresses of its DNS &quot;MX&quot; records) matches the given request's IP address (see &quot;ip_address&quot; in Mail::SPF::Request), and returns <b>true</b> if it does, or <b>false</b> otherwise. The mechanism's IP network prefix lengths are respected when matching address records against the request's IP address. See RFC 4408, 5 and 5.4, for the exact algorithm used.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term, Mail::SPF::Mech</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
