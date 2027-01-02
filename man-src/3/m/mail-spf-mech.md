---
title: "Mail::SPF::Mech(3)"
name: "mail-spf-mech"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spf-mech/"
description: "Mail::SPF::Mech – SPF record mechanism base class"
---

<p>Mail::SPF::Mech – SPF record mechanism base class</p> <h2>VERSION</h2>
<p>version 3.20260331</p> <h2>DESCRIPTION</h2>
<p>An object of class <b>Mail::SPF::Mech</b> represents a mechanism within an SPF record. Mail::SPF::Mech cannot be instantiated directly. Create an instance of a concrete sub-class instead.</p> <h3>Constructors</h3>
<p>The following constructors are provided:</p>
<dl> 
<dt><b>new(%options)</b>: returns <i>Mail::SPF::Mech</i></dt> 
<dd><i>Abstract</i>. Creates a new SPF record mechanism object. <p>%options is a list of key/value pairs representing any of the following options:</p> </dd>
</dl> <dl> 
<dt><b>text</b></dt> 
<dd>A <i>string</i> denoting the unparsed text of the mechanism.</dd> 
<dt><b>qualifier</b></dt> 
<dd>A single-character <i>string</i> denoting the qualifier of the mechanism. Any of the following may be specified: <b>'+'</b> (&quot;Pass&quot;), <b>'-'</b> (&quot;Fail&quot;), <b>'~'</b> (&quot;SoftFail&quot;), <b>'?'</b> (&quot;Neutral&quot;). See RFC 4408, 4.6.2 and 2.5, for their meanings. Defaults to <b>'+'</b>.</dd> 
<dt><b>name</b></dt> 
<dd>A <i>string</i> denoting the name of the mechanism. <i>Required</i> if a generic <i>Mail::SPF::Mech</i> object (as opposed to a specific sub-class) is being constructed.</dd> 
<dt><b>ip_network</b></dt> 
<dd>A <i>NetAddr::IP</i> object denoting an optional IP address network parameter of the mechanism. Can be either an IPv4 or an IPv6 address, with an optional network prefix length. IPv4-mapped IPv6 addresses (e.g. '::ffff:192.168.0.1') must <i>not</i> be specified directly, but as plain IPv4 addresses.</dd> 
<dt><b>domain_spec</b></dt> 
<dd>Either a plain <i>string</i> or a <i>Mail::SPF::MacroString</i> object denoting an optional &quot;domain-spec&quot; parameter of the mechanism.</dd> 
<dt><b>ipv4_prefix_length</b></dt> 
 
<dt><b>ipv6_prefix_length</b></dt> 
<dd>A <i>string</i> denoting an optional IPv4 or IPv6 network prefix length for the &quot;domain_spec&quot; of the mechanism. Note that these options do not apply to the &quot;ip_network&quot; option, which already includes an optional network prefix length.</dd>
</dl> <p>Other options may be specified by sub-classes of Mail::SPF::Mech.</p> <dl> 
<dt><b>new_from_string($text, </b><b>%options</b><b>)</b>: returns <i>Mail::SPF::Mech</i>; throws <i>Mail::SPF::ENothingToParse</i>, <i>Mail::SPF::EInvalidMech</i></dt> 
<dd><i>Abstract</i>. Creates a new SPF record mechanism object by parsing the string and any options given.</dd>
</dl> <h3>Class methods</h3>
<p>The following class methods are provided:</p>
<dl> 
<dt><b>default_qualifier</b>: returns <i>string</i></dt> 
<dd>Returns the default qualifier, i.e. <b>'+'</b>.</dd> 
<dt><b>default_ipv4_prefix_length</b>: returns <i>integer</i></dt> 
<dd>Returns the default IPv4 network prefix length, i.e. <b>32</b>.</dd> 
<dt><b>default_ipv6_prefix_length</b>: returns <i>integer</i></dt> 
<dd>Returns the default IPv6 network prefix length, i.e. <b>128</b>.</dd> 
<dt><b>qualifier_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches any legal mechanism qualifier, i.e. <b>'+'</b>, <b>'-'</b>, <b>'~'</b>, or <b>'?'</b>.</dd> 
<dt><b>name</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the name of the mechanism. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::Mech.</p> </dd> 
<dt><b>name_pattern</b>: returns <i>Regexp</i></dt> 
<dd>Returns a regular expression that matches any legal mechanism name.</dd>
</dl> <h3>Instance methods</h3>
<p>The following instance methods are provided:</p>
<dl> 
<dt><b>text</b>: returns <i>string</i>; throws <i>Mail::SPF::ENoUnparsedText</i></dt> 
<dd>Returns the unparsed text of the mechanism. Throws a <i>Mail::SPF::ENoUnparsedText</i> exception if the mechanism was created synthetically instead of being parsed, and no text was provided.</dd> 
<dt><b>qualifier</b>: returns <i>string</i></dt> 
<dd>Returns the qualifier of the mechanism. See the description of the &quot;new&quot; constructor's &quot;qualifier&quot; option.</dd> 
<dt><b>params</b>: returns <i>string</i></dt> 
<dd><i>Abstract</i>. Returns the mechanism's parameters formatted as a string. <p>A sub-class of Mail::SPF::Mech does not have to implement this method if it supports no parameters.</p> </dd> 
<dt><b>stringify</b>: returns <i>string</i></dt> 
<dd>Formats the mechanism's qualifier, name, and parameters as a string and returns it. (A qualifier that matches the default of <b>'+'</b> is omitted.) You can simply use a Mail::SPF::Mech object as a string for the same effect, see &quot;OVERLOADING&quot;.</dd> 
<dt><b>domain($server, </b><b>$request</b><b>)</b>: returns <i>string</i></dt> 
<dd>Returns the target domain of the mechanism. Depending on whether the mechanism does have an explicit &quot;domain_spec&quot; parameter, this is either the macro-expanded &quot;domain_spec&quot; parameter, or the request's authority domain (see &quot;authority_domain&quot; in Mail::SPF::Request) otherwise. Both a <i>Mail::SPF::Server</i> and a <i>Mail::SPF::Request</i> object are required for resolving the target domain.</dd> 
<dt><b>match($server, </b><b>$request</b><b>)</b>: returns <i>boolean</i>; throws <i>Mail::SPF::Result::Error</i></dt> 
<dd><i>Abstract</i>. Checks whether the mechanism matches the parameters of the given request (see Mail::SPF::Request) and returns <b>true</b> if it does, or <b>false</b> otherwise. In any case, takes both a <i>Mail::SPF::Server</i> and a <i>Mail::SPF::Request</i> object. <p>This method is abstract and must be implemented by sub-classes of Mail::SPF::Mech.</p> </dd> 
<dt><b>match_in_domain($server, </b><b>$request</b><b>)</b>: returns <i>boolean</i>; throws <i>Mail::SPF::Result::Error</i></dt> 
 
<dt><b>match_in_domain($server, </b><b>$request</b><b>, </b><b>$domain</b><b>)</b>: returns <i>boolean</i>; throws <i>Mail::SPF::Result::Error</i></dt> 
<dd>Checks whether the mechanism's target domain name (that is, any of its DNS &quot;A&quot; or &quot;AAAA&quot; records) matches the given request's IP address (see &quot;ip_address&quot; in Mail::SPF::Request), and returns <b>true</b> if it does, or <b>false</b> otherwise. If an explicit domain is specified, it is used instead of the mechanism's target domain. The mechanism's IP network prefix lengths are respected when matching DNS address records against the request's IP address. See RFC 4408, 5, for the exact algorithm used. <p>This method exists mainly for the convenience of sub-classes of Mail::SPF::Mech.</p> </dd> 
<dt><b>explain($server, </b><b>$request</b><b>, </b><b>$result</b><b>)</b></dt> 
<dd>Locally generates an explanation for why the mechanism caused the given result, and stores it in the given request object's state. <p>There is no need to override this method in sub-classes. See the &quot;explanation_template&quot; method.</p> </dd> 
<dt><b>explanation_template($server, </b><b>$request</b><b>, </b><b>$result</b><b>)</b>: returns <i>string</i></dt> 
<dd>Returns a macro string template for a locally generated explanation for why the mechanism caused the given result object. <p>Sub-classes should either define an &quot;explanation_templates_by_result_code&quot; hash constant with their own templates, or override this method.</p> </dd>
</dl> <h2>OVERLOADING</h2>
<p>If a Mail::SPF::Mech object is used as a <i>string</i>, the &quot;stringify&quot; method is used to convert the object into a string.</p> <h2>SEE ALSO</h2>
<p>Mail::SPF::Mech::All, Mail::SPF::Mech::IP4, Mail::SPF::Mech::IP6, Mail::SPF::Mech::A, Mail::SPF::Mech::MX, Mail::SPF::Mech::PTR, Mail::SPF::Mech::Exists, Mail::SPF::Mech::Include</p>
<p>Mail::SPF, Mail::SPF::Record, Mail::SPF::Term</p>
<p>&lt;http://tools.ietf.org/html/rfc4408&gt;</p>
<p>For availability, support, and license information, see the README file included with Mail::SPF.</p> <h2>AUTHORS</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;, Shevek &lt;cpan@anarres.org&gt;</p>
