---
title: "PPIx::Regexp::Structure::RegexSet(3)"
name: "ppix-regexp-structure-regexset"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-regexset/"
description: "PPIx::Regexp::Structure::RegexSet – Represent a regexp character set"
---

<p>PPIx::Regexp::Structure::RegexSet – Represent a regexp character set</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(?[ \w - [fox] ])}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::RegexSet&quot; is a PPIx::Regexp::Structure.</p>
<p>&quot;PPIx::Regexp::Structure::RegexSet&quot; has no descendants.</p> <h2>RESTRICTION</h2>
<p>When running under Perl 5.6, the extended white space characters are not recognized as white space.</p> <h2>DESCRIPTION</h2>
<p>This class represents a regex character set.</p>
<p>These were introduced in Perl 5.17.8, and documented as experimental and subject to change. If changes introduced in Perl result in changes in the way &quot;PPIx::Regexp&quot; parses the regular expression, &quot;PPIx::Regexp&quot; will track the change, even if they are incompatible with the previous parse. If this functionality is retracted and the syntax used for something else, &quot;PPIx::Regexp&quot; will forget completely about regex character sets.</p>
<p>At some point, the documentation started calling these &quot;Extended Bracketed Character Classes&quot;, and documenting them in perlrecharclass.</p> <h2>METHODS</h2>
<p>This class supports no public methods over and above those supported by the superclasses.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2013-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
