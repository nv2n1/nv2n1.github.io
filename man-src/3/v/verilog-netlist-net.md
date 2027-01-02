---
title: "Verilog::Netlist::Net(3)"
name: "verilog-netlist-net"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-net/"
description: "Verilog::Netlist::Net – Net for a Verilog Module"
---

<p>Verilog::Netlist::Net – Net for a Verilog Module</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  ...
  my $net = $module-&gt;find_net('signalname');
  print $net-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>A Verilog::Netlist::Net object is created by Verilog::Netlist::Module for every signal and input/output declaration, and parameter in the current module.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;array</dt> 
<dd>Any array (vector) declaration for the net. This is for Verilog 2001 multidimensional signals; for the width of a signal, use msb/lsb/width. For newer applications use <b>data_type()</b> as it supports SystemVerilog types.</dd> 
<dt>$self-&gt;comment</dt> 
<dd>Returns any comments following the definition. keep_comments=&gt;1 must be passed to Verilog::Netlist::new for comments to be retained.</dd> 
<dt>$self-&gt;data_type</dt> 
<dd>The data type of the net. This may be a data type keyword (&quot;integer&quot;, &quot;logic&quot;, etc), user defined type from a type def, a range (&quot;[11:0]&quot;, &quot;signed [1:0]&quot; or &quot;&quot; for an implicit wire.</dd> 
<dt>$self-&gt;decl_type</dt> 
<dd>How the net was declared. A declaration keyword (&quot;genvar&quot;, &quot;localparam&quot;, &quot;parameter&quot;, &quot;var&quot;) or &quot;port&quot; if only as a port - and see the port method, or &quot;net&quot; - and see the net_type method.</dd> 
<dt>$self-&gt;module</dt> 
<dd>Reference to the Verilog::Netlist::Module or Verilog::Netlist::Interface the net is under.</dd> 
<dt>$self-&gt;lsb</dt> 
<dd>The least significant bit number of the net.</dd> 
<dt>$self-&gt;msb</dt> 
<dd>The most significant bit number of the net.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The name of the net.</dd> 
<dt>$self-&gt;net_type</dt> 
<dd>The net type, if one applies. Always a net type keyword ('supply0', 'supply1', 'tri', 'tri0', 'tri1', 'triand', 'trior', 'trireg', 'wand', 'wire', 'wor').</dd> 
<dt>$self-&gt;type</dt> 
<dd>The type function is provided for backward compatibility to Verilog-Perl versions before 3.200. Applications should change to use <b>data_type()</b> and/or <b>decl_type()</b> instead. <p>The type function returns an agglomeration of data_type, net_type and decl_type that worked ok in Verilog, but does not work with SystemVerilog. Calls to <b>type()</b> will be converted to calls to data_type, decl_type or net_type in a way that attempts to maintain backward compatibility, however compatibility is not always possible.</p> </dd> 
<dt>$self-&gt;value</dt> 
<dd>If the net's type is 'parameter', the value from the parameter's declaration.</dd> 
<dt>$self-&gt;width</dt> 
<dd>The width of the net in bits.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;lint</dt> 
<dd>Checks the net for errors. Normally called by Verilog::Netlist::lint.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this net.</dd> 
<dt>$self-&gt;dump_drivers</dt> 
<dd>Prints debugging information for this net, and all pins driving the net.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
