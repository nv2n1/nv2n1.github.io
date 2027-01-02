---
title: "Verilog::Netlist::Cell(3)"
name: "verilog-netlist-cell"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-cell/"
description: "Verilog::Netlist::Cell – Instantiated cell within a Verilog Netlist"
---

<p>Verilog::Netlist::Cell – Instantiated cell within a Verilog Netlist</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $cell = $module-&gt;find_cell('cellname');
  print $cell-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::Cell object is created by Verilog::Netlist for every instantiation in the current module.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;delete</dt> 
<dd>Delete the cell from the module it's under.</dd> 
<dt>$self-&gt;gateprim</dt> 
<dd>True if the cell is a gate primitive instantiation (buf/cmos/etc), but not a UDP.</dd> 
<dt>$self-&gt;module</dt> 
<dd>Pointer to the module the cell is in.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The instantiation name of the cell.</dd> 
<dt>$self-&gt;netlist</dt> 
<dd>Reference to the Verilog::Netlist the cell is under.</dd> 
<dt>$self-&gt;pins</dt> 
<dd>List of Verilog::Netlist::Pin connections for the cell.</dd> 
<dt>$self-&gt;pins_sorted</dt> 
<dd>List of name sorted Verilog::Netlist::Pin connections for the cell.</dd> 
<dt>$self-&gt;range</dt> 
<dd>The range for the cell (e.g. &quot;[1:0]&quot;) or false (i.e. undef or &quot;&quot;) if not ranged.</dd> 
<dt>$self-&gt;submod</dt> 
<dd>Reference to the Verilog::Netlist::Module the cell instantiates. Only valid after the design is linked.</dd> 
<dt>$self-&gt;submodname</dt> 
<dd>The module name the cell instantiates (under the cell).</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;lint</dt> 
<dd>Checks the cell for errors. Normally called by Verilog::Netlist::lint.</dd> 
<dt>$self-&gt;new_pin</dt> 
<dd>Creates a new Verilog::Netlist::Pin connection for this cell.</dd> 
<dt>$self-&gt;pins_sorted</dt> 
<dd>Returns all Verilog::Netlist::Pin connections for this cell.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this cell.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
