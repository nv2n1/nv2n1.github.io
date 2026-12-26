---

title: "perl5120delta(1)"
name: "perl5120delta"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perl5120delta/"
description: "perl5120delta – what is new for perl v5.12.0"
---

<p>perl5120delta – what is new for perl v5.12.0</p> <h2>DESCRIPTION</h2>
<p>This document describes differences between the 5.10.0 release and the 5.12.0 release.</p>
<p>Many of the bug fixes in 5.12.0 are already included in the 5.10.1 maintenance release.</p>
<p>You can see the list of those changes in the 5.10.1 release notes (perl5101delta).</p> <h2>Core Enhancements</h2> <h3>New &quot;package NAME VERSION&quot; syntax</h3>
<p>This new syntax allows a module author to set the $VERSION of a namespace when the namespace is declared with 'package'. It eliminates the need for &quot;our $VERSION = ...&quot; and similar constructs. E.g.</p>

<pre>      package Foo::Bar 1.23;
      # $Foo::Bar::VERSION == 1.23
</pre>
<p>There are several advantages to this:</p>
<ul> <li>$VERSION is parsed in exactly the same way as &quot;use NAME VERSION&quot;</li> <li>$VERSION is set at compile time</li> <li>$VERSION is a version object that provides proper overloading of comparison operators so comparing $VERSION to decimal (1.23) or dotted-decimal (v1.2.3) version numbers works correctly.</li> <li>Eliminates &quot;$VERSION = ...&quot; and &quot;eval $VERSION&quot; clutter</li> <li>As it requires VERSION to be a numeric literal or v-string literal, it can be statically parsed by toolchain modules without &quot;eval&quot; the way MM-&gt;parse_version does for &quot;$VERSION = ...&quot;</li>
</ul>
<p>It does not break old code with only &quot;package NAME&quot;, but code that uses &quot;package NAME VERSION&quot; will need to be restricted to perl 5.12.0 or newer. This is analogous to the change to &quot;open&quot; from two-args to three-args. Users requiring the latest Perl will benefit, and perhaps after several years, it will become a standard practice.</p>
<p>However, &quot;package NAME VERSION&quot; requires a new, 'strict' version number format. See &quot;Version number formats&quot; for details.</p> <h3>The &quot;...&quot; operator</h3>
<p>A new operator, &quot;...&quot;, nicknamed the Yada Yada operator, has been added. It is intended to mark placeholder code that is not yet implemented. See &quot;Yada Yada Operator&quot; in perlop.</p> <h3>Implicit strictures</h3>
<p>Using the &quot;use VERSION&quot; syntax with a version number greater or equal to 5.11.0 will lexically enable strictures just like &quot;use strict&quot; would do (in addition to enabling features.) The following:</p>

<pre>    use 5.12.0;
</pre>
<p>means:</p>

<pre>    use strict;
    use feature ':5.12';
</pre> <h3>Unicode improvements</h3>
<p>Perl 5.12 comes with Unicode 5.2, the latest version available to us at the time of release. This version of Unicode was released in October 2009. See &lt;http://www.unicode.org/versions/Unicode5.2.0&gt; for further details about what's changed in this version of the standard. See perlunicode for instructions on installing and using other versions of Unicode.</p>
<p>Additionally, Perl's developers have significantly improved Perl's Unicode implementation. For full details, see &quot;Unicode overhaul&quot; below.</p> <h3>Y2038 compliance</h3>
<p>Perl's core time-related functions are now Y2038 compliant. (It may not mean much to you, but your kids will love it!)</p> <h3>qr overloading</h3>
<p>It is now possible to overload the &quot;qr//&quot; operator, that is, conversion to regexp, like it was already possible to overload conversion to boolean, string or number of objects. It is invoked when an object appears on the right hand side of the &quot;=~&quot; operator or when it is interpolated into a regexp. See overload.</p> <h3>Pluggable keywords</h3>
<p>Extension modules can now cleanly hook into the Perl parser to define new kinds of keyword-headed expression and compound statement. The syntax following the keyword is defined entirely by the extension. This allows a completely non-Perl sublanguage to be parsed inline, with the correct ops cleanly generated.</p>
<p>See &quot;PL_keyword_plugin&quot; in perlapi for the mechanism. The Perl core source distribution also includes a new module XS::APItest::KeywordRPN, which implements reverse Polish notation arithmetic via pluggable keywords. This module is mainly used for test purposes, and is not normally installed, but also serves as an example of how to use the new mechanism.</p>
<p>Perl's developers consider this feature to be experimental. We may remove it or change it in a backwards-incompatible way in Perl 5.14.</p> <h3>APIs for more internals</h3>
<p>The lowest layers of the lexer and parts of the pad system now have C APIs available to XS extensions. These are necessary to support proper use of pluggable keywords, but have other uses too. The new APIs are experimental, and only cover a small proportion of what would be necessary to take full advantage of the core's facilities in these areas. It is intended that the Perl 5.13 development cycle will see the addition of a full range of clean, supported interfaces.</p>
<p>Perl's developers consider this feature to be experimental. We may remove it or change it in a backwards-incompatible way in Perl 5.14.</p> <h3>Overridable function lookup</h3>
<p>Where an extension module hooks the creation of rv2cv ops to modify the subroutine lookup process, this now works correctly for bareword subroutine calls. This means that prototypes on subroutines referenced this way will be processed correctly. (Previously bareword subroutine names were initially looked up, for parsing purposes, by an unhookable mechanism, so extensions could only properly influence subroutine names that appeared with an &quot;&amp;&quot; sigil.)</p> <h3>A proper interface for pluggable Method Resolution Orders</h3>
<p>As of Perl 5.12.0 there is a new interface for plugging and using method resolution orders other than the default linear depth first search. The C3 method resolution order added in 5.10.0 has been re-implemented as a plugin, without changing its Perl-space interface. See perlmroapi for more information.</p> <h3>&quot;\N&quot; experimental regex escape</h3>
<p>Perl now supports &quot;\N&quot;, a new regex escape which you can think of as the inverse of &quot;\n&quot;. It will match any character that is not a newline, independently from the presence or absence of the single line match modifier &quot;/s&quot;. It is not usable within a character class. &quot;\N{3}&quot; means to match 3 non-newlines; &quot;\N{5,}&quot; means to match at least 5. &quot;\N{NAME}&quot; still means the character or sequence named &quot;NAME&quot;, but &quot;NAME&quot; no longer can be things like 3, or &quot;5,&quot;.</p>
<p>This will break a custom charnames translator which allows numbers for character names, as &quot;\N{3}&quot; will now mean to match 3 non-newline characters, and not the character whose name is 3. (No name defined by the Unicode standard is a number, so only custom translators might be affected.)</p>
<p>Perl's developers are somewhat concerned about possible user confusion with the existing &quot;\N{...}&quot; construct which matches characters by their Unicode name. Consequently, this feature is experimental. We may remove it or change it in a backwards-incompatible way in Perl 5.14.</p> <h3>DTrace support</h3>
<p>Perl now has some support for DTrace. See &quot;DTrace support&quot; in <i>INSTALL</i>.</p> <h3>Support for &quot;configure_requires&quot; in CPAN module metadata</h3>
<p>Both &quot;CPAN&quot; and &quot;CPANPLUS&quot; now support the &quot;configure_requires&quot; keyword in the <i>META.yml</i> metadata file included in most recent CPAN distributions. This allows distribution authors to specify configuration prerequisites that must be installed before running <i>Makefile.PL</i> or <i>Build.PL</i>.</p>
<p>See the documentation for &quot;ExtUtils::MakeMaker&quot; or &quot;Module::Build&quot; for more on how to specify &quot;configure_requires&quot; when creating a distribution for CPAN.</p> <h3>&quot;each&quot;, &quot;keys&quot;, &quot;values&quot; are now more flexible</h3>
<p>The &quot;each&quot;, &quot;keys&quot;, &quot;values&quot; function can now operate on arrays.</p> <h3>&quot;when&quot; as a statement modifier</h3>
<p>&quot;when&quot; is now allowed to be used as a statement modifier.</p> <h3>$, flexibility</h3>
<p>The variable $, may now be tied.</p> <h3>// in when clauses</h3>
<p>// now behaves like || in when clauses</p> <h3>Enabling warnings from your shell environment</h3>
<p>You can now set &quot;-W&quot; from the &quot;PERL5OPT&quot; environment variable</p> <h3>&quot;delete local&quot;</h3>
<p>&quot;delete local&quot; now allows you to locally delete a hash entry.</p> <h3>New support for Abstract namespace sockets</h3>
<p>Abstract namespace sockets are Linux-specific socket type that live in AF_UNIX family, slightly abusing it to be able to use arbitrary character arrays as addresses: They start with nul byte and are not terminated by nul byte, but with the length passed to the <b>socket()</b> system call.</p> <h3>32-bit limit on substr arguments removed</h3>
<p>The 32-bit limit on &quot;substr&quot; arguments has now been removed. The full range of the system's signed and unsigned integers is now available for the &quot;pos&quot; and &quot;len&quot; arguments.</p> <h2>Potentially Incompatible Changes</h2> <h3>Deprecations warn by default</h3>
<p>Over the years, Perl's developers have deprecated a number of language features for a variety of reasons. Perl now defaults to issuing a warning if a deprecated language feature is used. Many of the deprecations Perl now warns you about have been deprecated for many years. You can find a list of what was deprecated in a given release of Perl in the &quot;perl5xxdelta.pod&quot; file for that release.</p>
<p>To disable this feature in a given lexical scope, you should use &quot;no warnings 'deprecated';&quot; For information about which language features are deprecated and explanations of various deprecation warnings, please see perldiag. See &quot;Deprecations&quot; below for the list of features and modules Perl's developers have deprecated as part of this release.</p> <h3>Version number formats</h3>
<p>Acceptable version number formats have been formalized into &quot;strict&quot; and &quot;lax&quot; rules. &quot;package NAME VERSION&quot; takes a strict version number. &quot;UNIVERSAL::VERSION&quot; and the version object constructors take lax version numbers. Providing an invalid version will result in a fatal error. The version argument in &quot;use NAME VERSION&quot; is first parsed as a numeric literal or v-string and then passed to &quot;UNIVERSAL::VERSION&quot; (and must then pass the &quot;lax&quot; format test).</p>
<p>These formats are documented fully in the version module. To a first approximation, a &quot;strict&quot; version number is a positive decimal number (integer or decimal-fraction) without exponentiation or else a dotted-decimal v-string with a leading 'v' character and at least three components. A &quot;lax&quot; version number allows v-strings with fewer than three components or without a leading 'v'. Under &quot;lax&quot; rules, both decimal and dotted-decimal versions may have a trailing &quot;alpha&quot; component separated by an underscore character after a fractional or dotted-decimal component.</p>
<p>The version module adds &quot;version::is_strict&quot; and &quot;version::is_lax&quot; functions to check a scalar against these rules.</p> <h3>@INC reorganization</h3>
<p>In @INC, &quot;ARCHLIB&quot; and &quot;PRIVLIB&quot; now occur after the current version's &quot;site_perl&quot; and &quot;vendor_perl&quot;. Modules installed into &quot;site_perl&quot; and &quot;vendor_perl&quot; will now be loaded in preference to those installed in &quot;ARCHLIB&quot; and &quot;PRIVLIB&quot;.</p> <h3>REGEXPs are now first class</h3>
<p>Internally, Perl now treats compiled regular expressions (such as those created with &quot;qr//&quot;) as first class entities. Perl modules which serialize, deserialize or otherwise have deep interaction with Perl's internal data structures need to be updated for this change. Most affected CPAN modules have already been updated as of this writing.</p> <h3>Switch statement changes</h3>
<p>The &quot;given&quot;/&quot;when&quot; switch statement handles complex statements better than Perl 5.10.0 did (These enhancements are also available in 5.10.1 and subsequent 5.10 releases.) There are two new cases where &quot;when&quot; now interprets its argument as a boolean, instead of an expression to be used in a smart match:</p>
<dl> 
<dt>flip-flop operators</dt> 
<dd>The &quot;..&quot; and &quot;...&quot; flip-flop operators are now evaluated in boolean context, following their usual semantics; see &quot;Range Operators&quot; in perlop. <p>Note that, as in perl 5.10.0, &quot;when (1..10)&quot; will not work to test whether a given value is an integer between 1 and 10; you should use &quot;when ([1..10])&quot; instead (note the array reference).</p> <p>However, contrary to 5.10.0, evaluating the flip-flop operators in boolean context ensures it can now be useful in a when(), notably for implementing bistable conditions, like in:</p>  <pre>    when (/^=begin/ .. /^=end/) {
      # do something
    }
    </pre> </dd> 
<dt>defined-or operator</dt> 
<dd>A compound expression involving the defined-or operator, as in &quot;when (expr1 // expr2)&quot;, will be treated as boolean if the first expression is boolean. (This just extends the existing rule that applies to the regular or operator, as in &quot;when (expr1 || expr2)&quot;.)</dd>
</dl> <h3>Smart match changes</h3>
<p>Since Perl 5.10.0, Perl's developers have made a number of changes to the smart match operator. These, of course, also alter the behaviour of the switch statements where smart matching is implicitly used. These changes were also made for the 5.10.1 release, and will remain in subsequent 5.10 releases.</p>
<p><i>Changes to type-based dispatch</i></p>
<p>The smart match operator &quot;~~&quot; is no longer commutative. The behaviour of a smart match now depends primarily on the type of its right hand argument. Moreover, its semantics have been adjusted for greater consistency or usefulness in several cases. While the general backwards compatibility is maintained, several changes must be noted:</p>
<ul> <li>Code references with an empty prototype are no longer treated specially. They are passed an argument like the other code references (even if they choose to ignore it).</li> <li>&quot;%hash ~~ sub {}&quot; and &quot;@array ~~ sub {}&quot; now test that the subroutine returns a true value for each key of the hash (or element of the array), instead of passing the whole hash or array as a reference to the subroutine.</li> <li>Due to the commutativity breakage, code references are no longer treated specially when appearing on the left of the &quot;~~&quot; operator, but like any vulgar scalar.</li> <li>&quot;undef ~~ %hash&quot; is always false (since &quot;undef&quot; can't be a key in a hash). No implicit conversion to &quot;&quot; is done (as was the case in perl 5.10.0).</li> <li>&quot;$scalar ~~ @array&quot; now always distributes the smart match across the elements of the array. It's true if one element in @array verifies &quot;$scalar ~~ $element&quot;. This is a generalization of the old behaviour that tested whether the array contained the scalar.</li>
</ul>
<p>The full dispatch table for the smart match operator is given in &quot;Smart matching in detail&quot; in perlsyn.</p>
<p><i>Smart match and overloading</i></p>
<p>According to the rule of dispatch based on the rightmost argument type, when an object overloading &quot;~~&quot; appears on the right side of the operator, the overload routine will always be called (with a 3rd argument set to a true value, see overload.) However, when the object will appear on the left, the overload routine will be called only when the rightmost argument is a simple scalar. This way, distributivity of smart match across arrays is not broken, as well as the other behaviours with complex types (coderefs, hashes, regexes). Thus, writers of overloading routines for smart match mostly need to worry only with comparing against a scalar, and possibly with stringification overloading; the other common cases will be automatically handled consistently.</p>
<p>&quot;~~&quot; will now refuse to work on objects that do not overload it (in order to avoid relying on the object's underlying structure). (However, if the object overloads the stringification or the numification operators, and if overload fallback is active, it will be used instead, as usual.)</p> <h3>Other potentially incompatible changes</h3>
<ul> <li>The definitions of a number of Unicode properties have changed to match those of the current Unicode standard. These are listed above under &quot;Unicode overhaul&quot;. This change may break code that expects the old definitions.</li> <li>The boolkeys op has moved to the group of hash ops. This breaks binary compatibility.</li> <li>Filehandles are now always blessed into &quot;IO::File&quot;. <p>The previous behaviour was to bless Filehandles into FileHandle (an empty proxy class) if it was loaded into memory and otherwise to bless them into &quot;IO::Handle&quot;.</p> </li> <li>The semantics of &quot;use feature :5.10*&quot; have changed slightly. See &quot;Modules and Pragmata&quot; for more information.</li> <li>Perl's developers now use git, rather than Perforce. This should be a purely internal change only relevant to people actively working on the core. However, you may see minor difference in perl as a consequence of the change. For example in some of details of the output of &quot;perl -V&quot;. See perlrepository for more information.</li> <li>As part of the &quot;Test::Harness&quot; 2.x to 3.x upgrade, the experimental &quot;Test::Harness::Straps&quot; module has been removed. See &quot;Modules and Pragmata&quot; for more details.</li> <li>As part of the &quot;ExtUtils::MakeMaker&quot; upgrade, the &quot;ExtUtils::MakeMaker::bytes&quot; and &quot;ExtUtils::MakeMaker::vmsish&quot; modules have been removed from this distribution.</li> <li>&quot;Module::CoreList&quot; no longer contains the %:patchlevel hash.</li> <li>&quot;length undef&quot; now returns undef.</li> <li>Unsupported private C API functions are now declared &quot;static&quot; to prevent leakage to Perl's public API.</li> <li>To support the bootstrapping process, <i>miniperl</i> no longer builds with UTF-8 support in the regexp engine. <p>This allows a build to complete with PERL_UNICODE set and a UTF-8 locale. Without this there's a bootstrapping problem, as miniperl can't load the UTF-8 components of the regexp engine, because they're not yet built.</p> </li> <li><i>miniperl</i>'s @INC is now restricted to just &quot;-I...&quot;, the split of $ENV{PERL5LIB}, and &quot;&quot;.&quot;&quot;</li> <li>A space or a newline is now required after a &quot;#line XXX&quot; directive.</li> <li>Tied filehandles now have an additional method EOF which provides the EOF type.</li> <li>To better match all other flow control statements, &quot;foreach&quot; may no longer be used as an attribute.</li> <li>Perl's command-line switch &quot;-P&quot;, which was deprecated in version 5.10.0, has now been removed. The CPAN module &quot;Filter::cpp&quot; can be used as an alternative.</li>
</ul> <h2>Deprecations</h2>
<p>From time to time, Perl's developers find it necessary to deprecate features or modules we've previously shipped as part of the core distribution. We are well aware of the pain and frustration that a backwards-incompatible change to Perl can cause for developers building or maintaining software in Perl. You can be sure that when we deprecate a functionality or syntax, it isn't a choice we make lightly. Sometimes, we choose to deprecate functionality or syntax because it was found to be poorly designed or implemented. Sometimes, this is because they're holding back other features or causing performance problems. Sometimes, the reasons are more complex. Wherever possible, we try to keep deprecated functionality available to developers in its previous form for at least one major release. So long as a deprecated feature isn't actively disrupting our ability to maintain and extend Perl, we'll try to leave it in place as long as possible.</p>
<p>The following items are now deprecated:</p>
<dl> 
<dt>suidperl</dt> 
<dd>&quot;suidperl&quot; is no longer part of Perl. It used to provide a mechanism to emulate setuid permission bits on systems that don't support it properly.</dd> 
<dt>Use of &quot;:=&quot; to mean an empty attribute list</dt> 
<dd>An accident of Perl's parser meant that these constructions were all equivalent:  <pre>    my $pi := 4;
    my $pi : = 4;
    my $pi :  = 4;
    </pre> <p>with the &quot;:&quot; being treated as the start of an attribute list, which ends before the &quot;=&quot;. As whitespace is not significant here, all are parsed as an empty attribute list, hence all the above are equivalent to, and better written as</p>  <pre>    my $pi = 4;
    </pre> <p>because no attribute processing is done for an empty list.</p> <p>As is, this meant that &quot;:=&quot; cannot be used as a new token, without silently changing the meaning of existing code. Hence that particular form is now deprecated, and will become a syntax error. If it is absolutely necessary to have empty attribute lists (for example, because of a code generator) then avoid the warning by adding a space before the &quot;=&quot;.</p> </dd> 
<dt>&quot;UNIVERSAL-&gt;import()&quot;</dt> 
<dd>The method &quot;UNIVERSAL-&gt;import()&quot; is now deprecated. Attempting to pass import arguments to a &quot;use UNIVERSAL&quot; statement will result in a deprecation warning.</dd> 
<dt>Use of &quot;goto&quot; to jump into a construct</dt> 
<dd>Using &quot;goto&quot; to jump from an outer scope into an inner scope is now deprecated. This rare use case was causing problems in the implementation of scopes.</dd> 
<dt>Custom character names in \N{name} that don't look like names</dt> 
<dd>In &quot;\N{<i>name</i>}&quot;, <i>name</i> can be just about anything. The standard Unicode names have a very limited domain, but a custom name translator could create names that are, for example, made up entirely of punctuation symbols. It is now deprecated to make names that don't begin with an alphabetic character, and aren't alphanumeric or contain other than a very few other characters, namely spaces, dashes, parentheses and colons. Because of the added meaning of &quot;\N&quot; (See &quot;&quot;\N&quot; experimental regex escape&quot;), names that look like curly brace -enclosed quantifiers won't work. For example, &quot;\N{3,4}&quot; now means to match 3 to 4 non-newlines; before a custom name &quot;3,4&quot; could have been created.</dd> 
<dt>Deprecated Modules</dt> 
<dd>The following modules will be removed from the core distribution in a future release, and should be installed from CPAN instead. Distributions on CPAN which require these should add them to their prerequisites. The core versions of these modules warnings will issue a deprecation warning. <p>If you ship a packaged version of Perl, either alone or as part of a larger system, then you should carefully consider the repercussions of core module deprecations. You may want to consider shipping your default build of Perl with packages for some or all deprecated modules which install into &quot;vendor&quot; or &quot;site&quot; perl library directories. This will inhibit the deprecation warnings.</p> <p>Alternatively, you may want to consider patching <i>lib/deprecate.pm</i> to provide deprecation warnings specific to your packaging system or distribution of Perl, consistent with how your packaging system or distribution manages a staged transition from a release where the installation of a single package provides the given functionality, to a later release where the system administrator needs to know to install multiple packages to get that same functionality.</p> <p>You can silence these deprecation warnings by installing the modules in question from CPAN. To install the latest version of all of them, just install &quot;Task::Deprecations::5_12&quot;.</p> </dd>
</dl> <dl> 
<dt>Class::ISA</dt> 
 
<dt>Pod::Plainer</dt> 
 
<dt>Shell</dt> 
 
<dt>Switch</dt> 
<dd>Switch is buggy and should be avoided. You may find Perl's new &quot;given&quot;/&quot;when&quot; feature a suitable replacement. See &quot;Switch statements&quot; in perlsyn for more information.</dd>
</dl> 
<dl> 
<dt>Assignment to $[</dt> 
 
<dt>Use of the attribute :locked on subroutines</dt> 
 
<dt>Use of &quot;locked&quot; with the attributes pragma</dt> 
 
<dt>Use of &quot;unique&quot; with the attributes pragma</dt> 
 
<dt>Perl_pmflag</dt> 
<dd>&quot;Perl_pmflag&quot; is no longer part of Perl's public API. Calling it now generates a deprecation warning, and it will be removed in a future release. Although listed as part of the API, it was never documented, and only ever used in <i>toke.c</i>, and prior to 5.10, <i>regcomp.c</i>. In core, it has been replaced by a static function.</dd> 
<dt>Numerous Perl 4-era libraries</dt> 
<dd><i>termcap.pl</i>, <i>tainted.pl</i>, <i>stat.pl</i>, <i>shellwords.pl</i>, <i>pwd.pl</i>, <i>open3.pl</i>, <i>open2.pl</i>, <i>newgetopt.pl</i>, <i>look.pl</i>, <i>find.pl</i>, <i>finddepth.pl</i>, <i>importenv.pl</i>, <i>hostname.pl</i>, <i>getopts.pl</i>, <i>getopt.pl</i>, <i>getcwd.pl</i>, <i>flush.pl</i>, <i>fastcwd.pl</i>, <i>exceptions.pl</i>, <i>ctime.pl</i>, <i>complete.pl</i>, <i>cacheout.pl</i>, <i>bigrat.pl</i>, <i>bigint.pl</i>, <i>bigfloat.pl</i>, <i>assert.pl</i>, <i>abbrev.pl</i>, <i>dotsh.pl</i>, and <i>timelocal.pl</i> are all now deprecated. Earlier, Perl's developers intended to remove these libraries from Perl's core for the 5.14.0 release. <p>During final testing before the release of 5.12.0, several developers discovered current production code using these ancient libraries, some inside the Perl core itself. Accordingly, the pumpking granted them a stay of execution. They will begin to warn about their deprecation in the 5.14.0 release and will be removed in the 5.16.0 release.</p> </dd>
</dl> <h2>Unicode overhaul</h2>
<p>Perl's developers have made a concerted effort to update Perl to be in sync with the latest Unicode standard. Changes for this include:</p>
<p>Perl can now handle every Unicode character property. New documentation, perluniprops, lists all available non-Unihan character properties. By default, perl does not expose Unihan, deprecated or Unicode-internal properties. See below for more details on these; there is also a section in the pod listing them, and explaining why they are not exposed.</p>
<p>Perl now fully supports the Unicode compound-style of using &quot;=&quot; and &quot;:&quot; in writing regular expressions: &quot;\p{property=value}&quot; and &quot;\p{property:value}&quot; (both of which mean the same thing).</p>
<p>Perl now fully supports the Unicode loose matching rules for text between the braces in &quot;\p{...}&quot; constructs. In addition, Perl allows underscores between digits of numbers.</p>
<p>Perl now accepts all the Unicode-defined synonyms for properties and property values.</p>
<p>&quot;qr/\X/&quot;, which matches a Unicode logical character, has been expanded to work better with various Asian languages. It now is defined as an <i>extended grapheme cluster</i>. (See &lt;http://www.unicode.org/reports/tr29/&gt;). Anything matched previously and that made sense will continue to be accepted. Additionally:</p>
<ul> <li>&quot;\X&quot; will not break apart a &quot;CR LF&quot; sequence.</li> <li>&quot;\X&quot; will now match a sequence which includes the &quot;ZWJ&quot; and &quot;ZWNJ&quot; characters.</li> <li>&quot;\X&quot; will now always match at least one character, including an initial mark. Marks generally come after a base character, but it is possible in Unicode to have them in isolation, and &quot;\X&quot; will now handle that case, for example at the beginning of a line, or after a &quot;ZWSP&quot;. And this is the part where &quot;\X&quot; doesn't match the things that it used to that don't make sense. Formerly, for example, you could have the nonsensical case of an accented LF.</li> <li>&quot;\X&quot; will now match a (Korean) Hangul syllable sequence, and the Thai and Lao exception cases.</li>
</ul>
<p>Otherwise, this change should be transparent for the non-affected languages.</p>
<p>&quot;\p{...}&quot; matches using the Canonical_Combining_Class property were completely broken in previous releases of Perl. They should now work correctly.</p>
<p>Before Perl 5.12, the Unicode &quot;Decomposition_Type=Compat&quot; property and a Perl extension had the same name, which led to neither matching all the correct values (with more than 100 mistakes in one, and several thousand in the other). The Perl extension has now been renamed to be &quot;Decomposition_Type=Noncanonical&quot; (short: &quot;dt=noncanon&quot;). It has the same meaning as was previously intended, namely the union of all the non-canonical Decomposition types, with Unicode &quot;Compat&quot; being just one of those.</p>
<p>&quot;\p{Decomposition_Type=Canonical}&quot; now includes the Hangul syllables.</p>
<p>&quot;\p{Uppercase}&quot; and &quot;\p{Lowercase}&quot; now work as the Unicode standard says they should. This means they each match a few more characters than they used to.</p>
<p>&quot;\p{Cntrl}&quot; now matches the same characters as &quot;\p{Control}&quot;. This means it no longer will match Private Use (gc=co), Surrogates (gc=cs), nor Format (gc=cf) code points. The Format code points represent the biggest possible problem. All but 36 of them are either officially deprecated or strongly discouraged from being used. Of those 36, likely the most widely used are the soft hyphen (U+00AD), and BOM, ZWSP, ZWNJ, WJ, and similar characters, plus bidirectional controls.</p>
<p>&quot;\p{Alpha}&quot; now matches the same characters as &quot;\p{Alphabetic}&quot;. Before 5.12, Perl's definition included a number of things that aren't really alpha (all marks) while omitting many that were. The definitions of &quot;\p{Alnum}&quot; and &quot;\p{Word}&quot; depend on Alpha's definition and have changed accordingly.</p>
<p>&quot;\p{Word}&quot; no longer incorrectly matches non-word characters such as fractions.</p>
<p>&quot;\p{Print}&quot; no longer matches the line control characters: Tab, LF, CR, FF, VT, and NEL. This brings it in line with standards and the documentation.</p>
<p>&quot;\p{XDigit}&quot; now matches the same characters as &quot;\p{Hex_Digit}&quot;. This means that in addition to the characters it currently matches, &quot;[A-Fa-f0-9]&quot;, it will also match the 22 fullwidth equivalents, for example U+FF10: FULLWIDTH DIGIT ZERO.</p>
<p>The Numeric type property has been extended to include the Unihan characters.</p>
<p>There is a new Perl extension, the 'Present_In', or simply 'In', property. This is an extension of the Unicode Age property, but &quot;\p{In=5.0}&quot; matches any code point whose usage has been determined <i>as of</i> Unicode version 5.0. The &quot;\p{Age=5.0}&quot; only matches code points added in <i>precisely</i> version 5.0.</p>
<p>A number of properties now have the correct values for unassigned code points. The affected properties are Bidi_Class, East_Asian_Width, Joining_Type, Decomposition_Type, Hangul_Syllable_Type, Numeric_Type, and Line_Break.</p>
<p>The Default_Ignorable_Code_Point, ID_Continue, and ID_Start properties are now up to date with current Unicode definitions.</p>
<p>Earlier versions of Perl erroneously exposed certain properties that are supposed to be Unicode internal-only. Use of these in regular expressions will now generate, if enabled, a deprecation warning message. The properties are: Other_Alphabetic, Other_Default_Ignorable_Code_Point, Other_Grapheme_Extend, Other_ID_Continue, Other_ID_Start, Other_Lowercase, Other_Math, and Other_Uppercase.</p>
<p>It is now possible to change which Unicode properties Perl understands on a per-installation basis. As mentioned above, certain properties are turned off by default. These include all the Unihan properties (which should be accessible via the CPAN module Unicode::Unihan) and any deprecated or Unicode internal-only property that Perl has never exposed.</p>
<p>The generated files in the &quot;lib/unicore/To&quot; directory are now more clearly marked as being stable, directly usable by applications. New hash entries in them give the format of the normal entries, which allows for easier machine parsing. Perl can generate files in this directory for any property, though most are suppressed. You can find instructions for changing which are written in perluniprops.</p> <h2>Modules and Pragmata</h2> <h3>New Modules and Pragmata</h3>
<dl> 
<dt>&quot;autodie&quot;</dt> 
<dd>&quot;autodie&quot; is a new lexically-scoped alternative for the &quot;Fatal&quot; module. The bundled version is 2.06_01. Note that in this release, using a string eval when &quot;autodie&quot; is in effect can cause the autodie behaviour to leak into the surrounding scope. See &quot;BUGS&quot; in autodie for more details. <p>Version 2.06_01 has been added to the Perl core.</p> </dd> 
<dt>&quot;Compress::Raw::Bzip2&quot;</dt> 
<dd>Version 2.024 has been added to the Perl core.</dd> 
<dt>&quot;overloading&quot;</dt> 
<dd>&quot;overloading&quot; allows you to lexically disable or enable overloading for some or all operations. <p>Version 0.001 has been added to the Perl core.</p> </dd> 
<dt>&quot;parent&quot;</dt> 
<dd>&quot;parent&quot; establishes an ISA relationship with base classes at compile time. It provides the key feature of &quot;base&quot; without further unwanted behaviors. <p>Version 0.223 has been added to the Perl core.</p> </dd> 
<dt>&quot;Parse::CPAN::Meta&quot;</dt> 
<dd>Version 1.40 has been added to the Perl core.</dd> 
<dt>&quot;VMS::DCLsym&quot;</dt> 
<dd>Version 1.03 has been added to the Perl core.</dd> 
<dt>&quot;VMS::Stdio&quot;</dt> 
<dd>Version 2.4 has been added to the Perl core.</dd> 
<dt>&quot;XS::APItest::KeywordRPN&quot;</dt> 
<dd>Version 0.003 has been added to the Perl core.</dd>
</dl> <h3>Updated Pragmata</h3>
<dl> 
<dt>&quot;base&quot;</dt> 
<dd>Upgraded from version 2.13 to 2.15.</dd> 
<dt>&quot;bignum&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.23.</dd> 
<dt>&quot;charnames&quot;</dt> 
<dd>&quot;charnames&quot; now contains the Unicode <i>NameAliases.txt</i> database file. This has the effect of adding some extra &quot;\N&quot; character names that formerly wouldn't have been recognised; for example, &quot;\N{LATIN CAPITAL LETTER GHA}&quot;. <p>Upgraded from version 1.06 to 1.07.</p> </dd> 
<dt>&quot;constant&quot;</dt> 
<dd>Upgraded from version 1.13 to 1.20.</dd> 
<dt>&quot;diagnostics&quot;</dt> 
<dd>&quot;diagnostics&quot; now supports %.0f formatting internally. <p>&quot;diagnostics&quot; no longer suppresses &quot;Use of uninitialized value in range (or flip)&quot; warnings. [perl #71204]</p> <p>Upgraded from version 1.17 to 1.19.</p> </dd> 
<dt>&quot;feature&quot;</dt> 
<dd>In &quot;feature&quot;, the meaning of the &quot;:5.10&quot; and &quot;:5.10.X&quot; feature bundles has changed slightly. The last component, if any (i.e. &quot;X&quot;) is simply ignored. This is predicated on the assumption that new features will not, in general, be added to maintenance releases. So &quot;:5.10&quot; and &quot;:5.10.X&quot; have identical effect. This is a change to the behaviour documented for 5.10.0. <p>&quot;feature&quot; now includes the &quot;unicode_strings&quot; feature:</p>  <pre>    use feature &quot;unicode_strings&quot;;
    </pre> <p>This pragma turns on Unicode semantics for the case-changing operations (&quot;uc&quot;, &quot;lc&quot;, &quot;ucfirst&quot;, &quot;lcfirst&quot;) on strings that don't have the internal UTF-8 flag set, but that contain single-byte characters between 128 and 255.</p> <p>Upgraded from version 1.11 to 1.16.</p> </dd> 
<dt>&quot;less&quot;</dt> 
<dd>&quot;less&quot; now includes the &quot;stash_name&quot; method to allow subclasses of &quot;less&quot; to pick where in %^H to store their stash. <p>Upgraded from version 0.02 to 0.03.</p> </dd> 
<dt>&quot;lib&quot;</dt> 
<dd>Upgraded from version 0.5565 to 0.62.</dd> 
<dt>&quot;mro&quot;</dt> 
<dd>&quot;mro&quot; is now implemented as an XS extension. The documented interface has not changed. Code relying on the implementation detail that some &quot;mro::&quot; methods happened to be available at all times gets to &quot;keep both pieces&quot;. <p>Upgraded from version 1.00 to 1.02.</p> </dd> 
<dt>&quot;overload&quot;</dt> 
<dd>&quot;overload&quot; now allow overloading of 'qr'. <p>Upgraded from version 1.06 to 1.10.</p> </dd> 
<dt>&quot;threads&quot;</dt> 
<dd>Upgraded from version 1.67 to 1.75.</dd> 
<dt>&quot;threads::shared&quot;</dt> 
<dd>Upgraded from version 1.14 to 1.32.</dd> 
<dt>&quot;version&quot;</dt> 
<dd>&quot;version&quot; now has support for &quot;Version number formats&quot; as described earlier in this document and in its own documentation. <p>Upgraded from version 0.74 to 0.82.</p> </dd> 
<dt>&quot;warnings&quot;</dt> 
<dd>&quot;warnings&quot; has a new warnings::fatal_enabled() function. It also includes a new &quot;illegalproto&quot; warning category. See also &quot;New or Changed Diagnostics&quot; for this change. <p>Upgraded from version 1.06 to 1.09.</p> </dd>
</dl> <h3>Updated Modules</h3>
<dl> 
<dt>&quot;Archive::Extract&quot;</dt> 
<dd>Upgraded from version 0.24 to 0.38.</dd> 
<dt>&quot;Archive::Tar&quot;</dt> 
<dd>Upgraded from version 1.38 to 1.54.</dd> 
<dt>&quot;Attribute::Handlers&quot;</dt> 
<dd>Upgraded from version 0.79 to 0.87.</dd> 
<dt>&quot;AutoLoader&quot;</dt> 
<dd>Upgraded from version 5.63 to 5.70.</dd> 
<dt>&quot;B::Concise&quot;</dt> 
<dd>Upgraded from version 0.74 to 0.78.</dd> 
<dt>&quot;B::Debug&quot;</dt> 
<dd>Upgraded from version 1.05 to 1.12.</dd> 
<dt>&quot;B::Deparse&quot;</dt> 
<dd>Upgraded from version 0.83 to 0.96.</dd> 
<dt>&quot;B::Lint&quot;</dt> 
<dd>Upgraded from version 1.09 to 1.11_01.</dd> 
<dt>&quot;CGI&quot;</dt> 
<dd>Upgraded from version 3.29 to 3.48.</dd> 
<dt>&quot;Class::ISA&quot;</dt> 
<dd>Upgraded from version 0.33 to 0.36. <p>NOTE: &quot;Class::ISA&quot; is deprecated and may be removed from a future version of Perl.</p> </dd> 
<dt>&quot;Compress::Raw::Zlib&quot;</dt> 
<dd>Upgraded from version 2.008 to 2.024.</dd> 
<dt>&quot;CPAN&quot;</dt> 
<dd>Upgraded from version 1.9205 to 1.94_56.</dd> 
<dt>&quot;CPANPLUS&quot;</dt> 
<dd>Upgraded from version 0.84 to 0.90.</dd> 
<dt>&quot;CPANPLUS::Dist::Build&quot;</dt> 
<dd>Upgraded from version 0.06_02 to 0.46.</dd> 
<dt>&quot;Data::Dumper&quot;</dt> 
<dd>Upgraded from version 2.121_14 to 2.125.</dd> 
<dt>&quot;DB_File&quot;</dt> 
<dd>Upgraded from version 1.816_1 to 1.820.</dd> 
<dt>&quot;Devel::PPPort&quot;</dt> 
<dd>Upgraded from version 3.13 to 3.19.</dd> 
<dt>&quot;Digest&quot;</dt> 
<dd>Upgraded from version 1.15 to 1.16.</dd> 
<dt>&quot;Digest::MD5&quot;</dt> 
<dd>Upgraded from version 2.36_01 to 2.39.</dd> 
<dt>&quot;Digest::SHA&quot;</dt> 
<dd>Upgraded from version 5.45 to 5.47.</dd> 
<dt>&quot;Encode&quot;</dt> 
<dd>Upgraded from version 2.23 to 2.39.</dd> 
<dt>&quot;Exporter&quot;</dt> 
<dd>Upgraded from version 5.62 to 5.64_01.</dd> 
<dt>&quot;ExtUtils::CBuilder&quot;</dt> 
<dd>Upgraded from version 0.21 to 0.27.</dd> 
<dt>&quot;ExtUtils::Command&quot;</dt> 
<dd>Upgraded from version 1.13 to 1.16.</dd> 
<dt>&quot;ExtUtils::Constant&quot;</dt> 
<dd>Upgraded from version 0.2 to 0.22.</dd> 
<dt>&quot;ExtUtils::Install&quot;</dt> 
<dd>Upgraded from version 1.44 to 1.55.</dd> 
<dt>&quot;ExtUtils::MakeMaker&quot;</dt> 
<dd>Upgraded from version 6.42 to 6.56.</dd> 
<dt>&quot;ExtUtils::Manifest&quot;</dt> 
<dd>Upgraded from version 1.51_01 to 1.57.</dd> 
<dt>&quot;ExtUtils::ParseXS&quot;</dt> 
<dd>Upgraded from version 2.18_02 to 2.21.</dd> 
<dt>&quot;File::Fetch&quot;</dt> 
<dd>Upgraded from version 0.14 to 0.24.</dd> 
<dt>&quot;File::Path&quot;</dt> 
<dd>Upgraded from version 2.04 to 2.08_01.</dd> 
<dt>&quot;File::Temp&quot;</dt> 
<dd>Upgraded from version 0.18 to 0.22.</dd> 
<dt>&quot;Filter::Simple&quot;</dt> 
<dd>Upgraded from version 0.82 to 0.84.</dd> 
<dt>&quot;Filter::Util::Call&quot;</dt> 
<dd>Upgraded from version 1.07 to 1.08.</dd> 
<dt>&quot;Getopt::Long&quot;</dt> 
<dd>Upgraded from version 2.37 to 2.38.</dd> 
<dt>&quot;IO&quot;</dt> 
<dd>Upgraded from version 1.23_01 to 1.25_02.</dd> 
<dt>&quot;IO::Zlib&quot;</dt> 
<dd>Upgraded from version 1.07 to 1.10.</dd> 
<dt>&quot;IPC::Cmd&quot;</dt> 
<dd>Upgraded from version 0.40_1 to 0.54.</dd> 
<dt>&quot;IPC::SysV&quot;</dt> 
<dd>Upgraded from version 1.05 to 2.01.</dd> 
<dt>&quot;Locale::Maketext&quot;</dt> 
<dd>Upgraded from version 1.12 to 1.14.</dd> 
<dt>&quot;Locale::Maketext::Simple&quot;</dt> 
<dd>Upgraded from version 0.18 to 0.21.</dd> 
<dt>&quot;Log::Message&quot;</dt> 
<dd>Upgraded from version 0.01 to 0.02.</dd> 
<dt>&quot;Log::Message::Simple&quot;</dt> 
<dd>Upgraded from version 0.04 to 0.06.</dd> 
<dt>&quot;Math::BigInt&quot;</dt> 
<dd>Upgraded from version 1.88 to 1.89_01.</dd> 
<dt>&quot;Math::BigInt::FastCalc&quot;</dt> 
<dd>Upgraded from version 0.16 to 0.19.</dd> 
<dt>&quot;Math::BigRat&quot;</dt> 
<dd>Upgraded from version 0.21 to 0.24.</dd> 
<dt>&quot;Math::Complex&quot;</dt> 
<dd>Upgraded from version 1.37 to 1.56.</dd> 
<dt>&quot;Memoize&quot;</dt> 
<dd>Upgraded from version 1.01_02 to 1.01_03.</dd> 
<dt>&quot;MIME::Base64&quot;</dt> 
<dd>Upgraded from version 3.07_01 to 3.08.</dd> 
<dt>&quot;Module::Build&quot;</dt> 
<dd>Upgraded from version 0.2808_01 to 0.3603.</dd> 
<dt>&quot;Module::CoreList&quot;</dt> 
<dd>Upgraded from version 2.12 to 2.29.</dd> 
<dt>&quot;Module::Load&quot;</dt> 
<dd>Upgraded from version 0.12 to 0.16.</dd> 
<dt>&quot;Module::Load::Conditional&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.34.</dd> 
<dt>&quot;Module::Loaded&quot;</dt> 
<dd>Upgraded from version 0.01 to 0.06.</dd> 
<dt>&quot;Module::Pluggable&quot;</dt> 
<dd>Upgraded from version 3.6 to 3.9.</dd> 
<dt>&quot;Net::Ping&quot;</dt> 
<dd>Upgraded from version 2.33 to 2.36.</dd> 
<dt>&quot;NEXT&quot;</dt> 
<dd>Upgraded from version 0.60_01 to 0.64.</dd> 
<dt>&quot;Object::Accessor&quot;</dt> 
<dd>Upgraded from version 0.32 to 0.36.</dd> 
<dt>&quot;Package::Constants&quot;</dt> 
<dd>Upgraded from version 0.01 to 0.02.</dd> 
<dt>&quot;PerlIO&quot;</dt> 
<dd>Upgraded from version 1.04 to 1.06.</dd> 
<dt>&quot;Pod::Parser&quot;</dt> 
<dd>Upgraded from version 1.35 to 1.37.</dd> 
<dt>&quot;Pod::Perldoc&quot;</dt> 
<dd>Upgraded from version 3.14_02 to 3.15_02.</dd> 
<dt>&quot;Pod::Plainer&quot;</dt> 
<dd>Upgraded from version 0.01 to 1.02. <p>NOTE: &quot;Pod::Plainer&quot; is deprecated and may be removed from a future version of Perl.</p> </dd> 
<dt>&quot;Pod::Simple&quot;</dt> 
<dd>Upgraded from version 3.05 to 3.13.</dd> 
<dt>&quot;Safe&quot;</dt> 
<dd>Upgraded from version 2.12 to 2.22.</dd> 
<dt>&quot;SelfLoader&quot;</dt> 
<dd>Upgraded from version 1.11 to 1.17.</dd> 
<dt>&quot;Storable&quot;</dt> 
<dd>Upgraded from version 2.18 to 2.22.</dd> 
<dt>&quot;Switch&quot;</dt> 
<dd>Upgraded from version 2.13 to 2.16. <p>NOTE: &quot;Switch&quot; is deprecated and may be removed from a future version of Perl.</p> </dd> 
<dt>&quot;Sys::Syslog&quot;</dt> 
<dd>Upgraded from version 0.22 to 0.27.</dd> 
<dt>&quot;Term::ANSIColor&quot;</dt> 
<dd>Upgraded from version 1.12 to 2.02.</dd> 
<dt>&quot;Term::UI&quot;</dt> 
<dd>Upgraded from version 0.18 to 0.20.</dd> 
<dt>&quot;Test&quot;</dt> 
<dd>Upgraded from version 1.25 to 1.25_02.</dd> 
<dt>&quot;Test::Harness&quot;</dt> 
<dd>Upgraded from version 2.64 to 3.17.</dd> 
<dt>&quot;Test::Simple&quot;</dt> 
<dd>Upgraded from version 0.72 to 0.94.</dd> 
<dt>&quot;Text::Balanced&quot;</dt> 
<dd>Upgraded from version 2.0.0 to 2.02.</dd> 
<dt>&quot;Text::ParseWords&quot;</dt> 
<dd>Upgraded from version 3.26 to 3.27.</dd> 
<dt>&quot;Text::Soundex&quot;</dt> 
<dd>Upgraded from version 3.03 to 3.03_01.</dd> 
<dt>&quot;Thread::Queue&quot;</dt> 
<dd>Upgraded from version 2.00 to 2.11.</dd> 
<dt>&quot;Thread::Semaphore&quot;</dt> 
<dd>Upgraded from version 2.01 to 2.09.</dd> 
<dt>&quot;Tie::RefHash&quot;</dt> 
<dd>Upgraded from version 1.37 to 1.38.</dd> 
<dt>&quot;Time::HiRes&quot;</dt> 
<dd>Upgraded from version 1.9711 to 1.9719.</dd> 
<dt>&quot;Time::Local&quot;</dt> 
<dd>Upgraded from version 1.18 to 1.1901_01.</dd> 
<dt>&quot;Time::Piece&quot;</dt> 
<dd>Upgraded from version 1.12 to 1.15.</dd> 
<dt>&quot;Unicode::Collate&quot;</dt> 
<dd>Upgraded from version 0.52 to 0.52_01.</dd> 
<dt>&quot;Unicode::Normalize&quot;</dt> 
<dd>Upgraded from version 1.02 to 1.03.</dd> 
<dt>&quot;Win32&quot;</dt> 
<dd>Upgraded from version 0.34 to 0.39.</dd> 
<dt>&quot;Win32API::File&quot;</dt> 
<dd>Upgraded from version 0.1001_01 to 0.1101.</dd> 
<dt>&quot;XSLoader&quot;</dt> 
<dd>Upgraded from version 0.08 to 0.10.</dd>
</dl> <h3>Removed Modules and Pragmata</h3>
<dl> 
<dt>&quot;attrs&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 1.02.</dd> 
<dt>&quot;CPAN::API::HOWTO&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 'undef'.</dd> 
<dt>&quot;CPAN::DeferedCode&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 5.50.</dd> 
<dt>&quot;CPANPLUS::inc&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 'undef'.</dd> 
<dt>&quot;DCLsym&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 1.03.</dd> 
<dt>&quot;ExtUtils::MakeMaker::bytes&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 6.42.</dd> 
<dt>&quot;ExtUtils::MakeMaker::vmsish&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 6.42.</dd> 
<dt>&quot;Stdio&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 2.3.</dd> 
<dt>&quot;Test::Harness::Assert&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 0.02.</dd> 
<dt>&quot;Test::Harness::Iterator&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 0.02.</dd> 
<dt>&quot;Test::Harness::Point&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 0.01.</dd> 
<dt>&quot;Test::Harness::Results&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 0.01.</dd> 
<dt>&quot;Test::Harness::Straps&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 0.26_01.</dd> 
<dt>&quot;Test::Harness::Util&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 0.01.</dd> 
<dt>&quot;XSSymSet&quot;</dt> 
<dd>Removed from the Perl core. Prior version was 1.1.</dd>
</dl> <h3>Deprecated Modules and Pragmata</h3>
<p>See &quot;Deprecated Modules&quot; above.</p> <h2>Documentation</h2> <h3>New Documentation</h3>
<ul> <li>perlhaiku contains instructions on how to build perl for the Haiku platform.</li> <li>perlmroapi describes the new interface for pluggable Method Resolution Orders.</li> <li>perlperf, by Richard Foley, provides an introduction to the use of performance and optimization techniques which can be used with particular reference to perl programs.</li> <li>perlrepository describes how to access the perl source using the <i>git</i> version control system.</li> <li>perlpolicy extends the &quot;Social contract about contributed modules&quot; into the beginnings of a document on Perl porting policies.</li>
</ul> <h3>Changes to Existing Documentation</h3>
<ul> <li>The various large <i>Changes*</i> files (which listed every change made to perl over the last 18 years) have been removed, and replaced by a small file, also called <i>Changes</i>, which just explains how that same information may be extracted from the git version control system.</li> <li><i>Porting/patching.pod</i> has been deleted, as it mainly described interacting with the old Perforce-based repository, which is now obsolete. Information still relevant has been moved to perlrepository.</li> <li>The syntax &quot;unless (EXPR) BLOCK else BLOCK&quot; is now documented as valid, as is the syntax &quot;unless (EXPR) BLOCK elsif (EXPR) BLOCK ... else BLOCK&quot;, although actually using the latter may not be the best idea for the readability of your source code.</li> <li>Documented -X overloading.</li> <li>Documented that when() treats specially most of the filetest operators</li> <li>Documented &quot;when&quot; as a syntax modifier.</li> <li>Eliminated &quot;Old Perl threads tutorial&quot;, which described 5005 threads. <p><i>pod/perlthrtut.pod</i> is the same material reworked for ithreads.</p> </li> <li>Correct previous documentation: v-strings are not deprecated <p>With version objects, we need them to use MODULE VERSION syntax. This patch removes the deprecation notice.</p> </li> <li>Security contact information is now part of perlsec.</li> <li>A significant fraction of the core documentation has been updated to clarify the behavior of Perl's Unicode handling. <p>Much of the remaining core documentation has been reviewed and edited for clarity, consistent use of language, and to fix the spelling of Tom Christiansen's name.</p> </li> <li>The Pod specification (perlpodspec) has been updated to bring the specification in line with modern usage already supported by most Pod systems. A parameter string may now follow the format name in a &quot;begin/end&quot; region. Links to URIs with a text description are now allowed. The usage of &quot;L&lt;&quot;section&quot;&gt;&quot; has been marked as deprecated.</li> <li>if.pm has been documented in &quot;use&quot; in perlfunc as a means to get conditional loading of modules despite the implicit BEGIN block around &quot;use&quot;.</li> <li>The documentation for $1 in perlvar.pod has been clarified.</li> <li>&quot;\N{U+<i>code point</i>}&quot; is now documented.</li>
</ul> <h2>Selected Performance Enhancements</h2>
<ul> <li>A new internal cache means that isa() will often be faster.</li> <li>The implementation of &quot;C3&quot; Method Resolution Order has been optimised - linearisation for classes with single inheritance is 40% faster. Performance for multiple inheritance is unchanged.</li> <li>Under &quot;use locale&quot;, the locale-relevant information is now cached on read-only values, such as the list returned by &quot;keys %hash&quot;. This makes operations such as &quot;sort keys %hash&quot; in the scope of &quot;use locale&quot; much faster.</li> <li>Empty &quot;DESTROY&quot; methods are no longer called.</li> <li>Perl_sv_utf8_upgrade() is now faster.</li> <li>&quot;keys&quot; on empty hash is now faster.</li> <li>&quot;if (%foo)&quot; has been optimized to be faster than &quot;if (keys %foo)&quot;.</li> <li>The string repetition operator (&quot;$str x $num&quot;) is now several times faster when $str has length one or $num is large.</li> <li>Reversing an array to itself (as in &quot;@a = reverse @a&quot;) in void context now happens in-place and is several orders of magnitude faster than it used to be. It will also preserve non-existent elements whenever possible, i.e. for non magical arrays or tied arrays with &quot;EXISTS&quot; and &quot;DELETE&quot; methods.</li>
</ul> <h2>Installation and Configuration Improvements</h2>
<ul> <li>perlapi, perlintern, perlmodlib and perltoc are now all generated at build time, rather than being shipped as part of the release.</li> <li>If &quot;vendorlib&quot; and &quot;vendorarch&quot; are the same, then they are only added to @INC once.</li> <li>$Config{usedevel} and the C-level &quot;PERL_USE_DEVEL&quot; are now defined if perl is built with &quot;-Dusedevel&quot;.</li> <li><i>Configure</i> will enable use of &quot;-fstack-protector&quot;, to provide protection against stack-smashing attacks, if the compiler supports it.</li> <li><i>Configure</i> will now determine the correct prototypes for re-entrant functions and for &quot;gconvert&quot; if you are using a C++ compiler rather than a C compiler.</li> <li>On Unix, if you build from a tree containing a git repository, the configuration process will note the commit hash you have checked out, for display in the output of &quot;perl -v&quot; and &quot;perl -V&quot;. Unpushed local commits are automatically added to the list of local patches displayed by &quot;perl -V&quot;.</li> <li>Perl now supports SystemTap's &quot;dtrace&quot; compatibility layer and an issue with linking &quot;miniperl&quot; has been fixed in the process.</li> <li>perldoc now uses &quot;less -R&quot; instead of &quot;less&quot; for improved behaviour in the face of &quot;groff&quot;'s new usage of ANSI escape codes.</li> <li>&quot;perl -V&quot; now reports use of the compile-time options &quot;USE_PERL_ATOF&quot; and &quot;USE_ATTRIBUTES_FOR_PERLIO&quot;.</li> <li>As part of the flattening of <i>ext</i>, all extensions on all platforms are built by <i>make_ext.pl</i>. This replaces the Unix-specific <i>ext/util/make_ext</i>, VMS-specific <i>make_ext.com</i> and Win32-specific <i>win32/buildext.pl</i>.</li>
</ul> <h2>Internal Changes</h2>
<p>Each release of Perl sees numerous internal changes which shouldn't affect day to day usage but may still be notable for developers working with Perl's source code.</p>
<ul> <li>The J.R.R. Tolkien quotes at the head of C source file have been checked and proper citations added, thanks to a patch from Tom Christiansen.</li> <li>The internal structure of the dual-life modules traditionally found in the <i>lib/</i> and <i>ext/</i> directories in the perl source has changed significantly. Where possible, dual-lifed modules have been extracted from <i>lib/</i> and <i>ext/</i>. <p>Dual-lifed modules maintained by Perl's developers as part of the Perl core now live in <i>dist/</i>. Dual-lifed modules maintained primarily on CPAN now live in <i>cpan/</i>. When reporting a bug in a module located under <i>cpan/</i>, please send your bug report directly to the module's bug tracker or author, rather than Perl's bug tracker.</p> </li> <li>&quot;\N{...}&quot; now compiles better, always forces UTF-8 internal representation <p>Perl's developers have fixed several problems with the recognition of &quot;\N{...}&quot; constructs. As part of this, perl will store any scalar or regex containing &quot;\N{<i>name</i>}&quot; or &quot;\N{U+<i>code point</i>}&quot; in its definition in UTF-8 format. (This was true previously for all occurrences of &quot;\N{<i>name</i>}&quot; that did not use a custom translator, but now it's always true.)</p> </li> <li>Perl_magic_setmglob now knows about globs, fixing RT #71254.</li> <li>&quot;SVt_RV&quot; no longer exists. RVs are now stored in IVs.</li> <li>Perl_vcroak() now accepts a null first argument. In addition, a full audit was made of the &quot;not NULL&quot; compiler annotations, and those for several other internal functions were corrected.</li> <li>New macros &quot;dSAVEDERRNO&quot;, &quot;dSAVE_ERRNO&quot;, &quot;SAVE_ERRNO&quot;, &quot;RESTORE_ERRNO&quot; have been added to formalise the temporary saving of the &quot;errno&quot; variable.</li> <li>The function &quot;Perl_sv_insert_flags&quot; has been added to augment &quot;Perl_sv_insert&quot;.</li> <li>The function Perl_newSV_type(type) has been added, equivalent to Perl_newSV() followed by Perl_sv_upgrade(type).</li> <li>The function Perl_newSVpvn_flags() has been added, equivalent to Perl_newSVpvn() and then performing the action relevant to the flag. <p>Two flag bits are currently supported.</p> </li>
</ul> <ul> <li>&quot;SVf_UTF8&quot; will call SvUTF8_on() for you. (Note that this does not convert a sequence of ISO 8859-1 characters to UTF-8). A wrapper, newSVpvn_utf8() is available for this.</li> <li>&quot;SVs_TEMP&quot; now calls Perl_sv_2mortal() on the new SV.</li>
</ul> <p>There is also a wrapper that takes constant strings, newSVpvs_flags().</p> <ul> <li>The function &quot;Perl_croak_xs_usage&quot; has been added as a wrapper to &quot;Perl_croak&quot;.</li> <li>Perl now exports the functions &quot;PerlIO_find_layer&quot; and &quot;PerlIO_list_alloc&quot;.</li> <li>&quot;PL_na&quot; has been exterminated from the core code, replaced by local STRLEN temporaries, or *_nolen() calls. Either approach is faster than &quot;PL_na&quot;, which is a pointer dereference into the interpreter structure under ithreads, and a global variable otherwise.</li> <li>Perl_mg_free() used to leave freed memory accessible via SvMAGIC() on the scalar. It now updates the linked list to remove each piece of magic as it is freed.</li> <li>Under ithreads, the regex in &quot;PL_reg_curpm&quot; is now reference counted. This eliminates a lot of hackish workarounds to cope with it not being reference counted.</li> <li>Perl_mg_magical() would sometimes incorrectly turn on SvRMAGICAL(). This has been fixed.</li> <li>The <i>public</i> IV and NV flags are now not set if the string value has trailing &quot;garbage&quot;. This behaviour is consistent with not setting the public IV or NV flags if the value is out of range for the type.</li> <li>Uses of &quot;Nullav&quot;, &quot;Nullcv&quot;, &quot;Nullhv&quot;, &quot;Nullop&quot;, &quot;Nullsv&quot; etc have been replaced by &quot;NULL&quot; in the core code, and non-dual-life modules, as &quot;NULL&quot; is clearer to those unfamiliar with the core code.</li> <li>A macro MUTABLE_PTR(p) has been added, which on (non-pedantic) gcc will not cast away &quot;const&quot;, returning a &quot;void *&quot;. Macros MUTABLE_SV(av), MUTABLE_SV(cv) etc build on this, casting to &quot;AV *&quot; etc without casting away &quot;const&quot;. This allows proper compile-time auditing of &quot;const&quot; correctness in the core, and helped picked up some errors (now fixed).</li> <li>Macros mPUSHs() and mXPUSHs() have been added, for pushing SVs on the stack and mortalizing them.</li> <li>Use of the private structure &quot;mro_meta&quot; has changed slightly. Nothing outside the core should be accessing this directly anyway.</li> <li>A new tool, <i>Porting/expand-macro.pl</i> has been added, that allows you to view how a C preprocessor macro would be expanded when compiled. This is handy when trying to decode the macro hell that is the perl guts.</li>
</ul> <h2>Testing</h2> <h3>Testing improvements</h3>
<dl> 
<dt>Parallel tests</dt> 
<dd>The core distribution can now run its regression tests in parallel on Unix-like platforms. Instead of running &quot;make test&quot;, set &quot;TEST_JOBS&quot; in your environment to the number of tests to run in parallel, and run &quot;make test_harness&quot;. On a Bourne-like shell, this can be done as  <pre>    TEST_JOBS=3 make test_harness  # Run 3 tests in parallel
    </pre> <p>An environment variable is used, rather than parallel make itself, because TAP::Harness needs to be able to schedule individual non-conflicting test scripts itself, and there is no standard interface to &quot;make&quot; utilities to interact with their job schedulers.</p> <p>Note that currently some test scripts may fail when run in parallel (most notably &quot;ext/IO/t/io_dir.t&quot;). If necessary run just the failing scripts again sequentially and see if the failures go away.</p> </dd> 
<dt>Test harness flexibility</dt> 
<dd>It's now possible to override &quot;PERL5OPT&quot; and friends in <i>t/TEST</i></dd> 
<dt>Test watchdog</dt> 
<dd>Several tests that have the potential to hang forever if they fail now incorporate a &quot;watchdog&quot; functionality that will kill them after a timeout, which helps ensure that &quot;make test&quot; and &quot;make test_harness&quot; run to completion automatically.</dd>
</dl> <h3>New Tests</h3>
<p>Perl's developers have added a number of new tests to the core. In addition to the items listed below, many modules updated from CPAN incorporate new tests.</p>
<ul> <li>Significant cleanups to core tests to ensure that language and interpreter features are not used before they're tested.</li> <li>&quot;make test_porting&quot; now runs a number of important pre-commit checks which might be of use to anyone working on the Perl core.</li> <li><i>t/porting/podcheck.t</i> automatically checks the well-formedness of POD found in all .pl, .pm and .pod files in the <i>MANIFEST</i>, other than in dual-lifed modules which are primarily maintained outside the Perl core.</li> <li><i>t/porting/manifest.t</i> now tests that all files listed in MANIFEST are present.</li> <li><i>t/op/while_readdir.t</i> tests that a bare readdir in while loop sets $_.</li> <li><i>t/comp/retainedlines.t</i> checks that the debugger can retain source lines from &quot;eval&quot;.</li> <li><i>t/io/perlio_fail.t</i> checks that bad layers fail.</li> <li><i>t/io/perlio_leaks.t</i> checks that PerlIO layers are not leaking.</li> <li><i>t/io/perlio_open.t</i> checks that certain special forms of open work.</li> <li><i>t/io/perlio.t</i> includes general PerlIO tests.</li> <li><i>t/io/pvbm.t</i> checks that there is no unexpected interaction between the internal types &quot;PVBM&quot; and &quot;PVGV&quot;.</li> <li><i>t/mro/package_aliases.t</i> checks that mro works properly in the presence of aliased packages.</li> <li><i>t/op/dbm.t</i> tests &quot;dbmopen&quot; and &quot;dbmclose&quot;.</li> <li><i>t/op/index_thr.t</i> tests the interaction of &quot;index&quot; and threads.</li> <li><i>t/op/pat_thr.t</i> tests the interaction of esoteric patterns and threads.</li> <li><i>t/op/qr_gc.t</i> tests that &quot;qr&quot; doesn't leak.</li> <li><i>t/op/reg_email_thr.t</i> tests the interaction of regex recursion and threads.</li> <li><i>t/op/regexp_qr_embed_thr.t</i> tests the interaction of patterns with embedded &quot;qr//&quot; and threads.</li> <li><i>t/op/regexp_unicode_prop.t</i> tests Unicode properties in regular expressions.</li> <li><i>t/op/regexp_unicode_prop_thr.t</i> tests the interaction of Unicode properties and threads.</li> <li><i>t/op/reg_nc_tie.t</i> tests the tied methods of &quot;Tie::Hash::NamedCapture&quot;.</li> <li><i>t/op/reg_posixcc.t</i> checks that POSIX character classes behave consistently.</li> <li><i>t/op/re.t</i> checks that exportable &quot;re&quot; functions in <i>universal.c</i> work.</li> <li><i>t/op/setpgrpstack.t</i> checks that &quot;setpgrp&quot; works.</li> <li><i>t/op/substr_thr.t</i> tests the interaction of &quot;substr&quot; and threads.</li> <li><i>t/op/upgrade.t</i> checks that upgrading and assigning scalars works.</li> <li><i>t/uni/lex_utf8.t</i> checks that Unicode in the lexer works.</li> <li><i>t/uni/tie.t</i> checks that Unicode and &quot;tie&quot; work.</li> <li><i>t/comp/final_line_num.t</i> tests whether line numbers are correct at EOF</li> <li><i>t/comp/form_scope.t</i> tests format scoping.</li> <li><i>t/comp/line_debug.t</i> tests whether &quot;@{&quot;_&lt;$file&quot;}&quot; works.</li> <li><i>t/op/filetest_t.t</i> tests if -t file test works.</li> <li><i>t/op/qr.t</i> tests &quot;qr&quot;.</li> <li><i>t/op/utf8cache.t</i> tests malfunctions of the utf8 cache.</li> <li><i>t/re/uniprops.t</i> test unicodes &quot;\p{}&quot; regex constructs.</li> <li><i>t/op/filehandle.t</i> tests some suitably portable filetest operators to check that they work as expected, particularly in the light of some internal changes made in how filehandles are blessed.</li> <li><i>t/op/time_loop.t</i> tests that unix times greater than &quot;2**63&quot;, which can now be handed to &quot;gmtime&quot; and &quot;localtime&quot;, do not cause an internal overflow or an excessively long loop.</li>
</ul> <h2>New or Changed Diagnostics</h2> <h3>New Diagnostics</h3>
<ul> <li>SV allocation tracing has been added to the diagnostics enabled by &quot;-Dm&quot;. The tracing can alternatively output via the &quot;PERL_MEM_LOG&quot; mechanism, if that was enabled when the <i>perl</i> binary was compiled.</li> <li>Smartmatch resolution tracing has been added as a new diagnostic. Use &quot;-DM&quot; to enable it.</li> <li>A new debugging flag &quot;-DB&quot; now dumps subroutine definitions, leaving &quot;-Dx&quot; for its original purpose of dumping syntax trees.</li> <li>Perl 5.12 provides a number of new diagnostic messages to help you write better code. See perldiag for details of these new messages.</li>
</ul> <ul> <li>&quot;Bad plugin affecting keyword '%s'&quot;</li> <li>&quot;gmtime(%.0f) too large&quot;</li> <li>&quot;Lexing code attempted to stuff non-Latin-1 character into Latin-1 input&quot;</li> <li>&quot;Lexing code internal error (%s)&quot;</li> <li>&quot;localtime(%.0f) too large&quot;</li> <li>&quot;Overloaded dereference did not return a reference&quot;</li> <li>&quot;Overloaded qr did not return a REGEXP&quot;</li> <li>&quot;Perl_pmflag() is deprecated, and will be removed from the XS API&quot;</li> <li>&quot;lvalue attribute ignored after the subroutine has been defined&quot; <p>This new warning is issued when one attempts to mark a subroutine as lvalue after it has been defined.</p> </li> <li>Perl now warns you if &quot;++&quot; or &quot;--&quot; are unable to change the value because it's beyond the limit of representation. <p>This uses a new warnings category: &quot;imprecision&quot;.</p> </li> <li>&quot;lc&quot;, &quot;uc&quot;, &quot;lcfirst&quot;, and &quot;ucfirst&quot; warn when passed undef.</li> <li>&quot;Show constant in &quot;Useless use of a constant in void context&quot;&quot;</li> <li>&quot;Prototype after '%s'&quot;</li> <li>&quot;panic: sv_chop %s&quot; <p>This new fatal error occurs when the C routine Perl_sv_chop() was passed a position that is not within the scalar's string buffer. This could be caused by buggy XS code, and at this point recovery is not possible.</p> </li> <li>The fatal error &quot;Malformed UTF-8 returned by \N&quot; is now produced if the &quot;charnames&quot; handler returns malformed UTF-8.</li> <li>If an unresolved named character or sequence was encountered when compiling a regex pattern then the fatal error &quot;\N{NAME} must be resolved by the lexer&quot; is now produced. This can happen, for example, when using a single-quotish context like &quot;$re = '\N{SPACE}'; /$re/;&quot;. See perldiag for more examples of how the lexer can get bypassed.</li> <li>&quot;Invalid hexadecimal number in \N{U+...}&quot; is a new fatal error triggered when the character constant represented by &quot;...&quot; is not a valid hexadecimal number.</li> <li>The new meaning of &quot;\N&quot; as &quot;[^\n]&quot; is not valid in a bracketed character class, just like &quot;.&quot; in a character class loses its special meaning, and will cause the fatal error &quot;\N in a character class must be a named character: \N{...}&quot;.</li> <li>The rules on what is legal for the &quot;...&quot; in &quot;\N{...}&quot; have been tightened up so that unless the &quot;...&quot; begins with an alphabetic character and continues with a combination of alphanumerics, dashes, spaces, parentheses or colons then the warning &quot;Deprecated character(s) in \N{...} starting at '%s'&quot; is now issued.</li> <li>The warning &quot;Using just the first characters returned by \N{}&quot; will be issued if the &quot;charnames&quot; handler returns a sequence of characters which exceeds the limit of the number of characters that can be used. The message will indicate which characters were used and which were discarded.</li>
</ul>  <h3>Changed Diagnostics</h3>
<p>A number of existing diagnostic messages have been improved or corrected:</p>
<dl> 
<dt>•</dt> 
<dd>A new warning category &quot;illegalproto&quot; allows finer-grained control of warnings around function prototypes. <p>The two warnings:</p> </dd>
</dl> <dl> 
<dt>&quot;Illegal character in prototype for %s : %s&quot;</dt> 
 
<dt>&quot;Prototype after '%c' for %s : %s&quot;</dt> 

</dl> <p>have been moved from the &quot;syntax&quot; top-level warnings category into a new first-level category, &quot;illegalproto&quot;. These two warnings are currently the only ones emitted during parsing of an invalid/illegal prototype, so one can now use</p>

<pre>  no warnings 'illegalproto';
</pre>
<p>to suppress only those, but not other syntax-related warnings. Warnings where prototypes are changed, ignored, or not met are still in the &quot;prototype&quot; category as before.</p> <ul> <li>&quot;Deep recursion on subroutine &quot;%s&quot;&quot; <p>It is now possible to change the depth threshold for this warning from the default of 100, by recompiling the <i>perl</i> binary, setting the C pre-processor macro &quot;PERL_SUB_DEPTH_WARN&quot; to the desired value.</p> </li> <li>&quot;Illegal character in prototype&quot; warning is now more precise when reporting illegal characters after _</li> <li>mro merging error messages are now very similar to those produced by Algorithm::C3.</li> <li>Amelioration of the error message &quot;Unrecognized character %s in column %d&quot; <p>Changes the error message to &quot;Unrecognized character %s; marked by &lt;-- HERE after %s&lt;-- HERE near column %d&quot;. This should make it a little simpler to spot and correct the suspicious character.</p> </li> <li>Perl now explicitly points to $. when it causes an uninitialized warning for ranges in scalar context.</li> <li>&quot;split&quot; now warns when called in void context.</li> <li>&quot;printf&quot;-style functions called with too few arguments will now issue the warning &quot;Missing argument in %s&quot; [perl #71000]</li> <li>Perl now properly returns a syntax error instead of segfaulting if &quot;each&quot;, &quot;keys&quot;, or &quot;values&quot; is used without an argument.</li> <li>tell() now fails properly if called without an argument and when no previous file was read. <p>tell() now returns -1, and sets errno to &quot;EBADF&quot;, thus restoring the 5.8.x behaviour.</p> </li> <li>&quot;overload&quot; no longer implicitly unsets fallback on repeated 'use overload' lines.</li> <li><b>POSIX::strftime()</b> can now handle Unicode characters in the format string.</li> <li>The &quot;syntax&quot; category was removed from 5 warnings that should only be in &quot;deprecated&quot;.</li> <li>Three fatal &quot;pack&quot;/&quot;unpack&quot; error messages have been normalized to &quot;panic: %s&quot;</li> <li>&quot;Unicode character is illegal&quot; has been rephrased to be more accurate <p>It now reads &quot;Unicode non-character is illegal in interchange&quot; and the perldiag documentation has been expanded a bit.</p> </li> <li>Currently, all but the first of the several characters that the &quot;charnames&quot; handler may return are discarded when used in a regular expression pattern bracketed character class. If this happens then the warning &quot;Using just the first character returned by \N{} in character class&quot; will be issued.</li> <li>The warning &quot;Missing right brace on \N{} or unescaped left brace after \N. Assuming the latter&quot; will be issued if Perl encounters a &quot;\N{&quot; but doesn't find a matching &quot;}&quot;. In this case Perl doesn't know if it was mistakenly omitted, or if &quot;match non-newline&quot; followed by &quot;match a &quot;{&quot;&quot; was desired. It assumes the latter because that is actually a valid interpretation as written, unlike the other case. If you meant the former, you need to add the matching right brace. If you did mean the latter, you can silence this warning by writing instead &quot;\N\{&quot;.</li> <li>&quot;gmtime&quot; and &quot;localtime&quot; called with numbers smaller than they can reliably handle will now issue the warnings &quot;gmtime(%.0f) too small&quot; and &quot;localtime(%.0f) too small&quot;.</li>
</ul>
<p>The following diagnostic messages have been removed:</p>
<ul> <li>&quot;Runaway format&quot;</li> <li>&quot;Can't locate package %s for the parents of %s&quot; <p>In general this warning it only got produced in conjunction with other warnings, and removing it allowed an ISA lookup optimisation to be added.</p> </li> <li>&quot;v-string in use/require is non-portable&quot;</li>
</ul> <h2>Utility Changes</h2>
<ul> <li><i>h2ph</i> now looks in &quot;include-fixed&quot; too, which is a recent addition to gcc's search path.</li> <li><i>h2xs</i> no longer incorrectly treats enum values like macros. It also now handles C++ style comments (&quot;//&quot;) properly in enums.</li> <li><i>perl5db.pl</i> now supports &quot;LVALUE&quot; subroutines. Additionally, the debugger now correctly handles proxy constant subroutines, and subroutine stubs.</li> <li><i>perlbug</i> now uses %Module::CoreList::bug_tracker to print out upstream bug tracker URLs. If a user identifies a particular module as the topic of their bug report and we're able to divine the URL for its upstream bug tracker, perlbug now provide a message to the user explaining that the core copies the CPAN version directly, and provide the URL for reporting the bug directly to the upstream author. <p><i>perlbug</i> no longer reports &quot;Message sent&quot; when it hasn't actually sent the message</p> </li> <li><i>perlthanks</i> is a new utility for sending non-bug-reports to the authors and maintainers of Perl. Getting nothing but bug reports can become a bit demoralising. If Perl 5.12 works well for you, please try out <i>perlthanks</i>. It will make the developers smile.</li> <li>Perl's developers have fixed bugs in <i>a2p</i> having to do with the match() operator in list context. Additionally, <i>a2p</i> no longer generates code that uses the $[ variable.</li>
</ul> <h2>Selected Bug Fixes</h2>
<ul> <li>U+0FFFF is now a legal character in regular expressions.</li> <li>pp_qr now always returns a new regexp SV. Resolves RT #69852. <p>Instead of returning a(nother) reference to the (pre-compiled) regexp in the optree, use <b>reg_temp_copy()</b> to create a copy of it, and return a reference to that. This resolves issues about Regexp::DESTROY not being called in a timely fashion (the original bug tracked by RT #69852), as well as bugs related to blessing regexps, and of assigning to regexps, as described in correspondence added to the ticket.</p> <p>It transpires that we also need to undo the <b>SvPVX()</b> sharing when ithreads cloning a Regexp SV, because mother_re is set to NULL, instead of a cloned copy of the mother_re. This change might fix bugs with regexps and threads in certain other situations, but as yet neither tests nor bug reports have indicated any problems, so it might not actually be an edge case that it's possible to reach.</p> </li> <li>Several compilation errors and segfaults when perl was built with &quot;-Dmad&quot; were fixed.</li> <li>Fixes for lexer API changes in 5.11.2 which broke NYTProf's savesrc option.</li> <li>&quot;-t&quot; should only return TRUE for file handles connected to a TTY <p>The Microsoft C version of isatty() returns TRUE for all character mode devices, including the <i>/dev/null</i>-style &quot;nul&quot; device and printers like &quot;lpt1&quot;.</p> </li> <li>Fixed a regression caused by commit fafafbaf which caused a panic during parameter passing [perl #70171]</li> <li>On systems which in-place edits without backup files, -i'*' now works as the documentation says it does [perl #70802]</li> <li>Saving and restoring magic flags no longer loses readonly flag.</li> <li>The malformed syntax &quot;grep EXPR LIST&quot; (note the missing comma) no longer causes abrupt and total failure.</li> <li>Regular expressions compiled with &quot;qr{}&quot; literals properly set &quot;$'&quot; when matching again.</li> <li>Using named subroutines with &quot;sort&quot; should no longer lead to bus errors [perl #71076]</li> <li>Numerous bugfixes catch small issues caused by the recently-added Lexer API.</li> <li>Smart match against @_ sometimes gave false negatives. [perl #71078]</li> <li>$@ may now be assigned a read-only value (without error or busting the stack).</li> <li>&quot;sort&quot; called recursively from within an active comparison subroutine no longer causes a bus error if run multiple times. [perl #71076]</li> <li>Tie::Hash::NamedCapture::* will not abort if passed bad input (RT #71828)</li> <li>@_ and $_ no longer leak under threads (RT #34342 and #41138, also #70602, #70974)</li> <li>&quot;-I&quot; on shebang line now adds directories in front of @INC as documented, and as does &quot;-I&quot; when specified on the command-line.</li> <li>&quot;kill&quot; is now fatal when called on non-numeric process identifiers. Previously, an &quot;undef&quot; process identifier would be interpreted as a request to kill process 0, which would terminate the current process group on POSIX systems. Since process identifiers are always integers, killing a non-numeric process is now fatal.</li> <li>5.10.0 inadvertently disabled an optimisation, which caused a measurable performance drop in list assignment, such as is often used to assign function parameters from @_. The optimisation has been re-instated, and the performance regression fixed. (This fix is also present in 5.10.1)</li> <li>Fixed memory leak on &quot;while (1) { map 1, 1 }&quot; [RT #53038].</li> <li>Some potential coredumps in PerlIO fixed [RT #57322,54828].</li> <li>The debugger now works with lvalue subroutines.</li> <li>The debugger's &quot;m&quot; command was broken on modules that defined constants [RT #61222].</li> <li>&quot;crypt&quot; and string complement could return tainted values for untainted arguments [RT #59998].</li> <li>The &quot;-i&quot;<i>.suffix</i> command-line switch now recreates the file using restricted permissions, before changing its mode to match the original file. This eliminates a potential race condition [RT #60904].</li> <li>On some Unix systems, the value in $? would not have the top bit set (&quot;$? &amp; 128&quot;) even if the child core dumped.</li> <li>Under some circumstances, $^R could incorrectly become undefined [RT #57042].</li> <li>In the XS API, various hash functions, when passed a pre-computed hash where the key is UTF-8, might result in an incorrect lookup.</li> <li>XS code including <i>XSUB.h</i> before <i>perl.h</i> gave a compile-time error [RT #57176].</li> <li>&quot;$object-&gt;isa('Foo')&quot; would report false if the package &quot;Foo&quot; didn't exist, even if the object's @ISA contained &quot;Foo&quot;.</li> <li>Various bugs in the new-to 5.10.0 mro code, triggered by manipulating @ISA, have been found and fixed.</li> <li>Bitwise operations on references could crash the interpreter, e.g. &quot;$x=\$y; $x |= &quot;foo&quot;&quot; [RT #54956].</li> <li>Patterns including alternation might be sensitive to the internal UTF-8 representation, e.g.  <pre>    my $byte = chr(192);
    my $utf8 = chr(192); utf8::upgrade($utf8);
    $utf8 =~ /$byte|X}/i;       # failed in 5.10.0
    </pre> </li> <li>Within UTF8-encoded Perl source files (i.e. where &quot;use utf8&quot; is in effect), double-quoted literal strings could be corrupted where a &quot;\xNN&quot;, &quot;\0NNN&quot; or &quot;\N{}&quot; is followed by a literal character with ordinal value greater than 255 [RT #59908].</li> <li>&quot;B::Deparse&quot; failed to correctly deparse various constructs: &quot;readpipe STRING&quot; [RT #62428], CORE::require(STRING) [RT #62488], &quot;sub foo(_)&quot; [RT #62484].</li> <li>Using &quot;setpgrp&quot; with no arguments could corrupt the perl stack.</li> <li>The block form of &quot;eval&quot; is now specifically trappable by &quot;Safe&quot; and &quot;ops&quot;. Previously it was erroneously treated like string &quot;eval&quot;.</li> <li>In 5.10.0, the two characters &quot;[~&quot; were sometimes parsed as the smart match operator (&quot;~~&quot;) [RT #63854].</li> <li>In 5.10.0, the &quot;*&quot; quantifier in patterns was sometimes treated as &quot;{0,32767}&quot; [RT #60034, #60464]. For example, this match would fail:  <pre>    (&quot;ab&quot; x 32768) =~ /^(ab)*$/
    </pre> </li> <li>&quot;shmget&quot; was limited to a 32 bit segment size on a 64 bit OS [RT #63924].</li> <li>Using &quot;next&quot; or &quot;last&quot; to exit a &quot;given&quot; block no longer produces a spurious warning like the following:  <pre>    Exiting given via last at foo.pl line 123
    </pre> </li> <li>Assigning a format to a glob could corrupt the format; e.g.:  <pre>     *bar=*foo{FORMAT}; # foo format now bad
    </pre> </li> <li>Attempting to coerce a typeglob to a string or number could cause an assertion failure. The correct error message is now generated, &quot;Can't coerce GLOB to <i>$type</i>&quot;.</li> <li>Under &quot;use filetest 'access'&quot;, &quot;-x&quot; was using the wrong access mode. This has been fixed [RT #49003].</li> <li>&quot;length&quot; on a tied scalar that returned a Unicode value would not be correct the first time. This has been fixed.</li> <li>Using an array &quot;tie&quot; inside in array &quot;tie&quot; could SEGV. This has been fixed. [RT #51636]</li> <li>A race condition inside PerlIOStdio_close() has been identified and fixed. This used to cause various threading issues, including SEGVs.</li> <li>In &quot;unpack&quot;, the use of &quot;()&quot; groups in scalar context was internally placing a list on the interpreter's stack, which manifested in various ways, including SEGVs. This is now fixed [RT #50256].</li> <li>Magic was called twice in &quot;substr&quot;, &quot;\&amp;$x&quot;, &quot;tie $x, $m&quot; and &quot;chop&quot;. These have all been fixed.</li> <li>A 5.10.0 optimisation to clear the temporary stack within the implicit loop of &quot;s///ge&quot; has been reverted, as it turned out to be the cause of obscure bugs in seemingly unrelated parts of the interpreter [commit ef0d4e17921ee3de].</li> <li>The line numbers for warnings inside &quot;elsif&quot; are now correct.</li> <li>The &quot;..&quot; operator now works correctly with ranges whose ends are at or close to the values of the smallest and largest integers.</li> <li>&quot;binmode STDIN, ':raw'&quot; could lead to segmentation faults on some platforms. This has been fixed [RT #54828].</li> <li>An off-by-one error meant that &quot;index $str, ...&quot; was effectively being executed as &quot;index &quot;$str\0&quot;, ...&quot;. This has been fixed [RT #53746].</li> <li>Various leaks associated with named captures in regexes have been fixed [RT #57024].</li> <li>A weak reference to a hash would leak. This was affecting &quot;DBI&quot; [RT #56908].</li> <li>Using (?|) in a regex could cause a segfault [RT #59734].</li> <li>Use of a UTF-8 &quot;tr//&quot; within a closure could cause a segfault [RT #61520].</li> <li>Calling Perl_sv_chop() or otherwise upgrading an SV could result in an unaligned 64-bit access on the SPARC architecture [RT #60574].</li> <li>In the 5.10.0 release, &quot;inc_version_list&quot; would incorrectly list &quot;5.10.*&quot; after &quot;5.8.*&quot;; this affected the @INC search order [RT #67628].</li> <li>In 5.10.0, &quot;pack &quot;a*&quot;, $tainted_value&quot; returned a non-tainted value [RT #52552].</li> <li>In 5.10.0, &quot;printf&quot; and &quot;sprintf&quot; could produce the fatal error &quot;panic: utf8_mg_pos_cache_update&quot; when printing UTF-8 strings [RT #62666].</li> <li>In the 5.10.0 release, a dynamically created &quot;AUTOLOAD&quot; method might be missed (method cache issue) [RT #60220,60232].</li> <li>In the 5.10.0 release, a combination of &quot;use feature&quot; and &quot;//ee&quot; could cause a memory leak [RT #63110].</li> <li>&quot;-C&quot; on the shebang (&quot;#!&quot;) line is once more permitted if it is also specified on the command line. &quot;-C&quot; on the shebang line used to be a silent no-op <i>if</i> it was not also on the command line, so perl 5.10.0 disallowed it, which broke some scripts. Now perl checks whether it is also on the command line and only dies if it is not [RT #67880].</li> <li>In 5.10.0, certain types of re-entrant regular expression could crash, or cause the following assertion failure [RT #60508]:  <pre>    Assertion rx-&gt;sublen &gt;= (s - rx-&gt;subbeg) + i failed
    </pre> </li> <li>Perl now includes previously missing files from the Unicode Character Database.</li> <li>Perl now honors &quot;TMPDIR&quot; when opening an anonymous temporary file.</li>
</ul> <h2>Platform Specific Changes</h2>
<p>Perl is incredibly portable. In general, if a platform has a C compiler, someone has ported Perl to it (or will soon). We're happy to announce that Perl 5.12 includes support for several new platforms. At the same time, it's time to bid farewell to some (very) old friends.</p> <h3>New Platforms</h3>
<dl> 
<dt>Haiku</dt> 
<dd>Perl's developers have merged patches from Haiku's maintainers. Perl should now build on Haiku.</dd> 
<dt>MirOS BSD</dt> 
<dd>Perl should now build on MirOS BSD.</dd>
</dl> <h3>Discontinued Platforms</h3>
<dl> 
<dt>Domain/OS</dt> 
 
<dt>MiNT</dt> 
 
<dt>Tenon MachTen</dt> 

</dl> <h3>Updated Platforms</h3>
<dl> 
<dt>AIX</dt> 

</dl> <ul> <li>Removed <i>libbsd</i> for AIX 5L and 6.1. Only flock() was used from <i>libbsd</i>.</li> <li>Removed <i>libgdbm</i> for AIX 5L and 6.1 if <i>libgdbm</i> &lt; 1.8.3-5 is installed. The <i>libgdbm</i> is delivered as an optional package with the AIX Toolbox. Unfortunately the versions below 1.8.3-5 are broken.</li> <li>Hints changes mean that AIX 4.2 should work again.</li>
</ul> 
<dl> 
<dt>Cygwin</dt> 

</dl> <ul> <li>Perl now supports IPv6 on Cygwin 1.7 and newer.</li> <li>On Cygwin we now strip the last number from the DLL. This has been the behaviour in the cygwin.com build for years. The hints files have been updated.</li>
</ul> 
<dl> 
<dt>Darwin (Mac OS X)</dt> 

</dl> <ul> <li>Skip testing the be_BY.CP1131 locale on Darwin 10 (Mac OS X 10.6), as it's still buggy.</li> <li>Correct infelicities in the regexp used to identify buggy locales on Darwin 8 and 9 (Mac OS X 10.4 and 10.5, respectively).</li>
</ul> 
<dl> 
<dt>DragonFly BSD</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Fix thread library selection [perl #69686]</dd>
</dl> 
<dl> 
<dt>FreeBSD</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The hints files now identify the correct threading libraries on FreeBSD 7 and later.</dd>
</dl> 
<dl> 
<dt>Irix</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>We now work around a bizarre preprocessor bug in the Irix 6.5 compiler: &quot;cc -E -&quot; unfortunately goes into K&amp;R mode, but &quot;cc -E file.c&quot; doesn't.</dd>
</dl> 
<dl> 
<dt>NetBSD</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Hints now supports versions 5.*.</dd>
</dl> 
<dl> 
<dt>OpenVMS</dt> 

</dl> <ul> <li>&quot;-UDEBUGGING&quot; is now the default on VMS. <p>Like it has been everywhere else for ages and ages. Also make command-line selection of -UDEBUGGING and -DDEBUGGING work in configure.com; before the only way to turn it off was by saying no in answer to the interactive question.</p> </li> <li>The default pipe buffer size on VMS has been updated to 8192 on 64-bit systems.</li> <li>Reads from the in-memory temporary files of &quot;PerlIO::scalar&quot; used to fail if $/ was set to a numeric reference (to indicate record-style reads). This is now fixed.</li> <li>VMS now supports &quot;getgrgid&quot;.</li> <li>Many improvements and cleanups have been made to the VMS file name handling and conversion code.</li> <li>Enabling the &quot;PERL_VMS_POSIX_EXIT&quot; logical name now encodes a POSIX exit status in a VMS condition value for better interaction with GNV's bash shell and other utilities that depend on POSIX exit values. See &quot;$?&quot; in perlvms for details.</li> <li>&quot;File::Copy&quot; now detects Unix compatibility mode on VMS.</li>
</ul> 
<dl> 
<dt>Stratus VOS</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Various changes from Stratus have been merged in.</dd>
</dl> 
<dl> 
<dt>Symbian</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>There is now support for Symbian S60 3.2 SDK and S60 5.0 SDK.</dd>
</dl> 
<dl> 
<dt>Windows</dt> 

</dl> <ul> <li>Perl 5.12 supports Windows 2000 and later. The supporting code for legacy versions of Windows is still included, but will be removed during the next development cycle.</li> <li>Initial support for building Perl with MinGW-w64 is now available.</li> <li><i>perl.exe</i> now includes a manifest resource to specify the &quot;trustInfo&quot; settings for Windows Vista and later. Without this setting Windows would treat <i>perl.exe</i> as a legacy application and apply various heuristics like redirecting access to protected file system areas (like the &quot;Program Files&quot; folder) to the users &quot;VirtualStore&quot; instead of generating a proper &quot;permission denied&quot; error. <p>The manifest resource also requests the Microsoft Common-Controls version 6.0 (themed controls introduced in Windows XP). Check out the Win32::VisualStyles module on CPAN to switch back to old style unthemed controls for legacy applications.</p> </li> <li>The &quot;-t&quot; filetest operator now only returns true if the filehandle is connected to a console window. In previous versions of Perl it would return true for all character mode devices, including <i>NUL</i> and <i>LPT1</i>.</li> <li>The &quot;-p&quot; filetest operator now works correctly, and the Fcntl::S_IFIFO constant is defined when Perl is compiled with Microsoft Visual C. In previous Perl versions &quot;-p&quot; always returned a false value, and the Fcntl::S_IFIFO constant was not defined. <p>This bug is specific to Microsoft Visual C and never affected Perl binaries built with MinGW.</p> </li> <li>The socket error codes are now more widely supported: The POSIX module will define the symbolic names, like POSIX::EWOULDBLOCK, and stringification of socket error codes in $! works as well now;  <pre>  C:\&gt;perl -MPOSIX -E &quot;$!=POSIX::EWOULDBLOCK; say $!&quot;
  A non-blocking socket operation could not be completed immediately.
    </pre> </li> <li><b>flock()</b> will now set sensible error codes in $!. Previous Perl versions copied the value of $^E into $!, which caused much confusion.</li> <li><b>select()</b> now supports all empty &quot;fd_set&quot;s more correctly.</li> <li>'.\foo' and '..\foo' were treated differently than './foo' and '../foo' by &quot;do&quot; and &quot;require&quot; [RT #63492].</li> <li>Improved message window handling means that &quot;alarm&quot; and &quot;kill&quot; messages will no longer be dropped under race conditions.</li> <li>Various bits of Perl's build infrastructure are no longer converted to win32 line endings at release time. If this hurts you, please report the problem with the perlbug program included with perl.</li>
</ul>  <h2>Known Problems</h2>
<p>This is a list of some significant unfixed bugs, which are regressions from either 5.10.x or 5.8.x.</p>
<ul> <li>Some CPANPLUS tests may fail if there is a functioning file <i>../../cpanp-run-perl</i> outside your build directory. The failure shouldn't imply there's a problem with the actual functional software. The bug is already fixed in [RT #74188] and is scheduled for inclusion in perl-v5.12.1.</li> <li>&quot;List::Util::first&quot; misbehaves in the presence of a lexical $_ (typically introduced by &quot;my $_&quot; or implicitly by &quot;given&quot;). The variable which gets set for each iteration is the package variable $_, not the lexical $_ [RT #67694]. <p>A similar issue may occur in other modules that provide functions which take a block as their first argument, like</p>  <pre>    foo { ... $_ ...} list
    </pre> </li> <li>Some regexes may run much more slowly when run in a child thread compared with the thread the pattern was compiled into [RT #55600].</li> <li>Things like &quot;&quot;\N{LATIN SMALL LIGATURE FF}&quot; =~ /\N{LATIN SMALL LETTER F}+/&quot; will appear to hang as they get into a very long running loop [RT #72998].</li> <li>Several porters have reported mysterious crashes when Perl's entire test suite is run after a build on certain Windows 2000 systems. When run by hand, the individual tests reportedly work fine.</li>
</ul> <h2>Errata</h2>
<dl> 
<dt>•</dt> 
<dd>This one is actually a change introduced in 5.10.0, but it was missed from that release's perldelta, so it is mentioned here instead. <p>A bugfix related to the handling of the &quot;/m&quot; modifier and &quot;qr&quot; resulted in a change of behaviour between 5.8.x and 5.10.0:</p>  <pre>    # matches in 5.8.x, doesn't match in 5.10.0
    $re = qr/^bar/; &quot;foo\nbar&quot; =~ /$re/m;
    </pre> </dd>
</dl> <h2>Acknowledgements</h2>
<p>Perl 5.12.0 represents approximately two years of development since Perl 5.10.0 and contains over 750,000 lines of changes across over 3,000 files from over 200 authors and committers.</p>
<p>Perl continues to flourish into its third decade thanks to a vibrant community of users and developers. The following people are known to have contributed the improvements that became Perl 5.12.0:</p>
<p>Aaron Crane, Abe Timmerman, Abhijit Menon-Sen, Abigail, Adam Russell, Adriano Ferreira, Ævar Arnfjörð Bjarmason, Alan Grover, Alexandr Ciornii, Alex Davies, Alex Vandiver, Andreas Koenig, Andrew Rodland, andrew@sundale.net, Andy Armstrong, Andy Dougherty, Jose AUGUSTE-ETIENNE, Benjamin Smith, Ben Morrow, bharanee rathna, Bo Borgerson, Bo Lindbergh, Brad Gilbert, Bram, Brendan O'Dea, brian d foy, Charles Bailey, Chip Salzenberg, Chris 'BinGOs' Williams, Christoph Lamprecht, Chris Williams, chromatic, Claes Jakobsson, Craig A. Berry, Dan Dascalescu, Daniel Frederick Crisman, Daniel M. Quinlan, Dan Jacobson, Dan Kogai, Dave Mitchell, Dave Rolsky, David Cantrell, David Dick, David Golden, David Mitchell, David M. Syzdek, David Nicol, David Wheeler, Dennis Kaarsemaker, Dintelmann, Peter, Dominic Dunlop, Dr.Ruud, Duke Leto, Enrico Sorcinelli, Eric Brine, Father Chrysostomos, Florian Ragwitz, Frank Wiegand, Gabor Szabo, Gene Sullivan, Geoffrey T. Dairiki, George Greer, Gerard Goossen, Gisle Aas, Goro Fuji, Graham Barr, Green, Paul, Hans Dieter Pearcey, Harmen, H. Merijn Brand, Hugo van der Sanden, Ian Goodacre, Igor Sutton, Ingo Weinhold, James Bence, James Mastros, Jan Dubois, Jari Aalto, Jarkko Hietaniemi, Jay Hannah, Jerry Hedden, Jesse Vincent, Jim Cromie, Jody Belka, John E. Malmberg, John Malmberg, John Peacock, John Peacock via RT, John P. Linderman, John Wright, Josh ben Jore, Jos I. Boumans, Karl Williamson, Kenichi Ishigaki, Ken Williams, Kevin Brintnall, Kevin Ryde, Kurt Starsinic, Leon Brocard, Lubomir Rintel, Luke Ross, Marcel Grünauer, Marcus Holland-Moritz, Mark Jason Dominus, Marko Asplund, Martin Hasch, Mashrab Kuvatov, Matt Kraai, Matt S Trout, Max Maischein, Michael Breen, Michael Cartmell, Michael G Schwern, Michael Witten, Mike Giroux, Milosz Tanski, Moritz Lenz, Nicholas Clark, Nick Cleaton, Niko Tyni, Offer Kaye, Osvaldo Villalon, Paul Fenwick, Paul Gaborit, Paul Green, Paul Johnson, Paul Marquess, Philip Hazel, Philippe Bruhat, Rafael Garcia-Suarez, Rainer Tammer, Rajesh Mandalemula, Reini Urban, Renée Bäcker, Ricardo Signes, Ricardo SIGNES, Richard Foley, Rich Rauenzahn, Rick Delaney, Risto Kankkunen, Robert May, Roberto C. Sanchez, Robin Barker, SADAHIRO Tomoyuki, Salvador Ortiz Garcia, Sam Vilain, Scott Lanning, Sébastien Aperghis-Tramoni, Sérgio Durigan Júnior, Shlomi Fish, Simon 'corecode' Schubert, Sisyphus, Slaven Rezic, Smylers, Steffen Müller, Steffen Ullrich, Stepan Kasal, Steve Hay, Steven Schubiger, Steve Peters, Tels, The Doctor, Tim Bunce, Tim Jenness, Todd Rinaldo, Tom Christiansen, Tom Hukins, Tom Wyant, Tony Cook, Torsten Schoenfeld, Tye McQueen, Vadim Konovalov, Vincent Pit, Hio YAMASHINA, Yasuhiro Matsumoto, Yitzchak Scott-Thoennes, Yuval Kogman, Yves Orton, Zefram, Zsban Ambrus</p>
<p>This is woefully incomplete as it's automatically generated from version control history. In particular, it doesn't include the names of the (very much appreciated) contributors who reported issues in previous versions of Perl that helped make Perl 5.12.0 better. For a more complete list of all of Perl's historical contributors, please see the &quot;AUTHORS&quot; file in the Perl 5.12.0 distribution.</p>
<p>Our &quot;retired&quot; pumpkings Nicholas Clark and Rafael Garcia-Suarez deserve special thanks for their brilliant and substantive ongoing contributions. Nicholas personally authored over 30% of the patches since 5.10.0. Rafael comes in second in patch authorship with 11%, but is first by a long shot in committing patches authored by others, pushing 44% of the commits since 5.10.0 in this category, often after providing considerable coaching to the patch authors. These statistics in no way comprise all of their contributions, but express in shorthand that we couldn't have done it without them.</p>
<p>Many of the changes included in this version originated in the CPAN modules included in Perl's core. We're grateful to the entire CPAN community for helping Perl to flourish.</p> <h2>Reporting Bugs</h2>
<p>If you find what you think is a bug, you might check the articles recently posted to the comp.lang.perl.misc newsgroup and the perl bug database at &lt;http://rt.perl.org/perlbug/&gt;. There may also be information at &lt;http://www.perl.org/&gt;, the Perl Home Page.</p>
<p>If you believe you have an unreported bug, please run the <b>perlbug</b> program included with your release. Be sure to trim your bug down to a tiny but sufficient test case. Your bug report, along with the output of &quot;perl -V&quot;, will be sent off to perlbug@perl.org to be analyzed by the Perl porting team.</p>
<p>If the bug you are reporting has security implications, which make it inappropriate to send to a publicly archived mailing list, then please send it to perl5-security-report@perl.org. This points to a closed subscription unarchived mailing list, which includes all the core committers, who will be able to help assess the impact of issues, figure out a resolution, and help co-ordinate the release of patches to mitigate or fix the problem across all platforms on which Perl is supported. Please only use this address for security issues in the Perl core, not for modules independently distributed on CPAN.</p> <h2>SEE ALSO</h2>
<p>The <i>Changes</i> file for an explanation of how to view exhaustive details on what changed.</p>
<p>The <i>INSTALL</i> file for how to build Perl.</p>
<p>The <i>README</i> file for general stuff.</p>
<p>The <i>Artistic</i> and <i>Copying</i> files for copyright information.</p>
<p>&lt;http://dev.perl.org/perl5/errata.html&gt; for a list of issues found after this release, as well as a list of CPAN modules known to be incompatible with this release.</p>
