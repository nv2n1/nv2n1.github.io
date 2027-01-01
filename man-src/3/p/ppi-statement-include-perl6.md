---
title: "PPI::Statement::Include::Perl6(3)"
name: "ppi-statement-include-perl6"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-statement-include-perl6/"
description: "PPI::Statement::Include::Perl6 – Inline Perl 6 file section"
---

<p>PPI::Statement::Include::Perl6 – Inline Perl 6 file section</p> <h2>SYNOPSIS</h2>
<pre><code>  use v6-alpha;
  
  grammar My::Grammar {
      ...
  }</code></pre><h2>INHERITANCE</h2>
<pre>  PPI::Statement::Include::Perl6
  isa PPI::Statement::Include
      isa PPI::Statement
          isa PPI::Node
              isa PPI::Element
</pre> <h2>DESCRIPTION</h2>
<p>A &quot;PPI::Statement::Include::Perl6&quot; is a special include statement that indicates the start of a section of Perl 6 code inlined into a regular Perl 5 code file.</p>
<p>The primary purpose of the class is to allow PPI to provide at least basic support for &quot;6 in 5&quot; modules like v6.pm;</p>
<p>Currently, PPI only supports starting a Perl 6 block. It does not currently support changing back to Perl 5 again. Additionally all POD and __DATA__ blocks and __END__ blocks will be included in the Perl 6 string and will not be parsed by PPI.</p> <h3>perl6</h3>
<p>The &quot;perl6&quot; method returns the block of Perl 6 code that is attached to the &quot;use v6...;&quot; command.</p> <h2>TO DO</h2>
<p>- Write specific unit tests for this package</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
