---
title: "Verilog::Netlist::File(3)"
name: "verilog-netlist-file"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-file/"
description: "Verilog::Netlist::File – File containing Verilog code"
---

<p>Verilog::Netlist::File – File containing Verilog code</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist;
  my $nl = new Verilog::Netlist;
  my $fileref = $nl-&gt;read_file(filename=&gt;'filename');</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::Netlist::File allows Verilog::Netlist objects to be read and written in Verilog format.</p> <h2>ACCESSORS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;basename</dt> 
<dd>The filename of the file with any path and . suffix stripped off.</dd> 
<dt>$self-&gt;name</dt> 
<dd>The filename of the file.</dd> 
<dt>$self-&gt;preproc</dt> 
<dd>The Verilog::Preproc object this file is using.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$self-&gt;read</dt> 
<dd>Generally called as $netlist-&gt;read_file. Pass a hash of parameters. Reads the filename=&gt; parameter, parsing all instantiations, ports, and signals, and creating Verilog::Netlist::Module structures.</dd> 
<dt>$self-&gt;dump</dt> 
<dd>Prints debugging information for this file.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Subclass Verilog::Netlist</p>
