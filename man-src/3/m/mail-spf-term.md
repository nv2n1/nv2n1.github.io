---
title: "Mail::SPF::Term(3)"
name: "mail-spf-term"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-term/"
description: "Mail::SPF::Term – SPF record term class"
---

<p>Mail::SPF::Term – SPF record term class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Term</b> represents a term within an SPF record. Mail::SPF::Term cannot be instantiated directly. Create an instance of a concrete sub-class instead.</p> <h3>Constructor</h3>
<p>The following constructor is provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Term</i></dt> 
<dd><i>Abstract</i>. Creates a new SPF record term object. <p>%options is a list of key/value pairs, however Mail::SPF::Term itself specifies no constructor options.</p> </dd> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Term</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidTerm</i></dt> 
<dd><i>Abstract</i>. Creates a new SPF record term object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches any legal name for an SPF record term.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b>: returns <i>string</i>; throws <i>Mail::SPF::ENoUnparsedText</i></dt> 
<dd>Returns the unparsed text of the term. Throws a <i>Mail::SPF::ENoUnparsedText</i> exception if the term was created synthetically instead of being parsed, and no text was provided.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the name of the term.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Mech, Mail::SPF::Mod</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
