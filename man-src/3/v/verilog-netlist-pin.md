---
title: "Verilog::Netlist::Pin(3)"
name: "verilog-netlist-pin"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-pin/"
description: "Verilog::Netlist::Pin – Pin on a Verilog Cell"
---

<p>Verilog::Netlist::Pin – Pin on a Verilog Cell</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $pin = $cell-&gt;find_pin('pinname');
  print $pin-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::Pin object is created by Verilog::Netlist::Cell for for each pin connection on a cell. A Pin connects a net in the current design to a port on the instantiated cell's module.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;cell</dt> 
<dd>Reference to the Verilog::Netlist::Cell the pin is under.</dd> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;delete</dt> 
<dd>Delete the pin from the cell it's under.</dd> 
<dt>$self-&gt;module</dt> 
<dd>Reference to the Verilog::Netlist::Module the pin is in.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The name of the pin. May have extra characters to make vectors connect, generally portname is a more readable version. There may be multiple pins with the same portname, only one pin has a given name.</dd> 
<dt>$self-&gt;net</dt> 
<dd>Reference to the Verilog::Netlist::Net the pin connects to. Only valid after a link. This function is deprecated; use nets or nets_sorted instead.</dd> 
<dt>$self-&gt;nets</dt> 
<dd>Array of hashes the pin connects to. Each hash contains a msb, lsb, and net (a Verilog::Netlist::Net). Only valid after a link.</dd> 
<dt>$self-&gt;nets_sorted</dt> 
<dd>Array of sorted hashes the pin connects to. Each hash contains a msb, lsb, and net (a Verilog::Netlist::Net). Only valid after a link.</dd> 
<dt>$self-&gt;netlist</dt> 
<dd>Reference to the Verilog::Netlist the pin is in.</dd> 
<dt>$self-&gt;netname</dt> 
<dd>The net name the pin connects to. This function is deprecated; use pinselects instead.</dd> 
<dt>$self-&gt;pinselects</dt> 
<dd>The net names the pins connect to, as an array of Verilog::Netlist::PinSelection elements.</dd> 
<dt>$self-&gt;portname</dt> 
<dd>The name of the port connected to.</dd> 
<dt>$self-&gt;port</dt> 
<dd>Reference to the Verilog::Netlist::Port the pin connects to. Only valid after a link.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;lint</dt> 
<dd>Checks the pin for errors. Normally called by Verilog::Netlist::lint.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this pin.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass, Verilog::Netlist, Verilog::Netlist::PinSelection</p>
