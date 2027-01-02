---
title: "Mail::SPF::Record(3)"
name: "mail-spf-record"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-record/"
description: "Mail::SPF::Record – Abstract base class for SPF records"
---

<p>Mail::SPF::Record – Abstract base class for SPF records</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>SYNOPSIS</h2>
<h3>Creating a record from a string</h3><pre><code>    use Mail::SPF::v1::Record;
    my $record = Mail::SPF::v1::Record-&gt;new_from_string("v=spf1 a mx -all");</code></pre><h3>Creating a record synthetically</h3><pre><code>    use Mail::SPF::v2::Record;
    my $record = Mail::SPF::v2::Record-&gt;new(
        scopes      =&gt; ['mfrom', 'pra'],
        terms       =&gt; [
            Mail::SPF::Mech::A-&gt;new(),
            Mail::SPF::Mech::MX-&gt;new(),
            Mail::SPF::Mech::All-&gt;new(qualifier =&gt; '-')
        ],
        global_mods =&gt; [
            Mail::SPF::Mod::Exp-&gt;new(domain_spec =&gt; 'spf-exp.example.com')
        ]
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>Mail::SPF::Record</b> is an abstract base class for SPF records. It cannot be instantiated directly. Create an instance of a concrete sub-class instead.</p> <h3>Constructor</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Record</i></dt> 
<dd>Creates a new SPF record object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>text</b></dt> 
<dd>A <i>string</i> denoting the unparsed text of the record.</dd> 
<dt><b>scopes</b></dt> 
<dd>A reference to an <i>array</i> of <i>string</i>s denoting the scopes that are covered by the record (see the description of the &quot;scope&quot; option of Mail::SPF::Request's &quot;new&quot; constructor).</dd> 
<dt><b>terms</b></dt> 
<dd>A reference to an <i>array</i> of <i>Mail::SPF::Term</i> (i.e. <i>Mail::SPF::Mech</i> or <i>Mail::SPF::Mod</i>) objects that make up the record. <i>Mail::SPF::GlobalMod</i> objects must not be included here, but should be specified using the &quot;global_mods&quot; option instead.</dd> 
<dt><b>global_mods</b></dt> 
<dd>A reference to an <i>array</i> of <i>Mail::SPF::GlobalMod</i> objects that are global modifiers of the record.</dd>
</dl> 
<dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Record</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidRecordVersion</i>, <i>Mail::SPF::ESyntaxError</i></dt> 
<dd>Creates a new SPF record object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>version_tag_pattern</b>: returns <i>Regexp</i></dt> 
<dd><i>Abstract</i>. Returns a regular expression that matches a legal version tag. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::Record.</p> </dd> 
<dt><b>default_qualifier</b>: returns <i>string</i></dt> 
<dd>Returns the default qualifier, i.e. <b>'+'</b>.</dd> 
<dt><b>results_by_qualifier</b>: returns <i>hash</i> of <i>string</i></dt> 
<dd>Returns a reference to a hash that maps qualifiers to result codes as follows:  <pre>     Qualifier | Result code
    -----------+-------------
         +     | pass
         -     | fail
         ~     | softfail
         ?     | neutral
    </pre> </dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b>: returns <i>string</i>; throws <i>Mail::SPF::ENoUnparsedText</i></dt> 
<dd>Returns the unparsed text of the record. Throws a <i>Mail::SPF::ENoUnparsedText</i> exception if the record was created synthetically instead of being parsed, and no text was provided.</dd> 
<dt><b>version_tag</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the version tag of the record. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::Record.</p> </dd> 
<dt><b>scopes</b>: returns <i>list</i> of <i>string</i></dt> 
<dd>Returns a list of the scopes that are covered by the record. See the description of the &quot;new&quot; constructor's &quot;scopes&quot; option.</dd> 
<dt><b>terms</b>: returns <i>list</i> of <i>Mail::SPF::Term</i></dt> 
<dd>Returns a list of the terms that make up the record, excluding any global modifiers, which are returned by the &quot;global_mods&quot; method. See the description of the &quot;new&quot; constructor's &quot;terms&quot; option.</dd> 
<dt><b>global_mods</b>: returns <i>list</i> of <i>Mail::SPF::GlobalMod</i></dt> 
<dd>Returns a list of the global modifiers of the record, ordered ascending by modifier precedence. See the description of the &quot;new&quot; constructor's &quot;global_mods&quot; option.</dd> 
<dt><b>global_mod($mod_name)</b>: returns <i>Mail::SPF::GlobalMod</i></dt> 
<dd>Returns the global modifier of the given name if it is present in the record. Returns <b>undef</b> otherwise. Use this method if you wish to retrieve a specific global modifier as opposed to getting all of them.</dd> 
<dt><b>stringify</b>: returns <i>string</i></dt> 
<dd>Returns the record's version tag and terms (including the global modifiers) formatted as a string. You can simply use a Mail::SPF::Record object as a string for the same effect, see &quot;OVERLOADING&quot;.</dd> 
<dt><b>eval($server, </b><b>$request</b><b>)</b>: throws <i>Mail::SPF::Result</i></dt> 
<dd>Evaluates the SPF record in the context of the request parameters represented by the given <i>Mail::SPF::Request</i> object. The given <i>Mail::SPF::Server</i> object is used for performing DNS look-ups. Throws a <i>Mail::SPF::Result</i> object matching the outcome of the evaluation; see Mail::SPF::Result. See RFC 4408, 4.6 and 4.7, for the exact algorithm used.</dd>
</dl> <h2>OVERLOADING</h2>
<p>If a Mail::SPF::Record object is used as a <i>string</i>, the &quot;stringify&quot; method is used to convert the object into a string.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF, Mail::SPF::v1::Record, Mail::SPF::v2::Record, Mail::SPF::Term, Mail::SPF::Mech, Mail::SPF::Mod</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
