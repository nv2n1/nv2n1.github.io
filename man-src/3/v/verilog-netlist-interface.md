---
title: "Verilog::Netlist::Interface(3)"
name: "verilog-netlist-interface"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-interface/"
description: "Verilog::Netlist::Interface – Interface within a Verilog Netlist"
---

<p>Verilog::Netlist::Interface – Interface within a Verilog Netlist</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $interface = $netlist-&gt;find_interface('name');
  my $cell = $self-&gt;find_cell('name')
  my $port =  $self-&gt;find_port('name')
  my $net =  $self-&gt;find_net('name')</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::Interface object is created by Verilog::Netlist for every interface in the design.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;find_port_by_index</dt> 
<dd>Returns the port name associated with the given index.</dd> 
<dt>$self-&gt;modports</dt> 
<dd>Returns list of references to Verilog::Netlist::ModPort in the interface.</dd> 
<dt>$self-&gt;modports_sorted</dt> 
<dd>Returns list of references to Verilog::Netlist::ModPort in the interface sorted by name.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The name of the interface.</dd> 
<dt>$self-&gt;netlist</dt> 
<dd>Reference to the Verilog::Netlist the interface is under.</dd> 
<dt>$self-&gt;nets</dt> 
<dd>Returns list of references to Verilog::Netlist::Net in the interface.</dd> 
<dt>$self-&gt;nets_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Net in the interface.</dd> 
<dt>$self-&gt;nets_and_ports_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Net and Verilog::Netlist::Port in the interface.</dd> 
<dt>$self-&gt;ports</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the interface.</dd> 
<dt>$self-&gt;ports_ordered</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the interface sorted by pin number.</dd> 
<dt>$self-&gt;ports_sorted</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the interface sorted by name.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;find_net(<i>name</i>)</dt> 
<dd>Returns Verilog::Netlist::Net matching given name.</dd> 
<dt>$self-&gt;level</dt> 
<dd>Returns the reverse depth of this interface with respect to other modules and interfaces. See also Netlist's modules_sorted_level.</dd> 
<dt>$self-&gt;lint</dt> 
<dd>Checks the interface for errors.</dd> 
<dt>$self-&gt;link</dt> 
<dd>Creates interconnections between this interface and other interfaces.</dd> 
<dt>$self-&gt;new_net</dt> 
<dd>Creates a new Verilog::Netlist::Net.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this interface.</dd> 
<dt>$self-&gt;verilog_text</dt> 
<dd>Returns verilog code which represents this interface. Returned as an array that must be joined together to form the final text string. The netlist must be already -&gt;link'ed for this to work correctly.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
