---
title: "PPIx::Regexp::Structure::NamedCapture(3)"
name: "ppix-regexp-structure-namedcapture"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-namedcapture/"
description: "PPIx::Regexp::Structure::NamedCapture – Represent a named capture"
---

<p>PPIx::Regexp::Structure::NamedCapture – Represent a named capture</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(?&lt;foo&gt;foo)}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::NamedCapture&quot; is a PPIx::Regexp::Structure::Capture.</p>
<p>&quot;PPIx::Regexp::Structure::NamedCapture&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents a named capture. Its content will be something like one of the following:</p>

<pre> (?&lt;NAME&gt; ... )
 (?'NAME' ... )
 (?P&lt;NAME&gt; ... )
</pre> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>name</h3>
<pre> my $name = $element-&gt;name();
</pre>
<p>This method returns the name of the capture.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
