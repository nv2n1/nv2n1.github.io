---
title: "Verilog::Netlist::PinSelection(3)"
name: "verilog-netlist-pinselection"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-pinselection/"
description: "Verilog::Netlist::PinSelection – Nets attached to a Verilog Cell's Pins"
---

<p>Verilog::Netlist::PinSelection – Nets attached to a Verilog Cell's Pins</p> <h2>DESCRIPTION</h2>
<p>Verilog::Netlist::PinSelection objects are used by Verilog::Netlist::Pin to define ranges of nets attached to the respective pin of a cell.</p> <h2>ACCESSORS</h2>
<dl> 
<dt>$self-&gt;netname</dt> 
<dd>Name of the respective net, or, if use_pinselects is disabled, the string representation of the whole pin value. In the case of a sized constant only the part following the ' is stored while the width is encoded in the msb and lsb fields.</dd> 
<dt>$self-&gt;lsb</dt> 
<dd>Least significant bit of the underlying net within the selection.</dd> 
<dt>$self-&gt;msb</dt> 
<dd>Most significant bit of the underlying net within the selection.</dd>
</dl> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;bracketed_msb_lsb</dt> 
<dd>Returns the common string representation of a vectored net, e.g. netA[15:8].</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Stefan Tauner &lt;tauner@technikum-wien.at&gt; Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p>
<p># =head1 SEE ALSO</p>
<p># Verilog-Perl, # Verilog::Netlist # Verilog::Netlist::Pin</p>
