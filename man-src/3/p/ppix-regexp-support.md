---
title: "PPIx::Regexp::Support(3)"
name: "ppix-regexp-support"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-support/"
description: "PPIx::Regexp::Support – Basis for the PPIx::Regexp support classes"
---

<p>PPIx::Regexp::Support – Basis for the PPIx::Regexp support classes</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Support&quot; is not descended from any other class.</p>
<p>&quot;PPIx::Regexp::Support&quot; is the parent of PPIx::Regexp::Dumper, PPIx::Regexp::Lexer and PPIx::Regexp::Tokenizer.</p> <h2>DESCRIPTION</h2>
<p>This abstract class provides methods for the &quot;PPIx::Regexp&quot; support classes.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>close_bracket</h3>
<p>This method takes as its argument a character. If this character is an open bracket the corresponding close bracket is returned. Otherwise &quot;undef&quot; is returned. Only the ASCII bracket characters are considered brackets: (), {}, [], and &lt;&gt;.</p> <h3>decode</h3>
<p>This method wraps the Encode::decode subroutine. If the object specifies no encoding or <b>encode_available()</b> returns false, this method simply returns its input string.</p> <h3>encode</h3>
<p>This method wraps the Encode::encode subroutine. If the object specifies no encoding or <b>encode_available()</b> returns false, this method simply returns its input string.</p> <h3>encode_available</h3>
<p>This method returns true if the Encode module is available, and false otherwise. If it returns true, the Encode module has actually been loaded.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
