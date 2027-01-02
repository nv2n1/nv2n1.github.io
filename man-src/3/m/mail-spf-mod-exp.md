---
title: "Mail::SPF::Mod::Exp(3)"
name: "mail-spf-mod-exp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mod-exp/"
description: "Mail::SPF::Mod::Exp – SPF record \"exp\" modifier class"
---

<p>Mail::SPF::Mod::Exp – SPF record &quot;exp&quot; modifier class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mod::Exp</b> represents an SPF record modifier of type &quot;exp&quot;.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mod::Exp</i></dt> 
<dd>Creates a new SPF record &quot;exp&quot; modifier object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>domain_spec</b></dt> 
<dd>See &quot;new&quot; in Mail::SPF::Mod.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mod::Exp</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMod</i></dt> 
<dd>Creates a new SPF record &quot;exp&quot; modifier object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns <b>'exp'</b>.</dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches a modifier name of <b>'exp'</b>.</dd> 
<dt><b>precedence</b>: returns <i>real</i></dt> 
<dd>Returns a precedence value of <b>0.2</b>. See &quot;precedence&quot; in Mail::SPF::Mod.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>params</b></dt> 
<dd>See &quot;params&quot; in Mail::SPF::Mod.</dd> 
<dt><b>domain_spec</b>: returns <i>Mail::SPF::MacroString</i></dt> 
<dd>Returns the &quot;domain-spec&quot; parameter of the modifier.</dd> 
<dt><b>process($server, </b><b>$request</b><b>, </b><b>$result</b><b>)</b></dt> 
<dd>If the given SPF result is a &quot;fail&quot; result, retrieves the authority domain's explanation string from the modifier's target domain and attaches it to the SPF result. If an error occurs during the retrieval of the explanation string, does nothing, as if the modifier was not present. See RFC 4408, 6.2, for details.</dd>
</dl>
<p>See Mail::SPF::Mod for other supported instance methods.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Mod, Mail::SPF::Term, Mail::SPF::Record</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
