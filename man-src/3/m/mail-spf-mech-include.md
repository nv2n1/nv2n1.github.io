---
title: "Mail::SPF::Mech::Include(3)"
name: "mail-spf-mech-include"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mech-include/"
description: "Mail::SPF::Mech::Include – SPF record \"include\" mechanism class"
---

<p>Mail::SPF::Mech::Include – SPF record &quot;include&quot; mechanism class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mech::Include</b> represents an SPF record mechanism of type &quot;include&quot;.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mech::Include</i></dt> 
<dd>Creates a new SPF record &quot;include&quot; mechanism object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>qualifier</b></dt> 
 
<dt><b>domain_spec</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Mech.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mech::Include</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMech</i></dt> 
<dd>Creates a new SPF record &quot;include&quot; mechanism object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>default_qualifier</b></dt> 
 
<dt><b>qualifier_pattern</b></dt> 
<dd>See &quot;Class methods&quot; in Mail::SPF::Mech.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'include'</b>.</dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a mechanism name of <b>'include'</b>.</dd>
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
<dd>Performs a recursive SPF check using the given SPF server and request objects and substituting the mechanism's target domain name for the request's authority domain. The result of the recursive SPF check is translated as follows:  <pre>     Recursive result | Effect
    ------------------+-----------------
     pass             | return true
     fail             | return false
     softfail         | return false
     neutral          | return false
     none             | throw PermError
     permerror        | throw PermError
     temperror        | throw TempError
    </pre> <p>See RFC 4408, 5.2, for the exact algorithm used.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term, Mail::SPF::Mech</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
