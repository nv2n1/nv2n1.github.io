---
title: "PPIx::Regexp::Structure::Script_Run(3)"
name: "ppix-regexp-structure-script_run"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-structure-script_run/"
description: "PPIx::Regexp::Structure::Script_Run – Represent a script run group"
---

<p>PPIx::Regexp::Structure::Script_Run – Represent a script run group</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{(*script_run:\d)}' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Structure::Script_Run&quot; is a PPIx::Regexp::Structure.</p>
<p>&quot;PPIx::Regexp::Structure::Script_Run&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class represents a script run group. That is, the construction &quot;(+script_run:...)&quot;, &quot;(*script_run:...)&quot;, or &quot;(*sr:...)&quot;. The first form was added in Perl 5.27.8 but retracted in favor of the second ant third forms (which are equivalent) in Perl 5.27.9.</p>
<p>If this construction does not make it into Perl 5.28, this class will be retracted.</p> <h2>METHODS</h2>
<p>This class provides no public methods beyond those provided by its superclass.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2018-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
