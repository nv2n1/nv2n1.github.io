---
title: "PPIx::Regexp::Structure::Main(3)"
name: "ppix-regexp-structure-main"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-main/"
description: "PPIx::Regexp::Structure::Main – Represent a regular expression proper, or a substitution"
---

<p>PPIx::Regexp::Structure::Main – Represent a regular expression proper, or a substitution</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Main&quot; is a PPIx::Regexp::Structure.</p>
<p>&quot;PPIx::Regexp::Structure::Main&quot; is the parent of PPIx::Regexp::Structure::Regexp and PPIx::Regexp::Structure::Replacement.</p> <h2>DESCRIPTION</h2>
<p>This abstract class represents one of the top-level structures in the expression. Both PPIx::Regexp::Structure::Regexp and PPIx::Regexp::Structure::Replacement are derived from it.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>delimiters</h3>
<p>This method returns a string representing the delimiters of a regular expression or substitution string. In the case of something like &quot;s/foo/bar/&quot;, it will return '//' for both the regular expression and the replacement.</p> <h3>interpolates</h3>
<p>This method returns true if the regular expression or replacement interpolates, and false otherwise. All it really does is to check whether the ending delimiter is a single quote.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
