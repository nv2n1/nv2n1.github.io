---
title: "Verilog::Std(3)"
name: "verilog-std"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-std/"
description: "Verilog::Std – SystemVerilog Built-in std Package Definition"
---

<p>Verilog::Std – SystemVerilog Built-in std Package Definition</p> <h2>SYNOPSIS</h2>
<p>Internally used by Verilog::SigParser, etc.</p><pre><code>   use Verilog::Std;
   print Verilog::Std::std;</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::Std contains the built-in &quot;std&quot; package required by the SystemVerilog standard.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>std({<i>standard</i>})</dt> 
<dd>Return the definition of the std package. Optionally pass the language standard, defaulting to what Verilog::Language::language_standard returns if unspecified.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2009-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl</p>
