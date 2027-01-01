---
title: "PPIx::Regexp::Structure::Replacement(3)"
name: "ppix-regexp-structure-replacement"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-replacement/"
description: "PPIx::Regexp::Structure::Replacement – Represent the replacement in s///"
---

<p>PPIx::Regexp::Structure::Replacement – Represent the replacement in s///</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 's{foo}{bar}smxg' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Replacement&quot; is a PPIx::Regexp::Structure::Main.</p>
<p>&quot;PPIx::Regexp::Structure::Replacement&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents the replacement in a substitution operation. In the example given in the &quot;SYNOPSIS&quot;, the &quot;{bar}&quot; will be represented by this class.</p>
<p>Note that if the substitution is not bracketed (e.g. &quot;s/foo/bar/g&quot;), this structure will contain no starting delimiter.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
