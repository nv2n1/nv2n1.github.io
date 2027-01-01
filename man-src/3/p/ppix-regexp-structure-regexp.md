---
title: "PPIx::Regexp::Structure::Regexp(3)"
name: "ppix-regexp-structure-regexp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-regexp/"
description: "PPIx::Regexp::Structure::Regexp – Represent the top-level regular expression"
---

<p>PPIx::Regexp::Structure::Regexp – Represent the top-level regular expression</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Regexp&quot; is a PPIx::Regexp::Structure::Main.</p>
<p>&quot;PPIx::Regexp::Structure::Regexp&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents the top-level regular expression. In the example given in the &quot;SYNOPSIS&quot;, the &quot;{foo}&quot; will be represented by this class.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>capture_names</h3>
<pre> foreach my $name ( $re-&gt;capture_names() ) {
     print &quot;Capture name '$name'\n&quot;;
 }
</pre>
<p>This method returns the capture names found in the regular expression.</p> <h3>max_capture_number</h3>
<pre> print &quot;Highest used capture number &quot;,
     $re-&gt;max_capture_number(), &quot;\n&quot;;
</pre>
<p>This method returns the highest capture number used by the regular expression. If there are no captures, the return will be 0.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
