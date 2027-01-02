---
title: "Verilog::Netlist::Subclass(3)"
name: "verilog-netlist-subclass"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-subclass/"
description: "Verilog::Netlist::Subclass – Common routines for all classes"
---

<p>Verilog::Netlist::Subclass – Common routines for all classes</p> <h2>SYNOPSIS</h2>
<pre><code>  package Verilog::Netlist::Something;
  use Verilog::Netlist::Subclass;
  use base qw(Verilog::Netlist::Subclass);
  ...
  $self-&gt;info("We're here\n");
  $self-&gt;warn("Things look bad\n");
  $self-&gt;error("Things are even worse\n");
  $self-&gt;exit_if_error();</code></pre><h2>DESCRIPTION</h2>
<p>The Verilog::Netlist::Subclass is used as a base class for all Verilog::Netlist::* structures. It is mainly used so that $self-&gt;<b>warn()</b> and $self-&gt;<b>error()</b> will produce consistent results.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;error(<i>Text...</i>)</dt> 
<dd>Print an error in a standard format.</dd> 
<dt>$self-&gt;<b>errors()</b></dt> 
<dd>Return number of errors detected.</dd> 
<dt>$self-&gt;<b>exit_if_error()</b></dt> 
<dd>Exits the program if any errors were detected.</dd> 
<dt>$self-&gt;<b>filename()</b></dt> 
<dd>The filename number the entity was created in.</dd> 
<dt>$self-&gt;info(<i>Text...</i>)</dt> 
<dd>Print a informational in a standard format.</dd> 
<dt>$self-&gt;<b>lineno()</b></dt> 
<dd>The line number the entity was created on.</dd> 
<dt>$self-&gt;<b>logger()</b></dt> 
<dd>The class to report errors using, generally a Verilog::Netlist::Logger object.</dd> 
<dt>$self-&gt;userdata(<i>key</i>) =item $self-&gt;userdata(<i>key</i>, <i>data</i>)</dt> 
<dd>Sets (with two arguments) or retrieves the specified key from an opaque hash. This may be used to store application data on the specified node.</dd> 
<dt>$self-&gt;warn(<i>Text...</i>)</dt> 
<dd>Print a warning in a standard format.</dd> 
<dt>$self-&gt;<b>warnings()</b></dt> 
<dd>Return number of warnings detected.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist</p>
