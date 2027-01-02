---
title: "Mail::SPF::Mod::Redirect(3)"
name: "mail-spf-mod-redirect"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mod-redirect/"
description: "Mail::SPF::Mod::Redirect – SPF record \"redirect\" modifier class"
---

<p>Mail::SPF::Mod::Redirect – SPF record &quot;redirect&quot; modifier class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mod::Redirect</b> represents an SPF record modifier of type &quot;redirect&quot;.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mod::Redirect</i></dt> 
<dd>Creates a new SPF record &quot;redirect&quot; modifier object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>domain_spec</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Mod.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mod::Redirect</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMod</i></dt> 
<dd>Creates a new SPF record &quot;redirect&quot; modifier object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'redirect'</b>.</dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a modifier name of <b>'redirect'</b>.</dd> 
<dt><b>precedence</b>: returns <i>real</i></dt> 
<dd>Returns a precedence value of <b>0.8</b>. See &quot;precedence&quot; in Mail::SPF::Mod.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>params</b></dt> 
<dd>See &quot;params&quot; in Mail::SPF::Mod.</dd> 
<dt><b>domain_spec</b>: returns <i>Mail::SPF::MacroString</i></dt> 
<dd>Returns the &quot;domain-spec&quot; parameter of the modifier.</dd> 
<dt><b>process($server, </b><b>$request</b><b>, </b><b>$result</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
<dd>If no mechanism matched during the evaluation of the current SPF record, performs a recursive SPF check using the given SPF server and request objects and substituting the modifier's target domain name for the request's authority domain. The result of the recursive SPF check is then thrown as the result of the current record's evaluation. However, if the target domain has no acceptable SPF record, a &quot;permerror&quot; result is thrown. See RFC 4408, 6.1, for details.</dd>
</dl>
<p>See Mail::SPF::Mod for other supported instance methods.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Mod, Mail::SPF::Term, Mail::SPF::Record</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
