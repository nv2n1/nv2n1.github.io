---
title: "PPIx::Regexp::Token::GroupType(3)"
name: "ppix-regexp-token-grouptype"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-grouptype/"
description: "PPIx::Regexp::Token::GroupType – Represent a grouping parenthesis type."
---

<p>PPIx::Regexp::Token::GroupType – Represent a grouping parenthesis type.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(?i:foo)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::GroupType&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::GroupType&quot; is the parent of PPIx::Regexp::Token::GroupType::Assertion, PPIx::Regexp::Token::GroupType::Atomic_Script_Run, PPIx::Regexp::Token::GroupType::BranchReset, PPIx::Regexp::Token::GroupType::Code, PPIx::Regexp::Token::GroupType::Modifier, PPIx::Regexp::Token::GroupType::NamedCapture, PPIx::Regexp::Token::GroupType::Script_Run, PPIx::Regexp::Token::GroupType::Subexpression and PPIx::Regexp::Token::GroupType::Switch.</p> <h2>DESCRIPTION</h2>
<p>This class represents any of the magic sequences of characters that can follow an open parenthesis. This particular class is intended to be abstract.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h3>__defining_string</h3>
<pre> my $string = $class-&gt;__defining_string();
</pre>
<p>This method is private to the &quot;PPIx-Regexp&quot; package, and is documented for the author's benefit only. It may be changed or revoked without notice.</p>
<p>This method returns an array of strings that define the specific group type. These strings will normally start with '?'.</p>
<p>Optionally, the first returned item may be a hash reference. The only supported key is &quot;{suffix}&quot;, which is a string to be suffixed to each of the regular expressions made by &quot;__make_group_type_matcher()&quot; out of the defining strings, inside a &quot;(?= ... )&quot;, so that it is not included in the match.</p>
<p>This method <b>must</b> be overridden, unless &quot;__make_group_type_matcher()&quot; is. The override <b>must</b> return the same thing each time, since the results of &quot;__make_group_type_matcher()&quot; are cached.</p> <h3>__make_group_type_matcher</h3>
<pre> my $hash_ref = $class-&gt;__make_group_type_matcher();
</pre>
<p>This method is private to the &quot;PPIx-Regexp&quot; package, and is documented for the author's benefit only. It may be changed or revoked without notice.</p>
<p>This method returns a reference to a hash. The keys are regexp delimiter characters which appear in the defining strings for the group type. For each key, the value is a reference to an array of &quot;Regexp&quot; objects, properly escaped for the key character. Key '' provides the regular expressions to be used if the regexp delimiter does not appear in any of the defining strings.</p>
<p>If this method is overridden by the subclass, method &quot;__defining_string()&quot; need not be, unless the overridden &quot;__make_group_type_matcher()&quot; calls &quot;__defining_string()&quot;.</p> <h3>__match_setup</h3>
<pre> $class-&gt;__match_setup( $tokenizer );
</pre>
<p>This method is private to the &quot;PPIx-Regexp&quot; package, and is documented for the author's benefit only. It may be changed or revoked without notice.</p>
<p>This method performs whatever setup is needed once it is determined that the given group type has been detected. This method is called only if the class matched at the current position in the string being parsed. It must perform whatever extra setup is needed for the match. It returns nothing.</p>
<p>This method need not be overridden. The default does nothing.</p> <h3>__setup_class</h3>
<pre> $class-&gt;__setup_class( \%definition, \%opt );
</pre>
<p>This method is private to the &quot;PPIx-Regexp&quot; package, and is documented for the author's benefit only. It may be changed or revoked without notice.</p>
<p>This method uses the %definition hash to create the &quot;__defining_string()&quot;, explain(), perl_version_introduced(), and perl_version_removed() methods for the calling class. Any of these that already exist will <b>not</b> be replaced.</p>
<p>The %definition hash defines all the strings that specify tokens of the invoking class. You can not (unfortunately) use this mechanism if you need a regular expression to recognize a token that belongs to this class. The keys of the %definition hash are strings that specify members of this class. The values are hashes that define the specific member of the class. The following values are supported:</p>
<dl> 
<dt>{expl}</dt> 
<dd>This is the explanation of the element, to be returned by the explain() method.</dd> 
<dt>{intro}</dt> 
<dd>This is the Perl version that introduced the element, as a string. The default is the value of constant MINIMUM_PERL.</dd> 
<dt>{remov}</dt> 
<dd>This is the Perl version that removed the element, as a string. The default is &quot;undef&quot;, meaning that the element is still present in the highest released version of Perl, whether development or production.</dd>
</dl>
<p>The %opt hash is optional, and defaults to the empty hash. It is used, basically, for ad-hocery. The supported keys are:</p>
<dl> 
<dt>{suffix}</dt> 
<dd>If this element is defined, the first element returned by the generated _<b>_defining_string()</b> method is a hash containing this key and value.</dd>
</dl> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
