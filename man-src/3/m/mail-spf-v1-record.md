---
title: "Mail::SPF::v1::Record(3)"
name: "mail-spf-v1-record"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-v1-record/"
description: "Mail::SPF::v1::Record – SPFv1 record class"
---

<p>Mail::SPF::v1::Record – SPFv1 record class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<pre><code>See Mail::SPF::Record.</code></pre><h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::v1::Record</b> represents an <b>SPFv1</b> (&quot;v=spf1&quot;) record.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::v1::Record</i></dt> 
<dd>Creates a new SPFv1 record object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>text</b></dt> 
 
<dt><b>terms</b></dt> 
 
<dt><b>global_mods</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Record.</dd> 
<dt><b>scopes</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Record. Since SPFv1 records always implicitly cover the &quot;helo&quot; and &quot;mfrom&quot; scopes, this option must either be exactly <b>['helo',</b> <b>'mfrom']</b> (or <b>['mfrom', 'helo']</b>) or be omitted.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::v1::Record</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidRecordVersion</i>, <i>Mail::SPF::ESyntaxError</i></dt> 
<dd>Creates a new SPFv1 record object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>version_tag_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a version tag of <b>'v=spf1'</b>.</dd> 
<dt><b>default_qualifier</b></dt> 
 
<dt><b>results_by_qualifier</b></dt> 
<dd>See &quot;Class methods&quot; in Mail::SPF::Record.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b></dt> 
 
<dt><b>scopes</b></dt> 
 
<dt><b>terms</b></dt> 
 
<dt><b>global_mods</b></dt> 
 
<dt><b>global_mod</b></dt> 
 
<dt><b>stringify</b></dt> 
 
<dt><b>eval</b></dt> 
<dd>See &quot;Instance methods&quot; in Mail::SPF::Record.</dd> 
<dt><b>version_tag</b>: returns <i>string</i></dt> 
<dd>Returns <b>'v=spf1'</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term, Mail::SPF::Mech, Mail::SPF::Mod</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
