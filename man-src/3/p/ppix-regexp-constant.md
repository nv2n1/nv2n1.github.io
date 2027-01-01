---
title: "PPIx::Regexp::Constant(3)"
name: "ppix-regexp-constant"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-constant/"
description: "PPIx::Regexp::Constant – Constants for the PPIx::Regexp system"
---

<p>PPIx::Regexp::Constant – Constants for the PPIx::Regexp system</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Constant qw{ TOKEN_UNKNOWN }
 print "An unknown token's class is TOKEN_UNKNOWN\n";</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Constant&quot; is an Exporter.</p>
<p>&quot;PPIx::Regexp::Constant&quot; has no descendants.</p> <h2>DETAILS</h2>
<p>This module defines manifest constants for use by the various &quot;PPIx::Regexp&quot; modules. These constants are to be considered <b>private</b> to the &quot;PPIx::Regexp&quot; system, and the author reserves the right to change them without notice.</p>
<p>This module exports the following manifest constants:</p> <h3>@CARP_NOT</h3>
<p>This global variable contains the names of all modules in the package.</p> <h3>ARRAY_REF</h3>
<p>This is the result of &quot;ref []&quot;.</p> <h3>CODE_REF</h3>
<p>This is the result of &quot;ref sub {}&quot;.</p> <h3>COOKIE_CLASS</h3>
<p>The name of the cookie used to control the construction of character classes.</p>
<p>This cookie is set in PPIx::Regexp::Token::Structure when the left square bracket is encountered, and cleared in the same module when a right square bracket is encountered.</p> <h3>COOKIE_LOOKAROUND_ASSERTION</h3>
<p>The name of the cookie used to control the parsing of zero-width assertions.</p>
<p>This cookie is set in PPIx::Regexp::Token::GroupType::Assertion, and it persists until the end of the assertion.</p> <h3>COOKIE_QUANT</h3>
<p>The name of the cookie used to control the construction of curly bracketed quantifiers.</p>
<p>This cookie is set in PPIx::Regexp::Token::Structure when a left curly bracket is encountered. It requests itself to be cleared on encountering anything other than a literal comma, a literal digit, or an interpolation, or if more than one comma is encountered. If it survives until PPIx::Regexp::Token::Structure processes the right curly bracket, it is cleared there.</p> <h3>COOKIE_QUOTE</h3>
<p>The name of the cookie used to control the parsing of &quot;\Q ... \E&quot; quoted literals.</p>
<p>This cookie is set in PPIx::Regexp::Token::Control when a &quot;\Q&quot; is encountered, and it persists until the next &quot;\E&quot;.</p> <h3>COOKIE_REGEX_SET</h3>
<p>The name of the cookie used to control regular expression sets.</p> <h3>FALSE</h3>
<p>A false value. The author makes no commitment what the exact value is, only that Boolean operations will see it as false.</p> <h3>HASH_REF</h3>
<p>This is the result of &quot;ref {}&quot;.</p> <h3>INFINITY</h3>
<p>This is the IEEE 754 value of &quot;Inf&quot; if that can be generated, or an opaque overloaded object if not. Because the object does not (and I think can not) implement the complete behavior of IEEE 754 &quot;Inf&quot;, this manifest constant should only be used for stringification and numeric comparison. Be aware that the numification of the object has to be the same as its stringification to keep looks_like_number() happy. <b>Caveat coder</b>.</p> <h3>LITERAL_LEFT_CURLY_ALLOWED</h3>
<p>The Perl version at which allowed unescaped literal left curly brackets were removed. This may make more sense if I mention that its value is &quot;undef&quot;.</p> <h3>LITERAL_LEFT_CURLY_REMOVED_PHASE_1</h3>
<p>The Perl version at which the first phase of unescaped literal left curly bracket removal took place. The value of this constant is '5.025001'.</p> <h3>LITERAL_LEFT_CURLY_REMOVED_PHASE_2</h3>
<p>The Perl version at which the second phase of unescaped literal left curly bracket removal took place. The value of this constant is &quot;undef&quot;, but it will be assigned a value when the timing of the second phase is known.</p> <h3>LITERAL_LEFT_CURLY_REMOVED_PHASE_3</h3>
<p>The Perl version at which the third phase of unescaped literal left curly bracket removal took place. This is the removal of curly brackets after a left parenthesis. The value of this constant is &quot;undef&quot;, but it will be assigned a value when the timing of the second phase is known.</p> <h3>MINIMUM_PERL</h3>
<p>The minimum version of Perl understood by this parser, as a float. It is currently set to 5.000, since that is the minimum version of Perl accessible to the author.</p> <h3>MODIFIER_GROUP_MATCH_SEMANTICS</h3>
<p>The name of the PPIx::Regexp::Token::Modifier group used to control match semantics.</p> <h3>MSG_LOOK_BEHIND_TOO_LONG</h3>
<p>An appropriate error message for an unknown entity created from a quantifier which would make a look-behind assertion too long. This is cribbed verbatim from the Perl error message.</p> <h3>MSG_PROHIBITED_BY_STRICT</h3>
<p>An appropriate error message for an unknown entity created because 'strict' was in effect. This is rank ad-hocery, and more than usually subject to being changed, without any notice whatsoever. Caveat user.</p> <h3>NODE_UNKNOWN</h3>
<p>The name of the class that represents an unknown node. That is, PPIx::Regexp::Node::Unknown.</p> <h3>RE_CAPTURE_NAME</h3>
<p>A string representation of a regular expression that matches the name of a named capture buffer.</p> <h3>REGEXP_REF</h3>
<p>This is the result of &quot;ref qr{}&quot;.</p> <h3>SCALAR_REF</h3>
<p>This is the result of &quot;ref \0&quot;.</p> <h3>STRUCTURE_UNKNOWN</h3>
<p>The name of the class that represents an unknown structure. That is, PPIx::Regexp::Structure::Unknown.</p> <h3>SUFFICIENT_UTF8_SUPPORT_FOR_WEIRD_DELIMITERS</h3>
<p>A Boolean which is true if the running version of Perl has UTF-8 support sufficient for our purposes.</p>
<p>Currently that means 5.8.3 or greater, with the specific requirements being &quot;use open qw{ :std :encoding(utf-8) }&quot;, &quot;/\p{Mark}/&quot;, and the ability to parse things like &quot;qr \N{U+FFFF}foo\N{U+FFFF}&quot;.</p> <h3>TOKEN_LITERAL</h3>
<p>The name of the class that represents a literal token. That is, PPIx::Regexp::Token::Literal.</p> <h3>TOKEN_UNKNOWN</h3>
<p>The name of the class that represents the unknown token. That is, PPIx::Regexp::Token::Unknown.</p> <h3>TRUE</h3>
<p>A true value. The author makes no commitment what the exact value is, only that Boolean operations will see it as true.</p> <h3>VARIABLE_LENGTH_LOOK_BEHIND_INTRODUCED</h3>
<p>The version in which variable-length look-behinds were introduced. Currently this is '5.029009', and implies the limited lookbehind introduced at or about that version.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
