---
title: "Mail::SPF::v2::Record(3)"
name: "mail-spf-v2-record"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-v2-record/"
description: "Mail::SPF::v2::Record – Sender ID (\"spf2.0\") record class"
---

<p>Mail::SPF::v2::Record – Sender ID (&quot;spf2.0&quot;) record class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<pre><code>See Mail::SPF::Record.</code></pre><h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::v2::Record</b> represents a <b>Sender ID</b> (&quot;spf2.0&quot;) record.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::v2::Record</i></dt> 
<dd>Creates a new Sender ID (&quot;spf2.0&quot;) record object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>text</b></dt> 
 
<dt><b>terms</b></dt> 
 
<dt><b>global_mods</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Record.</dd> 
<dt><b>scopes</b></dt> 
<dd><i>Required</i>. See &quot;new&quot; in Mail::SPF::Record. The <b>'mfrom'</b> and <b>'pra'</b> scopes are supported. There is no default.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::v2::Record</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidRecordVersion</i>, <i>Mail::SPF::ESyntaxError</i></dt> 
<dd>Creates a new Sender ID (&quot;spf2.0&quot;) record object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>version_tag_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a version tag of <b>'spf2.0/'</b> plus a comma-separated list of any of the <b>'mfrom'</b> and <b>'pra'</b> scopes. The following are valid version tags:  <pre>    spf2.0/mfrom
    spf2.0/pra
    spf2.0/mfrom,pra
    spf2.0/pra,mfrom
    </pre> </dd> 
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
<dd>Returns <b>'spf2.0/'</b> plus a comma-separated list of the scopes of the record. See &quot;version_tag_pattern&quot; for a list of possible return values.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term, Mail::SPF::Mech, Mail::SPF::Mod</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
