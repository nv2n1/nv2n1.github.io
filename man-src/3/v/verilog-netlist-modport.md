---
title: "Verilog::Netlist::ModPort(3)"
name: "verilog-netlist-modport"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-modport/"
description: "Verilog::Netlist::ModPort – ModPort within a Verilog Interface"
---

<p>Verilog::Netlist::ModPort – ModPort within a Verilog Interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $interface = $netlist-&gt;find_interface('name');
  my $modport =  $interface-&gt;find_modport('name')</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::ModPort object is created by Verilog::Netlist::Interface for every modport under the interface.</p> <h2>METHODS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this modport.</dd> 
<dt>$self-&gt;find_port(<i>name</i>)</dt> 
<dd>Returns Verilog::Netlist::Net matching given name.</dd> 
<dt>$self-&gt;find_port_by_index</dt> 
<dd>Returns the port name associated with the given index.</dd> 
<dt>$self-&gt;module</dt> 
<dd>Returns Verilog::Netlist::Interface the ModPort belongs to.</dd> 
<dt>$self-&gt;lint</dt> 
<dd>Checks the modport for errors.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The name of the modport.</dd> 
<dt>$self-&gt;netlist</dt> 
<dd>Reference to the Verilog::Netlist the modport is under.</dd> 
<dt>$self-&gt;nets</dt> 
<dd>Returns list of references to Verilog::Netlist::Net in the interface.</dd> 
<dt>$self-&gt;nets_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Net in the interface.</dd> 
<dt>$self-&gt;nets_and_ports_sorted</dt> 
<dd>Returns list of name sorted references to Verilog::Netlist::Net and Verilog::Netlist::Port in the modport.</dd> 
<dt>$self-&gt;ports</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the modport.</dd> 
<dt>$self-&gt;ports_ordered</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the modport sorted by pin number.</dd> 
<dt>$self-&gt;ports_sorted</dt> 
<dd>Returns list of references to Verilog::Netlist::Port in the modport sorted by name.</dd> 
<dt>$self-&gt;verilog_text</dt> 
<dd>Returns verilog code which represents this modport. Returned as an array that must be joined together to form the final text string. The netlist must be already -&gt;link'ed for this to work correctly.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist::Interface Verilog::Netlist</p>
