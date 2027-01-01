---
title: "PPIx::Regexp(3)"
name: "ppix-regexp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp/"
description: "PPIx::Regexp – Represent a regular expression of some sort"
---

<p>PPIx::Regexp – Represent a regular expression of some sort</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp;
 use PPIx::Regexp::Dumper;
 my $re = PPIx::Regexp-&gt;new( 'qr{foo}smx' );
 PPIx::Regexp::Dumper-&gt;new( $re )
     -&gt;print();</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The &quot;postderef&quot; argument to <b>new()</b> is retracted, and postfix dereferences are always be recognized.</p>
<p>Starting with version 0.074_01, the first use of this argument warned. With version 0.079_01, all uses warned. With version 0.080_01, all uses became fatal. With version 0.084_01, all mention of this argument was removed, except for this notice.</p> <h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp&quot; is a PPIx::Regexp::Node.</p>
<p>&quot;PPIx::Regexp&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>The purpose of the <i>PPIx-Regexp</i> package is to parse regular expressions in a manner similar to the way the PPI package parses Perl. This class forms the root of the parse tree, playing a role similar to PPI::Document.</p>
<p>This package shares with PPI the property of being round-trip safe. That is,</p>

<pre> my $expr = 's/ ( \d+ ) ( \D+ ) /$2$1/smxg';
 my $re = PPIx::Regexp-&gt;new( $expr );
 print $re-&gt;content() eq $expr ? &quot;yes\n&quot; : &quot;no\n&quot;
</pre>
<p>should print 'yes' for any valid regular expression.</p>
<p>Navigation is similar to that provided by PPI. That is to say, things like &quot;children&quot;, &quot;find_first&quot;, &quot;snext_sibling&quot; and so on all work pretty much the same way as in PPI.</p>
<p>The class hierarchy is also similar to PPI. Except for some utility classes (the dumper, the lexer, and the tokenizer) all classes are descended from PPIx::Regexp::Element, which provides basic navigation. Tokens are descended from PPIx::Regexp::Token, which provides content. All containers are descended from PPIx::Regexp::Node, which provides for children, and all structure elements are descended from PPIx::Regexp::Structure, which provides beginning and ending delimiters, and a type.</p>
<p>There are two features of PPI that this package does not provide - mutability and operator overloading. There are no plans for serious mutability, though something like PPI's &quot;prune&quot; functionality might be considered. Similarly there are no plans for operator overloading, which appears to the author to represent a performance hit for little tangible gain.</p> <h2>NOTICE</h2>
<p>The author will attempt to preserve the documented interface, but if the interface needs to change to correct some egregiously bad design or implementation decision, then it will change. Any incompatible changes will go through a deprecation cycle.</p>
<p>The goal of this package is to parse well-formed regular expressions correctly. A secondary goal is not to blow up on ill-formed regular expressions. The correct identification and characterization of ill-formed regular expressions is <b>not</b> a goal of this package, nor is the consistent parsing of ill-formed regular expressions from release to release.</p>
<p>This policy attempts to track features in development releases as well as public releases. However, features added in a development release and then removed before the next production release <b>will not</b> be tracked, and any functionality relating to such features <b>will be removed</b>. The issue here is the potential re-use (with different semantics) of syntax that did not make it into the production release.</p>
<p>From time to time the Perl regular expression engine changes in ways that change the parse of a given regular expression. When these changes occur, &quot;PPIx::Regexp&quot; will be changed to produce the more modern parse. Known examples of this include:</p>
<dl> 
<dt>$( no longer interpolates as of Perl 5.005, per &quot;perl5005delta&quot;.</dt> 
<dd>Newer Perls seem to parse this as &quot;qr{$}&quot; (i.e. an end-of-string or newline assertion) followed by an open parenthesis, and that is what &quot;PPIx::Regexp&quot; does.</dd> 
<dt>$) and $| also seem to parse as the &quot;$&quot; assertion</dt> 
<dd>followed by the relevant meta-character, though I have no documentation reference for this.</dd> 
<dt>&quot;@+&quot; and &quot;@-&quot; no longer interpolate as of Perl 5.9.4</dt> 
<dd>per &quot;perl594delta&quot;. Subsequent Perls treat &quot;@+&quot; as a quantified literal and &quot;@-&quot; as two literals, and that is what &quot;PPIx::Regexp&quot; does. Note that subscripted references to these arrays <b>do</b> interpolate, and are so parsed by &quot;PPIx::Regexp&quot;.</dd> 
<dt>Only space and horizontal tab are whitespace as of Perl 5.23.4</dt> 
<dd>when inside a bracketed character class inside an extended bracketed character class, per &quot;perl5234delta&quot;. Formerly any white space character parsed as whitespace. This change in &quot;PPIx::Regexp&quot; will be reverted if the change in Perl does not make it into Perl 5.24.0.</dd> 
<dt>Unescaped literal left curly brackets</dt> 
<dd>These are being removed in positions where quantifiers are legal, so that they can be used for new functionality. Some of them are gone in 5.25.1, others will be removed in a future version of Perl. In situations where they have been removed, <b>perl_version_removed()</b> will return the version in which they were removed. When the new functionality appears, the parse produced by this software will reflect the new functionality. <p><b>NOTE</b> that the situation with a literal left curly after a literal character is complicated. It was made an error in Perl 5.25.1, and remained so through all 5.26 releases, but became a warning again in 5.27.1 due to its use in GNU Autoconf. Whether it will ever become illegal again is not clear to me based on the contents of <i>perl5271delta</i>. At the moment <b>perl_version_removed()</b> returns &quot;undef&quot;, but obviously that is not the whole story, and methods <b>accepts_perl()</b> and <b>requirements_for_perl()</b> were introduced to deal with this complication.</p> </dd> 
<dt>&quot;\o{...}&quot;</dt> 
<dd>is parsed as the octal equivalent of &quot;\x{...}&quot;. This is its meaning as of perl 5.13.2. Before 5.13.2 it was simply literal 'o' and so on.</dd> 
<dt>&quot;x{,3}&quot;</dt> 
<dd>(with first count omitted) is allowed as a quantifier as of Perl 5.33.6. The previous parse made this all literals.</dd> 
<dt>&quot;x{ 0 , 3 }&quot;</dt> 
<dd>(with spaces inside but adjacent to curly brackets, or around the comma if any) is allowed as a quantifier as of Perl 5.33.6. The previous parse made this all literals.</dd>
</dl>
<p>There are very probably other examples of this. When they come to light they will be documented as producing the modern parse, and the code modified to produce this parse if necessary.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>new</h3>
<pre> my $re = PPIx::Regexp-&gt;new('/foo/');
</pre>
<p>This method instantiates a &quot;PPIx::Regexp&quot; object from a string, a PPI::Token::QuoteLike::Regexp, a PPI::Token::Regexp::Match, or a PPI::Token::Regexp::Substitute. Honestly, any PPI::Element will work, but only the three Regexp classes mentioned previously are likely to do anything useful.</p>
<p>Whatever form the argument takes, it is assumed to consist entirely of a valid match, substitution, or &quot;qr&lt;&gt;&quot; string.</p>
<p>Optionally you can pass one or more name/value pairs after the regular expression. The possible options are:</p>
<dl> 
<dt>default_modifiers array_reference</dt> 
<dd>This option specifies a reference to an array of default modifiers to apply to the regular expression being parsed. Each modifier is specified as a string. Any actual modifiers found supersede the defaults. <p>When applying the defaults, '?' and '/' are completely ignored, and '^' is ignored unless it occurs at the beginning of the modifier. The first dash ('-') causes subsequent modifiers to be negated.</p> <p>So, for example, if you wish to produce a &quot;PPIx::Regexp&quot; object representing the regular expression in</p>  <pre> use re '/smx';
 {
    no re '/x';
    m/ foo /;
 }
    </pre> <p>you would (after some help from PPI in finding the relevant statements), do something like</p>  <pre> my $re = PPIx::Regexp-&gt;new( 'm/ foo /',
     default_modifiers =&gt; [ '/smx', '-/x' ] );
    </pre> </dd> 
<dt>encoding name</dt> 
<dd>This option specifies the encoding of the regular expression. This is passed to the tokenizer, which will &quot;decode&quot; the regular expression string before it tokenizes it. For example:  <pre> my $re = PPIx::Regexp-&gt;new( '/foo/',
     encoding =&gt; 'iso-8859-1',
 );
    </pre> </dd> 
<dt>index_locations Boolean</dt> 
<dd>This Boolean option specifies whether the locations of the elements in the regular expression should be indexed. <p>If unspecified or specified as &quot;undef&quot; a default value is used. This default is true if the argument is a PPI::Element or the &quot;location&quot; option was specified. Otherwise the default is false.</p> </dd> 
<dt>location array_reference</dt> 
<dd>This option specifies the location of the new object in the document from which it was created. It is a reference to a five-element array compatible with that returned by the location() method of PPI::Element. <p>If not specified, the location of the original string is used if it was specified as a PPI::Element.</p> <p>If no location can be determined, the various location() methods will return &quot;undef&quot;.</p> </dd> 
<dt>postderef Boolean</dt> 
<dd><b>THIS ARGUMENT IS DEPRECATED</b>. See DEPRECATION NOTICE above for the details. <p>This option is passed on to the tokenizer, where it specifies whether postfix dereferences are recognized in interpolations and code. This experimental feature was introduced in Perl 5.19.5.</p> <p>As of version 0.074_01, the default is true. Through release 0.074, the default was the value of $PPIx::Regexp::Tokenizer::DEFAULT_POSTDEREF, which was true. When originally introduced this was false, but was documented as becoming true when and if postfix dereferencing became mainstream. The intent to mainstream was announced with Perl 5.23.1, and became official (so to speak) with Perl 5.24.0, so the default became true with PPIx::Regexp 0.049_01.</p> <p>Note that if PPI starts unconditionally recognizing postfix dereferences, this argument will immediately become ignored, and will be put through a deprecation cycle and removed.</p> </dd> 
<dt>strict Boolean</dt> 
<dd>This option is passed on to the tokenizer and lexer, where it specifies whether the parse should assume &quot;use re 'strict'&quot; is in effect. <p>The 'strict' pragma was introduced in Perl 5.22, and its documentation says that it is experimental, and that there is no commitment to backward compatibility. The same applies to the parse produced when this option is asserted. Also, the usual caveat applies: if &quot;use re 'strict'&quot; ends up being retracted, this option and all related functionality will be also.</p> <p>Given the nature of &quot;use re 'strict'&quot;, you should expect that if you assert this option, regular expressions that previously parsed without error might no longer do so. If an element ends up being declared an error because this option is set, its perl_version_introduced() will be the Perl version at which &quot;use re 'strict'&quot; started rejecting these elements.</p> <p>The default is false.</p> </dd> 
<dt>trace number</dt> 
<dd>If greater than zero, this option causes trace output from the parse. The author reserves the right to change or eliminate this without notice.</dd>
</dl>
<p>Passing optional input other than the above is not an error, but neither is it supported.</p> <h3>new_from_cache</h3>
<p>This static method wraps &quot;new&quot; in a caching mechanism. Only one object will be generated for a given PPI::Element, no matter how many times this method is called. Calls after the first for a given PPI::Element simply return the same &quot;PPIx::Regexp&quot; object.</p>
<p>When the &quot;PPIx::Regexp&quot; object is returned from cache, the values of the optional arguments are ignored.</p>
<p>Calls to this method with the regular expression in a string rather than a PPI::Element will not be cached.</p>
<p><b>Caveat:</b> This method is provided for code like Perl::Critic which might instantiate the same object multiple times. The cache will persist until &quot;flush_cache&quot; is called.</p> <h3>flush_cache</h3>
<pre> $re-&gt;flush_cache();            # Remove $re from cache
 PPIx::Regexp-&gt;flush_cache();   # Empty the cache
</pre>
<p>This method flushes the cache used by &quot;new_from_cache&quot;. If called as a static method with no arguments, the entire cache is emptied. Otherwise any objects specified are removed from the cache.</p> <h3>capture_names</h3>
<pre> foreach my $name ( $re-&gt;capture_names() ) {
     print &quot;Capture name '$name'\n&quot;;
 }
</pre>
<p>This convenience method returns the capture names found in the regular expression.</p>
<p>This method is equivalent to</p>

<pre> $self-&gt;regular_expression()-&gt;capture_names();
</pre>
<p>except that if &quot;$self-&gt;regular_expression()&quot; returns &quot;undef&quot; (meaning that something went terribly wrong with the parse) this method will simply return.</p> <h3>delimiters</h3>
<pre> print join(&quot;\t&quot;, PPIx::Regexp-&gt;new('s/foo/bar/')-&gt;delimiters());
 # prints '//      //'
</pre>
<p>When called in list context, this method returns either one or two strings, depending on whether the parsed expression has a replacement string. In the case of non-bracketed substitutions, the start delimiter of the replacement string is considered to be the same as its finish delimiter, as illustrated by the above example.</p>
<p>When called in scalar context, you get the delimiters of the regular expression; that is, element 0 of the array that is returned in list context.</p>
<p>Optionally, you can pass an index value and the corresponding delimiters will be returned; index 0 represents the regular expression's delimiters, and index 1 represents the replacement string's delimiters, which may be undef. For example,</p>

<pre> print PPIx::Regexp-&gt;new('s{foo}&lt;bar&gt;')-&gt;delimiters(1);
 # prints '&lt;&gt;'
</pre>
<p>If the object was not initialized with a valid regexp of some sort, the results of this method are undefined.</p> <h3>errstr</h3>
<p>This static method returns the error string from the most recent attempt to instantiate a &quot;PPIx::Regexp&quot;. It will be &quot;undef&quot; if the most recent attempt succeeded.</p> <h3>extract_regexps</h3>
<pre> my $doc = PPI::Document-&gt;new( $path );
 $doc-&gt;index_locations();
 my @res = PPIx::Regexp-&gt;extract_regexps( $doc )
</pre>
<p>This convenience (well, sort-of) static method takes as its argument a PPI::Document object and returns &quot;PPIx::Regexp&quot; objects corresponding to all regular expressions found in it, in the order in which they occur in the document. You will need to keep a reference to the original PPI::Document object if you wish to be able to recover the original PPI::Element objects via the PPIx::Regexp <b>source()</b> method.</p> <h3>failures</h3>
<pre> print &quot;There were &quot;, $re-&gt;failures(), &quot; parse failures\n&quot;;
</pre>
<p>This method returns the number of parse failures. This is a count of the number of unknown tokens plus the number of unterminated structures plus the number of unmatched right brackets of any sort.</p> <h3>max_capture_number</h3>
<pre> print &quot;Highest used capture number &quot;,
     $re-&gt;max_capture_number(), &quot;\n&quot;;
</pre>
<p>This convenience method returns the highest capture number used by the regular expression. If there are no captures, the return will be 0.</p>
<p>This method is equivalent to</p>

<pre> $self-&gt;regular_expression()-&gt;max_capture_number();
</pre>
<p>except that if &quot;$self-&gt;regular_expression()&quot; returns &quot;undef&quot; (meaning that something went terribly wrong with the parse) this method will too.</p> <h3>modifier</h3>
<pre> my $re = PPIx::Regexp-&gt;new( 's/(foo)/${1}bar/smx' );
 print $re-&gt;modifier()-&gt;content(), &quot;\n&quot;;
 # prints 'smx'.
</pre>
<p>This method retrieves the modifier of the object. This comes from the end of the initializing string or object and will be a PPIx::Regexp::Token::Modifier.</p>
<p><b>Note</b> that this object represents the actual modifiers present on the regexp, and does not take into account any that may have been applied by default (i.e. via the &quot;default_modifiers&quot; argument to new()). For something that takes account of default modifiers, see <b>modifier_asserted()</b>, below.</p>
<p>In the event of a parse failure, there may not be a modifier present, in which case nothing is returned.</p> <h3>modifier_asserted</h3>
<pre> my $re = PPIx::Regexp-&gt;new( '/ . /',
     default_modifiers =&gt; [ 'smx' ] );
 print $re-&gt;modifier_asserted( 'x' ) ? &quot;yes\n&quot; : &quot;no\n&quot;;
 # prints 'yes'.
</pre>
<p>This method returns true if the given modifier is asserted for the regexp, whether explicitly or by the modifiers passed in the &quot;default_modifiers&quot; argument.</p>
<p>Starting with version 0.036_01, if the argument is a single-character modifier followed by an asterisk (intended as a wild card character), the return is the number of times that modifier appears. In this case an exception will be thrown if you specify a multi-character modifier (e.g. 'ee*'), or if you specify one of the match semantics modifiers (e.g. 'a*').</p> <h3>regular_expression</h3>
<pre> my $re = PPIx::Regexp-&gt;new( 's/(foo)/${1}bar/smx' );
 print $re-&gt;regular_expression()-&gt;content(), &quot;\n&quot;;
 # prints '/(foo)/'.
</pre>
<p>This method returns that portion of the object which actually represents a regular expression.</p> <h3>replacement</h3>
<pre> my $re = PPIx::Regexp-&gt;new( 's/(foo)/${1}bar/smx' );
 print $re-&gt;replacement()-&gt;content(), &quot;\n&quot;;
 # prints '${1}bar/'.
</pre>
<p>This method returns that portion of the object which represents the replacement string. This will be &quot;undef&quot; unless the regular expression actually has a replacement string. Delimiters will be included, but there will be no beginning delimiter unless the regular expression was bracketed.</p> <h3>source</h3>
<pre> my $source = $re-&gt;source();
</pre>
<p>This method returns the object or string that was used to instantiate the object.</p> <h3>type</h3>
<pre> my $re = PPIx::Regexp-&gt;new( 's/(foo)/${1}bar/smx' );
 print $re-&gt;type()-&gt;content(), &quot;\n&quot;;
 # prints 's'.
</pre>
<p>This method retrieves the type of the object. This comes from the beginning of the initializing string or object, and will be a PPIx::Regexp::Token::Structure whose &quot;content&quot; is one of 's', 'm', 'qr', or ''.</p> <h2>RESTRICTIONS</h2>
<p>By the nature of this module, it is never going to get everything right. Many of the known problem areas involve interpolations one way or another.</p> <h3>Ambiguous Syntax</h3>
<p>Perl's regular expressions contain cases where the syntax is ambiguous. A particularly egregious example is an interpolation followed by square or curly brackets, for example $foo[...]. There is nothing in the syntax to say whether the programmer wanted to interpolate an element of array @foo, or whether he wanted to interpolate scalar $foo, and then follow that interpolation by a character class.</p>
<p>The <i>perlop</i> documentation notes that in this case what Perl does is to guess. That is, it employs various heuristics on the code to try to figure out what the programmer wanted. These heuristics are documented as being undocumented (!) and subject to change without notice. As an example of the problems even <i>perl</i> faces in parsing Perl, see &lt;https://github.com/perl/perl5/issues/16478&gt;.</p>
<p>Given this situation, this module's chances of duplicating every Perl version's interpretation of every regular expression are pretty much nil. What it does now is to assume that square brackets containing <b>only</b> an integer or an interpolation represent a subscript; otherwise they represent a character class. Similarly, curly brackets containing <b>only</b> a bareword or an interpolation are a subscript; otherwise they represent a quantifier.</p> <h3>Changes in Syntax</h3>
<p>Sometimes the introduction of new syntax changes the way a regular expression is parsed. For example, the &quot;\v&quot; character class was introduced in Perl 5.9.5. But it did not represent a syntax error prior to that version of Perl, it was simply parsed as &quot;v&quot;. So</p>

<pre> $ perl -le 'print &quot;v&quot; =~ m/\v/ ? &quot;yes&quot; : &quot;no&quot;'
</pre>
<p>prints &quot;yes&quot; under Perl 5.8.9, but &quot;no&quot; under 5.10.0. &quot;PPIx::Regexp&quot; generally assumes the more modern parse in cases like this.</p> <h3>Equivocation</h3>
<p>Very occasionally, a construction will be removed and then added back -- and then, conceivably, removed again. In this case, the plan is for <b>perl_version_introduced()</b> to return the earliest version in which the construction appeared, and <b>perl_version_removed()</b> to return the version after the last version in which it appeared (whether production or development), or &quot;undef&quot; if it is in the highest-numbered Perl.</p>
<p>The constructions involved in this are:</p>
<p><i>Un-escaped literal left curly after literal</i></p>
<p>That is, something like &quot;qr&lt;x{&gt;&quot;.</p>
<p>This was made an error in 5.25.1, and it was an error in 5.26.0. But it became a warning again in 5.27.1. The <i>perl5271delta</i> says it was re-instated because the changes broke GNU Autoconf, and the warning message says it will be removed in Perl 5.30.</p>
<p>Accordingly, <b>perl_version_introduced()</b> returns 5.0. At the moment <b>perl_version_removed()</b> returns '5.025001'. But if it is present with or without warning in 5.28, <b>perl_version_removed()</b> will become &quot;undef&quot;. If you need finer resolution than this, see PPIx::Regexp::Element methods l&lt;<b>accepts_perl()</b>|PPIx::Regexp::Element/accepts_perl&gt; and l&lt;<b>requirements_for_perl()</b>|PPIx::Regexp::Element/requirements_for_perl&gt;</p> <h3>Static Parsing</h3>
<p>It is well known that Perl can not be statically parsed. That is, you can not completely parse a piece of Perl code without executing that same code.</p>
<p>Nevertheless, this class is trying to statically parse regular expressions. The main problem with this is that there is no way to know what is being interpolated into the regular expression by an interpolated variable. This is a problem because the interpolated value can change the interpretation of adjacent elements.</p>
<p>This module deals with this by making assumptions about what is in an interpolated variable. These assumptions will not be enumerated here, but in general the principal is to assume the interpolated value does not change the interpretation of the regular expression. For example,</p>

<pre> my $foo = 'a-z]';
 my $re = qr{[$foo};
</pre>
<p>is fine with the Perl interpreter, but will confuse the dickens out of this module. Similarly and more usefully, something like</p>

<pre> my $mods = 'i';
 my $re = qr{(?$mods:foo)};
</pre>
<p>or maybe</p>

<pre> my $mods = 'i';
 my $re = qr{(?$mods)$foo};
</pre>
<p>probably sets a modifier of some sort, and that is how this module interprets it. If the interpolation is <b>not</b> about modifiers, this module will get it wrong. Another such semi-benign example is</p>

<pre> my $foo = $] &gt;= 5.010 ? '?&lt;foo&gt;' : '';
 my $re = qr{($foo\w+)};
</pre>
<p>which will parse, but this module will never realize that it might be looking at a named capture.</p> <h3>Non-Standard Syntax</h3>
<p>There are modules out there that alter the syntax of Perl. If the syntax of a regular expression is altered, this module has no way to understand that it has been altered, much less to adapt to the alteration. The following modules are known to cause problems:</p>
<p>Acme::PerlML, which renders Perl as XML.</p>
<p>&quot;Data::PostfixDeref&quot;, which causes Perl to interpret suffixed empty brackets as dereferencing the thing they suffix. This module by Ben Morrow (&quot;BMORROW&quot;) appears to have been retracted.</p>
<p>Filter::Trigraph, which recognizes ANSI C trigraphs, allowing Perl to be written in the ISO 646 character set.</p>
<p>Perl6::Pugs. Enough said.</p>
<p>Perl6::Rules, which back-ports some of the Perl 6 regular expression syntax to Perl 5.</p>
<p>Regexp::Extended, which extends regular expressions in various ways, some of which seem to conflict with Perl 5.010.</p> <h2>SEE ALSO</h2>
<p>Regexp::Parsertron, which uses Marpa::R2 to parse the regexp, and Tree for navigation. Unlike &quot;PPIx::Regexp|PPIx::Regexp&quot;, Regexp::Parsertron supports modification of the parse tree.</p>
<p>Regexp::Parser, which parses a bare regular expression (without enclosing &quot;qr{}&quot;, &quot;m//&quot;, or whatever) and uses a different navigation model. After a long hiatus, this module has been adopted, and is again supported.</p>
<p>YAPE::Regex, which provides the parse tree, and has a mechanism to subclass the various element classes for customization. The most-recent release is 2011, but the CPAN testers results are still all green. Companion module YAPE::Regex::Explain says what the various pieces of a regex do, though constructs added in perl 5.10 and later are not supported. I have no idea how I missed this when I originally went looking for &quot;Regexp&quot; parsers.</p>
<p>PPR, which recognizes Perl of all sorts, including regular expressions, but does not actually provide a parse of the recognized constructs.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
