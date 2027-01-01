---
title: "PPIx::Regexp::Structure::Capture(3)"
name: "ppix-regexp-structure-capture"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-capture/"
description: "PPIx::Regexp::Structure::Capture – Represent capture parentheses."
---

<p>PPIx::Regexp::Structure::Capture – Represent capture parentheses.</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(foo)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Capture&quot; is a PPIx::Regexp::Structure.</p>
<p>&quot;PPIx::Regexp::Structure::Capture&quot; is the parent of PPIx::Regexp::Structure::NamedCapture.</p> <h2>DESCRIPTION</h2>
<p>This class represents capture parentheses.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>name</h3>
<pre> my $name = $element-&gt;name();
</pre>
<p>This method returns the name of the capture buffer. Unless the buffer is actually named, this will be &quot;undef&quot;.</p> <h3>number</h3>
<pre> my $number = $element-&gt;number()
</pre>
<p>This method returns the number of the capture buffer. Note that named buffers have numbers also.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
