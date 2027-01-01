---
title: "PPIx::Regexp::Token::Greediness(3)"
name: "ppix-regexp-token-greediness"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-greediness/"
description: "PPIx::Regexp::Token::Greediness – Represent a greediness qualifier."
---

<p>PPIx::Regexp::Token::Greediness – Represent a greediness qualifier.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo*+}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Greediness&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Greediness&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents a greediness qualifier for the preceding quantifier.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>could_be_greediness</h3>
<pre> PPIx::Regexp::Token::Greediness-&gt;could_be_greediness( '?' );
</pre>
<p>This method returns true if the given string could be a greediness indicator; that is, if it is '+' or '?'.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
