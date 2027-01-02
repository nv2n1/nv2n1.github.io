---
title: "Mail::SPF::Mod(3)"
name: "mail-spf-mod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mod/"
description: "Mail::SPF::Mod – SPF record modifier base class"
---

<p>Mail::SPF::Mod – SPF record modifier base class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mod</b> represents a modifier within an SPF record. Mail::SPF::Mod cannot be instantiated directly. Create an instance of a concrete sub-class instead.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mod</i></dt> 
<dd><i>Abstract</i>. Creates a new SPF record modifier object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>text</b></dt> 
<dd>A <i>string</i> denoting the unparsed text of the modifier.</dd> 
<dt><b>name</b></dt> 
<dd>A <i>string</i> denoting the name of the modifier. <i>Required</i> if a generic <i>Mail::SPF::Mod</i> object (as opposed to a specific sub-class) is being constructed.</dd> 
<dt><b>domain_spec</b></dt> 
<dd>Either a plain <i>string</i> or a <i>Mail::SPF::MacroString</i> object denoting an optional &quot;domain-spec&quot; parameter of the mechanism.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mod</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMod</i></dt> 
<dd><i>Abstract</i>. Creates a new SPF record modifier object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches any legal modifier name.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b>: returns <i>string</i>; throws <i>Mail::SPF::ENoUnparsedText</i></dt> 
<dd>Returns the unparsed text of the modifier. Throws a <i>Mail::SPF::ENoUnparsedText</i> exception if the modifier was created synthetically instead of being parsed, and no text was provided.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd>Returns the name of the modifier.</dd> 
<dt><b>params</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the modifier's parameters formatted as a string. <p>A sub-class of Mail::SPF::Mod does not have to implement this method if it supports no parameters, although this is highly unlikely.</p> </dd> 
<dt><b>stringify</b>: returns <i>string</i></dt> 
<dd>Formats the modifier's name and parameters as a string and returns it. You can simply use a Mail::SPF::Mod object as a string for the same effect, see &quot;OVERLOADING&quot;.</dd> 
<dt><b>process</b>: throws <i>Mail::SPF::Result</i>, <i>Mail::SPF::Result::Error</i>, <i>Mail::SPF::Exception</i></dt> 
<dd><i>Abstract</i>. Processes the modifier. What that means depends on the actual implementation in sub-classes. See &quot;MODIFIER TYPES&quot; below. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::Mod.</p> </dd>
</dl> <h2>MODIFIER TYPES</h2>
<p>There are different basic types of modifiers, which are described below. All of them are provided by the <b>Mail::SPF::Mod</b> module.</p> <h3>Global modifiers - <b>Mail::SPF::GlobalMod</b></h3>
<p><b>SPFv1</b> (RFC 4408) only knows &quot;global&quot; modifiers. A global modifier may appear anywhere in an SPF record, but only once. During evaluation of the record, global modifiers are processed after the last mechanism has been evaluated and an SPF result has been determined.</p>
<p>The following additional class method is provided by <b>Mail::SPF::GlobalMod</b>:</p>
<dl> 
<dt><b>precedence</b>: returns <i>real</i></dt> 
<dd><i>Abstract</i>. Returns a <i>real</i> number between <b>0</b> and <b>1</b> denoting the precedence of the type of the global modifier. Global modifiers present in an SPF record are processed in the order of their precedence values, <b>0</b> meaning &quot;first&quot;. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::GlobalMod.</p> </dd>
</dl>
<p>The following specific instance method is provided by <b>Mail::SPF::GlobalMod</b>:</p>
<dl> 
<dt><b>process($server, </b><b>$request</b><b>, </b><b>$result</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
<dd><i>Abstract</i>. Processes the modifier. What that means depends on the actual implementation in sub-classes. Takes both a <i>Mail::SPF::Server</i> and a <i>Mail::SPF::Request</i> object. As global modifiers are generally processed <i>after</i> an SPF result has already been determined, takes also the current <i>Mail::SPF::Result</i>. If the modifier wishes to modify the SPF result, it may throw a different <i>Mail::SPF::Result</i> object. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::GlobalMod.</p> </dd>
</dl> <h3>Positional modifiers - <b>Mail::SPF::PositionalMod</b></h3>
<p><b>Sender ID</b> (RFC 4406) introduces the concept of &quot;positional&quot; modifiers. According to RFC 4406, a positional modifier must follow a mechanism and applies to that, and only that, mechanism. However, because this definition is not very useful, and because no positional modifiers have been defined based on it as of yet, <b>Mail::SPF</b> deviates from RFC 4406 as follows:</p>
<p>A positional modifier may appear anywhere in an SPF record, and it is stateful, i.e. it applies to all mechanisms and modifiers that follow it. Positional modifiers are generally multiple, i.e. they may appear any number of times throughout the record. During evaluation of the record, positional modifiers are processed at exactly the time when they are encountered by the evaluator. Consequently, all positional modifiers are processed before an SPF result is determined.</p>
<p>The following specific instance method is provided by <b>Mail::SPF::PositionalMod</b>:</p>
<dl> 
<dt><b>process($server, </b><b>$request</b><b>)</b>: throws <i>Mail::SPF::Result::Error</i>, <i>Mail::SPF::Exception</i></dt> 
<dd><i>Abstract</i>. Processes the modifier. What that means depends on the actual implementation in sub-classes. Takes both a <i>Mail::SPF::Server</i> and a <i>Mail::SPF::Request</i> object. As global modifiers are generally processed <i>before</i> an SPF result has been determined, no result object is available to the modifier. The modifier can (at least at this time) not directly modify the final SPF result, however it may throw an exception to signal an error condition. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::PositionalMod.</p> </dd>
</dl> <h3>Unknown modifiers - <b>Mail::SPF::UnknownMod</b></h3>
<p>Both <b>SPFv1</b> and <b>Sender ID</b> allow unknown modifiers to appear in SPF records in order to allow new modifiers to be introduced without breaking existing implementations. Obviously, unknown modifiers are neither global nor positional, but they may appear any number of times throughout the record and are simply ignored during evaluation of the record.</p>
<p>Also obviously, <b>Mail::SPF::UnknownMod</b> does not support a &quot;process&quot; method.</p>
<p>The following specific instance method is provided by <b>Mail::SPF::UnknownMod</b>:</p>
<dl> 
<dt><b>params</b>: returns <i>string</i></dt> 
<dd>Returns the modifier's unparsed value as a string.</dd>
</dl> <h2>OVERLOADING</h2>
<p>If a Mail::SPF::Mod object is used as a <i>string</i>, the &quot;stringify&quot; method is used to convert the object into a string.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF::Mod::Redirect, Mail::SPF::Mod::Exp</p>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
