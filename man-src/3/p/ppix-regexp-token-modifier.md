---
title: "PPIx::Regexp::Token::Modifier(3)"
name: "ppix-regexp-token-modifier"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-modifier/"
description: "PPIx::Regexp::Token::Modifier – Represent modifiers."
---

<p>PPIx::Regexp::Token::Modifier – Represent modifiers.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><p>The trailing "smx" will be represented by this class.</p><p>This class also represents the whole of things like "(?ismx)". But the modifiers in something like "(?i:foo)" are represented by a PPIx::Regexp::Token::GroupType::Modifier.</p><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Modifier&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Modifier&quot; is the parent of PPIx::Regexp::Token::GroupType::Modifier.</p> <h2>DESCRIPTION</h2>
<p>This class represents modifier characters at the end of the regular expression. For example, in &quot;qr{foo}smx&quot; this class would represent the terminal &quot;smx&quot;.</p> <h3>The &quot;a&quot;, &quot;aa&quot;, &quot;d&quot;, &quot;l&quot;, and &quot;u&quot; modifiers</h3>
<p>The &quot;a&quot;, &quot;aa&quot;, &quot;d&quot;, &quot;l&quot;, and &quot;u&quot; modifiers, introduced starting in Perl 5.13.6, are used to force either Unicode pattern semantics (&quot;u&quot;), locale semantics (&quot;l&quot;) default semantics (&quot;d&quot; the traditional Perl semantics, which can also mean 'dual' since it means Unicode if the string's UTF-8 bit is on, and locale if the UTF-8 bit is off), or restricted default semantics (&quot;a&quot;). These are mutually exclusive, and only one can be asserted at a time. Asserting any of these overrides the inherited value of any of the others. The asserted() method reports as asserted the last one it sees, or none of them if it has seen none.</p>
<p>For example, given &quot;PPIx::Regexp::Token::Modifier&quot; $elem representing the invalid regular expression fragment &quot;(?dul)&quot;, &quot;$elem-&gt;asserted( 'l' )&quot; would return true, but &quot;$elem-&gt;asserted( 'u' )&quot; would return false. Note that &quot;$elem-&gt;negated( 'u' )&quot; would also return false, since &quot;u&quot; is not explicitly negated.</p>
<p>If $elem represented regular expression fragment &quot;(?i)&quot;, &quot;$elem-&gt;asserted( 'd' )&quot; would return false, since even though &quot;d&quot; represents the default behavior it is not explicitly asserted.</p> <h3>The caret (&quot;^&quot;) modifier</h3>
<p>Calling &quot;^&quot; a modifier is a bit of a misnomer. The &quot;(?^...)&quot; construction was introduced in Perl 5.13.6, to prevent the inheritance of modifiers. The documentation calls the caret a shorthand equivalent for &quot;d-imsx&quot;, and that it the way this class handles it.</p>
<p>For example, given &quot;PPIx::Regexp::Token::Modifier&quot; $elem representing regular expression fragment &quot;(?^i)&quot;, &quot;$elem-&gt;asserts( 'd' )&quot; would return true, since in the absence of an explicit &quot;l&quot; or &quot;u&quot; this class considers the &quot;^&quot; to explicitly assert &quot;d&quot;.</p>
<p>The caret handling is complicated by the fact that the 'n' modifier was introduced in 5.21.8, at which point the caret became equivalent to &quot;d-imnsx&quot;. I did not feel I could unconditionally add the &quot;-n&quot; to the expansion of the caret, because that would produce confusing output from methods like <b>explain()</b>. Nor could I make it conditional on the minimum perl version, because that information is not available early enough in the parse. What I did was to expand the caret into &quot;d-imnsx&quot; if and only if 'n' was in effect at some point in the scope in which the modifier was parsed.</p>
<p>Continuing the above example, &quot;$elem-&gt;asserts( 'n' )&quot; and &quot;$elem-&gt;modifier_asserted( 'n' )&quot; would both return false, but &quot;$elem-&gt;negates( 'n' )&quot; would return true if and only if the &quot;/m&quot; modifier has been asserted somewhere before and in-scope from this token. The modifier_asserted( 'n' ) method is inherited from PPIx::Regexp::Element.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>asserts</h3>
<pre> $token-&gt;asserts( 'i' ) and print &quot;token asserts i&quot;;
 foreach ( $token-&gt;asserts() ) { print &quot;token asserts $_\n&quot; }
</pre>
<p>This method returns true if the token explicitly asserts the given modifier. The example would return true for the modifier in &quot;(?i:foo)&quot;, but false for &quot;(?-i:foo)&quot;.</p>
<p>Starting with version 0.036_01, if the argument is a single-character modifier followed by an asterisk (intended as a wild card character), the return is the number of times that modifier appears. In this case an exception will be thrown if you specify a multi-character modifier (e.g. 'ee*').</p>
<p>If called without an argument, or with an undef argument, all modifiers explicitly asserted by this token are returned.</p> <h3>match_semantics</h3>
<pre> my $sem = $token-&gt;match_semantics();
 defined $sem or $sem = 'undefined';
 print &quot;This token has $sem match semantics\n&quot;;
</pre>
<p>This method returns the match semantics asserted by the token, as one of the strings 'a', 'aa', 'd', 'l', or 'u'. If no explicit match semantics are asserted, this method returns &quot;undef&quot;.</p> <h3>modifiers</h3>
<pre> my %mods = $token-&gt;modifiers();
</pre>
<p>Returns all modifiers asserted or negated by this token, and the values set (true for asserted, false for negated). If called in scalar context, returns a reference to a hash containing the values.</p> <h3>negates</h3>
<pre> $token-&gt;negates( 'i' ) and print &quot;token negates i\n&quot;;
 foreach ( $token-&gt;negates() ) { print &quot;token negates $_\n&quot; }
</pre>
<p>This method returns true if the token explicitly negates the given modifier. The example would return true for the modifier in &quot;(?-i:foo)&quot;, but false for &quot;(?i:foo)&quot;.</p>
<p>If called without an argument, or with an undef argument, all modifiers explicitly negated by this token are returned.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
