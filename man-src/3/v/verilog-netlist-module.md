---
title: "Verilog::Netlist::Module(3)"
name: "verilog-netlist-module"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-module/"
description: "Verilog::Netlist::Module – Module within a Verilog Netlist"
---

<p>Verilog::Netlist::Module – Module within a Verilog Netlist</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $module = $netlist-&gt;find_module('modname');
  my $cell = $self-&gt;find_cell('name')
  my $port =  $self-&gt;find_port('name')
  my $net =  $self-&gt;find_net('name')</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::Module object is created by Verilog::Netlist for every module, macromodule, primitive or program in the design.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;cells</dt> 
<dd>Returns list of references to Verilog::Netlist::Cell in the module.</dd> 
<dt>$self-&gt;cells_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Cell in the module.</dd> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;find_port_by_index</dt> 
<dd>Returns the port name associated with the given index. Indexes start at 1 (pin numbers are traditionally counted from pin 1..pin N, not starting at zero. This was probably an unfortunate choice, sorry.)</dd> 
<dt>$self-&gt;is_top</dt> 
<dd>Returns true if the module has no cells referencing it (is at the top of the hierarchy.)</dd> 
<dt>$self-&gt;keyword</dt> 
<dd>Returns the keyword used to declare the module (&quot;module&quot;, &quot;macromodule&quot;, &quot;primitive&quot; or &quot;program&quot;.) It might at first not seem obvious that programs are considered modules, but in most cases they contain the same type of objects so can be handled identically.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The name of the module.</dd> 
<dt>$self-&gt;netlist</dt> 
<dd>Reference to the Verilog::Netlist the module is under.</dd> 
<dt>$self-&gt;nets</dt> 
<dd>Returns list of references to Verilog::Netlist::Net in the module.</dd> 
<dt>$self-&gt;nets_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Net in the module.</dd> 
<dt>$self-&gt;nets_and_ports_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Net and Verilog::Netlist::Port in the module.</dd> 
<dt>$self-&gt;ports</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the module.</dd> 
<dt>$self-&gt;ports_ordered</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the module sorted by pin number.</dd> 
<dt>$self-&gt;ports_sorted</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the module sorted by name.</dd> 
<dt>$self-&gt;statements</dt> 
<dd>Returns list of references to Verilog::Netlist::ContAssign in the module. Other statement types (Always, etc) may also be added to this list in the future.</dd> 
<dt>$self-&gt;statements_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::ContAssign in the module. Other statement types (Always, etc) may also be added to this list in the future.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;find_cell(<i>name</i>)</dt> 
<dd>Returns Verilog::Netlist::Cell matching given name.</dd> 
<dt>$self-&gt;find_port(<i>name</i>)</dt> 
<dd>Returns Verilog::Netlist::Port matching given name.</dd> 
<dt>$self-&gt;find_net(<i>name</i>)</dt> 
<dd>Returns Verilog::Netlist::Net matching given name.</dd> 
<dt>$self-&gt;is_libcell</dt> 
<dd>Returns if module declared inside a `celldefine.</dd> 
<dt>$self-&gt;level</dt> 
<dd>Returns the reverse depth of this module with respect to other modules. Leaf modules (modules with no cells) will be level 1. Modules which instantiate cells of level 1 will be level 2 modules and so forth. See also Netlist's modules_sorted_level.</dd> 
<dt>$self-&gt;lint</dt> 
<dd>Checks the module for errors.</dd> 
<dt>$self-&gt;link</dt> 
<dd>Creates interconnections between this module and other modules.</dd> 
<dt>$self-&gt;modulename_from_filename</dt> 
<dd>Uses a rough algorithm (drop the extension) to convert a filename to the module that is expected to be inside it.</dd> 
<dt>$self-&gt;new_cell</dt> 
<dd>Creates a new Verilog::Netlist::Cell.</dd> 
<dt>$self-&gt;new_port</dt> 
<dd>Creates a new Verilog::Netlist::Port.</dd> 
<dt>$self-&gt;new_net</dt> 
<dd>Creates a new Verilog::Netlist::Net.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this module.</dd> 
<dt>$self-&gt;verilog_text</dt> 
<dd>Returns verilog code which represents this module. Returned as an array that must be joined together to form the final text string. The netlist must be already -&gt;link'ed for this to work correctly.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
