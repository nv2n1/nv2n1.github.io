---
title: "Verilog::Netlist::ContAssign(3)"
name: "verilog-netlist-contassign"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-contassign/"
description: "Verilog::Netlist::ContAssign – ContAssign assignment"
---

<p>Verilog::Netlist::ContAssign – ContAssign assignment</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  foreach my $cont ($module-&gt;statements)
    print $cont-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::ContAssign object is created by Verilog::Netlist for every continuous assignment statement in the current module.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;keyword</dt> 
<dd>Keyword used to declare the assignment. Currently &quot;assign&quot; is the only supported value.</dd> 
<dt>$self-&gt;lhs</dt> 
<dd>Left hand side of the assignment.</dd> 
<dt>$self-&gt;module</dt> 
<dd>Pointer to the module the cell is in.</dd> 
<dt>$self-&gt;netlist</dt> 
<dd>Reference to the Verilog::Netlist the cell is under.</dd> 
<dt>$self-&gt;rhs</dt> 
<dd>Right hand side of the assignment.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this cell.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
