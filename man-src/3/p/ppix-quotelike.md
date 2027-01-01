---
title: "PPIx::QuoteLike(3)"
name: "ppix-quotelike"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike/"
description: "PPIx::QuoteLike – Parse Perl string literals and string-literal-like things."
---

<p>PPIx::QuoteLike – Parse Perl string literals and string-literal-like things.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::QuoteLike;
 my $str = PPIx::QuoteLike-&gt;new( q&lt;"fu$bar"&gt; );
 say $str-&gt;interpolates() ?
    'interpolates' :
    'does not interpolate';</code></pre><h2>DESCRIPTION</h2>
<p>This Perl class parses Perl string literals and things that are reasonably like string literals. Its real reason for being is to find interpolated variables for Perl::Critic policies and similar code.</p>
<p>The parse is fairly straightforward, and a little poking around with <i>eg/pqldump</i> should show how it normally goes.</p>
<p>But there is at least one quote-like thing that probably needs some explanation.</p> <h3>Indented Here Documents</h3>
<p>These were introduced in Perl 5.25.7 (November 2016) but not recognized by this module until its version 0.015 (February 2021). The indentation is parsed as PPIx::QuoteLike::Token::Whitespace objects, provided it is at least one character wide, otherwise it is not represented in the parse. That is to say,</p>

<pre> &lt;&lt;~EOD
     How doth the little crocodile
     Improve his shining tail
     EOD
</pre>
<p>will have the three indentations represented by whitespace objects and each line of the literal represented by its own string object, but</p>

<pre> &lt;&lt;~EOD
 How doth the little crocodile
 Improve his shining tail
 EOD
</pre>
<p>will parse the same as the non-indented version, except for the addition of the token representing the '~'.</p>
<p>PPI is ahead of this module, and recognized indented here documents as of its version 1.246 (May 2019). Unfortunately, as of version 1.270 the indent gets lost in the parse, so a &quot;PPIx::QuoteLike&quot; object initialized from such a PPI::Token::HereDoc will be seen as having an indentation of '' regardless of the actual indentation in the source. I believe this restriction will go away when &lt;https://github.com/Perl-Critic/PPI/issues/251&gt; is resolved.</p> <h2>DEPRECATION NOTICE</h2>
<p>The &quot;postderef&quot; argument to <b>new()</b> is being put through a deprecation cycle and retracted. After the retraction, postfix dereferences will always be recognized.</p>
<p>Starting with version 0.012_01, the first use of this argument warned. With version 0.016_01, all uses warn. With version 0.017_01 all uses are fatal. With 0.0.021_01, all mention of this argument is removed, except of course for this notice.</p> <h2>INHERITANCE</h2>
<p>&quot;PPIx::QuoteLike&quot; is not descended from any other class.</p>
<p>&quot;PPIx::QuoteLike&quot; has no descendants.</p> <h2>METHODS</h2>
<p>This class supports the following public methods:</p> <h3>new</h3>
<pre> my $str = PPIx::QuoteLike-&gt;new( $source, %arg );
</pre>
<p>This static method parses the argument, and returns a new object containing the parse. The $source argument can be either a scalar or an appropriate PPI::Element object.</p>
<p>If the $source argument is a scalar, it is presumed to represent a quote-like literal of some sort, provided it begins like one. Otherwise this method will return nothing. The scalar representation of a here document is a multi-line string whose first line consists of the leading &quot; &lt;&lt; &quot; and the start delimiter, and whose subsequent lines consist of the content of the here document and the end delimiter. Indented here documents were not supported by this class until version 0.015.</p>
<p>&quot;PPI&quot; classes that can be handled are PPI::Token::Quote, PPI::Token::QuoteLike::Backtick, PPI::Token::QuoteLike::Command, PPI::Token::QuoteLike::Readline, and PPI::Token::HereDoc. Any other object will cause new() to return nothing.</p>
<p>Additional optional arguments can be passed as name/value pairs. Supported arguments are:</p>
<dl> 
<dt>encoding</dt> 
<dd>This is the encoding of the $source. If this is specified as something other than &quot;undef&quot;, the $source will be decoded before processing. <p>If the $source is a &quot;PPI::Element&quot;, this encoding is used only if the document that contains the element has neither a byte order mark nor 'use utf8'.</p> </dd> 
<dt>index_locations</dt> 
<dd>This Boolean argument determines whether the locations of the tokens should be computed. It defaults to true if the $source argument is a PPI::Element or if the &quot;location&quot; argument was provided, and false otherwise.</dd> 
<dt>location</dt> 
<dd>This argument is a reference to an array compatible with that returned by the PPI::Element <b>location()</b> method. It defaults to the location of the $source argument if that was a PPI::Element, otherwise no locations will be available.</dd> 
<dt>trace</dt> 
<dd>This Boolean argument causes a trace of the parse to be written to standard out. Setting this to a true value is unsupported in the sense that the author makes no representation as to what will happen if you do it, and reserves the right to make changes to the functionality, or retract it completely, without notice.</dd>
</dl>
<p>All other arguments are unsupported and reserved to the author.</p> <h3>child</h3>
<pre> my $kid = $str-&gt;child( 0 );
</pre>
<p>This method returns the child element whose index is given as the argument. Children do not include the <b>type()</b>, or the <b>start()</b> or <b>finish()</b> delimiters. Negative indices are valid, and given the usual Perl interpretation.</p> <h3>children</h3>
<pre> my @kids = $str-&gt;children();
</pre>
<p>This method returns all child elements. Children do not include the <b>type()</b>, or the <b>start()</b> or <b>finish()</b> delimiters.</p> <h3>column_number</h3>
<p>This method returns the column number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>content</h3>
<pre> say $str-&gt;content();
</pre>
<p>This method returns the content of the object. If the original argument was a valid Perl string, this should be the same as the originally-parsed string.</p> <h3>delimiters</h3>
<pre> say $str-&gt;delimiters();
</pre>
<p>This method returns the delimiters of the object, as a string. This will be two characters unless the argument to <b>new()</b> was a here document, missing its end delimiter, or an invalid string. In the latter case the return might be anything.</p> <h3>elements</h3>
<pre> my @elem = $str-&gt;elements();
</pre>
<p>This method returns all elements of the object. This includes <b>type()</b>, <b>start()</b>, <b>children()</b>, and <b>finish()</b>, in that order.</p> <h3>failures</h3>
<pre> say $str-&gt;failures();
</pre>
<p>This method returns the number of parse failures found. These are instances where the parser could not figure out what was going on, and should be the same as the number of PPIx::QuoteLike::Token::Unknown objects returned by <b>elements()</b>.</p> <h3>find</h3>
<pre> for ( @{[ $str-&gt;find( $criteria ) || [] } ) {
     ...
 }
</pre>
<p>This method finds and returns a reference to an array of all elements that meet the given criteria. If nothing is found, a false value is returned.</p>
<p>The $criteria can be either the name of a PPIx::QuoteLike::Token class, or a code reference. In the latter case, the code is called for each element in <b>elements()</b>, with the element as the only argument. The element is included in the output if the code returns a true value.</p> <h3>finish</h3>
<pre> say map { $_-&gt;content() } $str-&gt;finish();
</pre>
<p>This method returns the finishing elements of the parse. It is actually an array, with the first element being a PPIx::QuoteLike::Token::Delimiter. If the parse is of a here document there will be a second element, which will be a PPIx::QuoteLike::Token::Whitespace containing the trailing new line character.</p>
<p>If called in list context you get the whole array. If called in scalar context you get the element whose index is given in the argument, or element zero if no argument is specified.</p> <h3>handles</h3>
<pre> say PPIx::QuoteLike-&gt;handles( $string ) ?
     &quot;We can handle $string&quot; :
     &quot;We can not handle $string&quot;;
</pre>
<p>This convenience static method returns a true value if this package can be expected to handle the content of $string (be it scalar or object), and a false value otherwise.</p> <h3>indentation</h3>
<p>This method returns the indentation string if the object represents an indented here document, or &quot;undef&quot; if it represents anything else, including an unindented here document.</p>
<p><b>Note</b> that if indented syntax is used but the here document is not in fact indented, this will return '', which evaluates to false.</p> <h3>interpolates</h3>
<pre> say $str-&gt;interpolates() ?
     'The string interpolates' :
     'The string does not interpolate';
</pre>
<p>This method returns a true value if the parsed string interpolates, and a false value if it does not. This does <b>not</b> indicate whether any interpolation actually takes place, only whether the string is double-quotish or single-quotish.</p> <h3>line_number</h3>
<p>This method returns the line number of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>location</h3>
<p>This method returns a reference to an array describing the position of the string, or &quot;undef&quot; if the location is unavailable.</p>
<p>The array is compatible with the corresponding PPI::Element method.</p> <h3>logical_filename</h3>
<p>This method returns the logical file name (taking &quot;#line&quot; directives into account) of the file containing first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>logical_line_number</h3>
<p>This method returns the logical line number (taking &quot;#line&quot; directives into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h3>parent</h3>
<p>This method returns nothing, since the invocant is only used at the top of the object hierarchy.</p> <h3>perl_version_introduced</h3>
<p>This method returns the maximum value of &quot;perl_version_introduced&quot; returned by any of its elements. In other words, it returns the minimum version of Perl under which this quote-like object is valid. If there are no elements, 5.000 is returned, since that is the minimum value of Perl supported by this package.</p> <h3>perl_version_removed</h3>
<p>This method returns the minimum defined value of &quot;perl_version_removed&quot; returned by any of the quote-like object's elements. In other words, it returns the lowest version of Perl in which this object is &quot;not&quot; valid. If there are no elements, or if no element has a defined &quot;perl_version_removed&quot;, &quot;undef&quot; is returned.</p> <h3>schild</h3>
<pre> my $skid = $str-&gt;schild( 0 );
</pre>
<p>This method returns the significant child elements whose index is given by the argument. Negative indices are interpreted in the usual way.</p> <h3>schildren</h3>
<pre> my @skids = $str-&gt;schildren();
</pre>
<p>This method returns the significant children.</p> <h3>source</h3>
<pre> my $source = $str-&gt;source();
</pre>
<p>This method returns the $source argument to <b>new()</b>, whatever it was.</p> <h3>start</h3>
<pre> say map { $_-&gt;content() } $str-&gt;start();
</pre>
<p>This method returns the starting elements of the parse. It is actually an array, with the first element being a PPIx::QuoteLike::Token::Delimiter. If the parse is of a here document there will be a second element, which will be a PPIx::QuoteLike::Token::Whitespace containing the trailing new line character.</p>
<p>If called in list context you get the whole array. If called in scalar context you get the element whose index is given in the argument, or element zero if no argument is specified.</p> <h3>statement</h3>
<p>This method returns the PPI::Statement that contains this string, or nothing if the statement can not be determined.</p>
<p>In general this method will return something only under the following conditions:</p>
<ul> <li>The string is contained in a PPIx::QuoteLike object;</li> <li>That object was initialized from a PPI::Element;</li> <li>The PPI::Element is contained in a statement.</li>
</ul> <h3>top</h3>
<p>This method returns the top of the hierarchy -- in this case, the invocant.</p> <h3>type</h3>
<pre> my $type = $str-&gt;type();
</pre>
<p>This method returns the type object. This will be a PPIx::QuoteLike::Token::Structure if the parse was successful; otherwise it might be &quot;undef&quot;. Its contents will be everything up to the start delimiter, and will typically be 'q', 'qq', 'qx',  '&lt;&lt;'  (for here documents), or '' (for quoted strings).</p>
<p>The type data are actually an array. If the second element is present it will be the white space (if any) separating the actual type from the value. If called in list context you get the whole array. If called in scalar context you get the element whose index is given in the argument, or element zero if no argument is specified.</p> <h3>variables</h3>
<pre> say &quot;Interpolates $_&quot; for $str-&gt;variables();
</pre>
<p><b>NOTE</b> that this method is discouraged, and may well be deprecated and removed. I have two problems with it. The first is that it returns variable names rather than PPI::Element objects, leaving you no idea how the variables are used. The second is that it does not properly handle things like &quot;${^CAPTURE[0]}&quot;, and it seems infeasible to make it do so. It was originally written for the benefit of Perl::Critic::Policy::Variables::ProhibitUnusedVarsStricter, but has proven inadequate to that policy's needs.</p>
<p>This convenience method returns all interpolated variables. Each is returned only once, and they are returned in no particular order. If the object does not represent a string that interpolates, nothing is returned.</p> <h3>visual_column_number</h3>
<p>This method returns the visual column number (taking tabs into account) of the first character in the element, or &quot;undef&quot; if that can not be determined.</p> <h2>RESTRICTIONS</h2>
<p>By the nature of this module, it is never going to get everything right. Many of the known problem areas involve interpolations one way or another.</p> <h3>Changes in Syntax</h3>
<p>Sometimes the introduction of new syntax changes the way a string is parsed. For example, the &quot;\F&quot; (fold case) case control was introduced in Perl 5.15.8. But it did not represent a syntax error prior to that version of Perl, it was simply parsed as &quot;F&quot;. So</p>

<pre> $ perl -le 'print &quot;Foo\FBar&quot;'
</pre>
<p>prints &quot;FooFBar&quot; under Perl 5.14.4, but &quot;Foobar&quot; under 5.16.0. &quot;PPIx::QuoteLike&quot; generally assumes the more modern parse in cases like this.</p> <h3>Static Parsing</h3>
<p>It is well known that Perl can not be statically parsed. That is, you can not completely parse a piece of Perl code without executing that same code.</p>
<p>Nevertheless, this class is trying to statically parse quote-like things. I do not have any examples of where the parse of a quote-like thing would change based on what is interpolated, but neither can I rule it out. <i>Caveat user</i>.</p> <h3>PPI Restrictions</h3>
<p>As of version 0.015 of this module, the only known instance of this is the handling of indented here documents, as discussed above under Indented Here Documents.</p> <h3>Non-Standard Syntax</h3>
<p>There are modules out there that alter the syntax of Perl. If the syntax of a quote-like string is altered, this module has no way to understand that it has been altered, much less to adapt to the alteration. The following modules are known to cause problems:</p>
<p>Acme::PerlML, which renders Perl as XML.</p>
<p>&quot;Data::PostfixDeref&quot;, which causes Perl to interpret suffixed empty brackets as dereferencing the thing they suffix. This module by Ben Morrow (&quot;BMORROW&quot;) appears to have been retracted.</p>
<p>Filter::Trigraph, which recognizes ANSI C trigraphs, allowing Perl to be written in the ISO 646 character set.</p>
<p>Perl6::Pugs. Enough said.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
