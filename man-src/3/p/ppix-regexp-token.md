---
title: "PPIx::Regexp::Token(3)"
name: "ppix-regexp-token"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token/"
description: "PPIx::Regexp::Token – Base class for PPIx::Regexp tokens."
---

<p>PPIx::Regexp::Token – Base class for PPIx::Regexp tokens.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}' )-&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token&quot; is a PPIx::Regexp::Element.</p>
<p>&quot;PPIx::Regexp::Token&quot; is the parent of PPIx::Regexp::Token::Assertion, PPIx::Regexp::Token::Backtrack, PPIx::Regexp::Token::CharClass, PPIx::Regexp::Token::Code, PPIx::Regexp::Token::Comment, PPIx::Regexp::Token::Control, PPIx::Regexp::Token::Greediness, PPIx::Regexp::Token::GroupType, PPIx::Regexp::Token::Literal, PPIx::Regexp::Token::Modifier, PPIx::Regexp::Token::NoOp, PPIx::Regexp::Token::Operator, PPIx::Regexp::Token::Quantifier, PPIx::Regexp::Token::Reference, PPIx::Regexp::Token::Structure, PPIx::Regexp::Token::Unknown and PPIx::Regexp::Token::Unmatched.</p> <h2>DESCRIPTION</h2>
<p>This class represents the base of the class hierarchy for tokens in the PPIx::Regexp package.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h3>first_token</h3>
<p>This method returns its invocant.</p> <h3>last_token</h3>
<p>This method returns its invocant.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
