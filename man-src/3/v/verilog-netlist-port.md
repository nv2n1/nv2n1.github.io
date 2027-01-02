---
title: "Verilog::Netlist::Port(3)"
name: "verilog-netlist-port"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-port/"
description: "Verilog::Netlist::Port – Port for a Verilog Module"
---

<p>Verilog::Netlist::Port – Port for a Verilog Module</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $port = $module-&gt;find_port('pinname');
  print $port-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::Port object is created by Verilog::Netlist::Module for every port connection in the module.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;array</dt> 
<dd>Any array declaration for the port. This only applies to Verilog 1995 style ports which can declare port bits independently from the signal declarations. When using Verilog 2001 style ports, see the matching net declaration's data_type, msb and lsb methods instead, for example &quot;$module-&quot;find_net($port-&gt;name)-&gt;data_type&gt;.</dd> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;data_type</dt> 
<dd>The SystemVerilog data type of the port.</dd> 
<dt>$self-&gt;direction</dt> 
<dd>The direction of the port: &quot;in&quot;, &quot;out&quot;, or &quot;inout&quot;.</dd> 
<dt>$self-&gt;module</dt> 
<dd>Reference to the Verilog::Netlist::Module the port is in.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The name of the port.</dd> 
<dt>$self-&gt;net</dt> 
<dd>Reference to the Verilog::Netlist::Net the port connects to. Only valid after the netlist is linked.</dd> 
<dt>$self-&gt;type</dt> 
<dd>Approximately an alias of data_type for backward compatibility. Do not use for new applications.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this port.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
