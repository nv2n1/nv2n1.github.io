---
title: "PPIx::Regexp::Token::Interpolation(3)"
name: "ppix-regexp-token-interpolation"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-interpolation/"
description: "PPIx::Regexp::Token::Interpolation – Represent an interpolation in the PPIx::Regexp package."
---

<p>PPIx::Regexp::Token::Interpolation – Represent an interpolation in the PPIx::Regexp package.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new('qr{$foo}smx')-&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Interpolation&quot; is a PPIx::Regexp::Token::Code.</p>
<p>&quot;PPIx::Regexp::Token::Interpolation&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents a variable interpolation into a regular expression. In the &quot;SYNOPSIS&quot; the $foo would be represented by an object of this class.</p> <h3>Incompatible Change: Parse of '@{[ ... ]}'</h3>
<p>In versions 0.083 and earlier, '@{[ ... ]}' parsed as a member of this class. In 0.084 and later, it parses as a member of &quot;PPIx::Regexp::Token::Code&quot;. This more accurately reflects the actual contents of the token, and enables the recognition of the full range of postfix dereference operators for versioning purposes, not just those valid in interpolations.</p> <h2>METHODS</h2>
<p>This class provides the following public methods beyond those provided by its superclass.</p> <h3>is_matcher</h3>
<p>This method returns &quot;undef&quot; because a static analysis can not in general tell whether a piece of code matches anything.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
