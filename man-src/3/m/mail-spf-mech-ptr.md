---
title: "Mail::SPF::Mech::PTR(3)"
name: "mail-spf-mech-ptr"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mech-ptr/"
description: "Mail::SPF::Mech::PTR – SPF record \"ptr\" mechanism class"
---

<p>Mail::SPF::Mech::PTR – SPF record &quot;ptr&quot; mechanism class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mech::PTR</b> represents an SPF record mechanism of type &quot;ptr&quot;.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mech::PTR</i></dt> 
<dd>Creates a new SPF record &quot;ptr&quot; mechanism object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>qualifier</b></dt> 
 
<dt><b>domain_spec</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Mech.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mech::PTR</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMech</i></dt> 
<dd>Creates a new SPF record &quot;ptr&quot; mechanism object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>default_qualifier</b></dt> 
 
<dt><b>qualifier_pattern</b></dt> 
<dd>See &quot;Class methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'ptr'</b>.</dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a mechanism name of <b>'ptr'</b>.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b></dt> 
 
<dt><b>qualifier</b></dt> 
 
<dt><b>params</b></dt> 
 
<dt><b>stringify</b></dt> 
<dd>See &quot;Instance methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>domain_spec</b>: returns <i>Mail::SPF::MacroString</i></dt> 
<dd>Returns the &quot;domain-spec&quot; parameter of the mechanism.</dd> 
<dt><b>match($server, </b><b>$request</b><b>)</b>: returns <i>boolean</i></dt> 
<dd>Checks whether the mechanism's target domain name, or a sub-domain thereof, is a &quot;valid&quot; domain name for the given request's IP address (see &quot;ip_address&quot; in Mail::SPF::Request), and returns <b>true</b> if it does, or <b>false</b> otherwise. See &quot;valid_domain_for_ip_address&quot; in Mail::SPF::Util for how domains are validated. See RFC 4408, 5.5, for the description of an equivalent algorithm.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term, Mail::SPF::Mech</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
