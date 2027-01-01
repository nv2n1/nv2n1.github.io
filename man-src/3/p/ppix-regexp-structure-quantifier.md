---
title: "PPIx::Regexp::Structure::Quantifier(3)"
name: "ppix-regexp-structure-quantifier"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-quantifier/"
description: "PPIx::Regexp::Structure::Quantifier – Represent curly bracket quantifiers"
---

<p>PPIx::Regexp::Structure::Quantifier – Represent curly bracket quantifiers</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{fo{2,}}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Quantifier&quot; is a PPIx::Regexp::Structure.</p>
<p>&quot;PPIx::Regexp::Structure::Quantifier&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents curly bracket quantifiers such as &quot;{3}&quot;, &quot;{3,}&quot; and &quot;{3,5}&quot;. The contents are left as literals or interpolations.</p>
<p><b>Note</b> that if they occur inside a variable-length look-behind, quantifiers with different low and high limits (such as '{1,3}' imply a minimum Perl version of 5.29.9. Quantifiers specifying more than 255 characters are regarded as parse errors and reblessed into the unknown structure.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
