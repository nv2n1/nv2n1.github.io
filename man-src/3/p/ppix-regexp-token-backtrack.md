---
title: "PPIx::Regexp::Token::Backtrack(3)"
name: "ppix-regexp-token-backtrack"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-token-backtrack/"
description: "PPIx::Regexp::Token::Backtrack – Represent backtrack control."
---

<p>PPIx::Regexp::Token::Backtrack – Represent backtrack control.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(*ACCEPT)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Token::Backtrack&quot; is a PPIx::Regexp::Token.</p>
<p>&quot;PPIx::Regexp::Token::Backtrack&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents one of the backtrack controls.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h3>arg</h3>
<p>This method returns the backtrack control argument specified by the element. This is the text after the first colon (':'), or the empty string ('') if none was specified.</p> <h3>verb</h3>
<p>This method returns the backtrack control verb represented by the element. This is the text up to but not including the first colon (':') if any. If the element specifies '' or &quot;'F&quot;&quot;, this method will return 'MARK' or 'FAIL', respectively.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
