---
title: "Perl::Critic::Policy::Community::DeprecatedFeatures(3)"
name: "perl-critic-policy-community-deprecatedfeatures"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-community-deprecatedfeatures/"
description: "Perl::Critic::Policy::Community::DeprecatedFeatures – Avoid features that have been deprecated or removed from Perl"
---

<p>Perl::Critic::Policy::Community::DeprecatedFeatures – Avoid features that have been deprecated or removed from Perl</p> <h2>DESCRIPTION</h2>
<p>While Perl::Critic::Policy::Community::StrictWarnings will expose usage of deprecated or removed features when a modern perl is used, this policy will detect such features in use regardless of perl version, to assist in keeping your code modern and forward-compatible.</p> <h2>FEATURES</h2> <h3>:=</h3>
<p>Because the whitespace between an attribute list and assignment operator is not significant, it was possible to specify assignment to a variable with an empty attribute list with a construction like &quot;my $foo := 'bar'&quot;. This is deprecated in perl v5.12.0 to allow the possibility of a future &quot;:=&quot; operator. Avoid the issue by either putting whitespace between the &quot;:&quot; and &quot;=&quot; characters or simply omitting the empty attribute list.</p> <h3>$[</h3>
<p>The magic &quot;$[&quot; in perlvar variable was used in very old perls to determine the index of the first element of arrays or the first character in substrings, and also allow modifying this value. It was discouraged from the start of Perl 5, its functionality changed in v5.10.0, deprecated in v5.12.0, re-implemented as arybase.pm in v5.16.0, and it is essentially a synonym for 0 under &quot;use v5.16&quot; or &quot;no feature &quot;array_base&quot;&quot;. While it is probably a bad idea in general, the modules Array::Base and String::Base can now be used to replace this functionality.</p> <h3>/\C/</h3>
<p>The &quot;\C&quot; regular expression character class would match a single byte of the internal representation of the string, which was dangerous because it violated the logical character abstraction of Perl strings, and substitutions using it could result in malformed UTF-8 sequences. It was deprecated in perl v5.20.0 and removed in perl v5.24.0. Instead, explicitly encode the string to UTF-8 using Encode to examine its UTF-8-encoded byte representation.</p> <h3>?PATTERN?</h3>
<p>The &quot;?PATTERN?&quot; regex match syntax is deprecated in perl v5.14.0 and removed in perl v5.22.0. Use &quot;m?PATTERN?&quot; instead.</p> <h3>autoderef</h3>
<p>An experimental feature was introduced in perl v5.14.0 to allow calling various builtin functions (which operate on arrays or hashes) on a reference, which would automatically dereference the operand. This led to ambiguity when passed objects that overload both array and hash dereferencing, and so was removed in perl v5.24.0. Instead, explicitly dereference the reference when calling these functions. The functions affected are &quot;each&quot;, &quot;keys&quot;, &quot;pop&quot;, &quot;push&quot;, &quot;shift&quot;, &quot;splice&quot;, &quot;unshift&quot;, and &quot;values&quot;.</p> <h3>Bare here-doc</h3>
<p>Using &quot; &lt;&lt; &quot; to initiate a here-doc would create it with an empty terminator, similar to &quot; &lt;&lt;'' &quot;, so the here-doc would terminate on the next empty line. Omitting the quoted empty string has been deprecated since perl 5, and is a fatal error in perl v5.28.0.</p> <h3>chdir('')</h3>
<p>Passing an empty string or &quot;undef&quot; to chdir() would change to the home directory, but this usage is deprecated in perl v5.8.0 and throws an error in perl v5.24.0. Instead, call chdir() with no arguments for this behavior.</p> <h3>defined on array/hash</h3>
<p>Using the function defined() on an array or hash probably does not do what you expected, and is deprecated in perl v5.6.2 and throws a fatal error in perl v5.22.0. To check if an array or hash is non-empty, test if it has elements.</p>

<pre> if (@foo) { ... }
 if (keys %bar) { ... }
</pre> <h3>do SUBROUTINE(LIST)</h3>
<p>This form of &quot;do&quot; to call a subroutine has been deprecated since perl 5, and is removed in perl v5.20.0.</p> <h3>NBSP in \N{...}</h3>
<p>Use of the &quot;no-break space&quot; character in character names is deprecated in perl v5.22.0 and an error in perl v5.26.0.</p> <h3>POSIX character functions</h3>
<p>Several character matching functions in POSIX.pm are deprecated in perl v5.20.0. See the POSIX documentation for more details. Most uses of these functions can be replaced with appropriate regex matches.</p>

<pre> isalnum, isalpha, iscntrl, isdigit, isgraph, islower, isprint, ispunct, isspace, issuper, isxdigit
</pre> <h3><b>POSIX::tmpnam()</b></h3>
<p>The tmpnam() function from POSIX.pm is deprecated in perl v5.22.0 and removed in perl v5.26.0. Use File::Temp instead.</p> <h3>qw(...) as parentheses</h3>
<p>Literal parentheses are required for certain statements such as a &quot;for my $foo (...) { ... }&quot; construct. Using a qw(...) list literal without surrounding parentheses in this syntax is deprecated in perl v5.14.0 and a syntax error in perl v5.18.0. Wrap the literal in parentheses: &quot;for my $foo (qw(...)) { ... }&quot;.</p> <h3>require ::Foo::Bar</h3>
<p>A bareword &quot;require&quot; (or &quot;use&quot;) starting with a double colon would inadvertently translate to a path starting with &quot;/&quot;. Starting in perl v5.26.0, this is a fatal error.</p> <h3>UNIVERSAL-&gt;<b>import()</b></h3>
<p>The method &quot;UNIVERSAL-&gt;import()&quot; and similarly passing import arguments to &quot;use UNIVERSAL&quot; is deprecated in perl v5.12.0 and throws a fatal error in perl v5.22.0. Calling &quot;use UNIVERSAL&quot; with no arguments is not an error, but serves no purpose.</p> <h2>AFFILIATION</h2>
<p>This policy is part of Perl::Critic::Community.</p> <h2>CONFIGURATION</h2>
<p>This policy is not configurable except for the standard options.</p> <h2>CAVEATS</h2>
<p>This policy is incomplete, as many deprecations are difficult to test for statically. It is recommended to use perlbrew or perl-build to test your code under newer versions of Perl, with &quot;warnings&quot; enabled.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic</p>
