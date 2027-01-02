---
title: "Verilog::Netlist::Logger(3)"
name: "verilog-netlist-logger"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist-logger/"
description: "Verilog::Netlist::Logger – Error collection and reporting"
---

<p>Verilog::Netlist::Logger – Error collection and reporting</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Netlist::Logger;
  ...
  my $self = Verilog::Netlist::Logger-&gt;new();
  $self-&gt;info("We're here\n");
  $self-&gt;warn("Things look bad\n");
  $self-&gt;error("Things are even worse\n");
  $self-&gt;exit_if_error();</code></pre><h2>DESCRIPTION</h2>
<p>The Verilog::Netlist::Logger is used to report all errors detected by Verilog::Netlist::* structures. By default, Verilog::Netlist creates a new Logger object, and passes it down to all contained objects. Users may create their own logger objects to catch or otherwise handle error messages.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>$self-&gt;error(object, <i>Text...</i>)</dt> 
<dd>Print an error about the object in a standard format. The object must have a fileline method.</dd> 
<dt>$self-&gt;exit_if_error([allow=&gt;'warning'])</dt> 
<dd>Exits the program if any errors were detected. Optionally specify allow=&gt;'warning' to ignore warnings.</dd> 
<dt>$self-&gt;info(<i>Text...</i>)</dt> 
<dd>Print an informational about the object in a standard format. The object must have a fileline method.</dd> 
<dt>$self-&gt;<b>lineno()</b></dt> 
<dd>The line number the entity was created on.</dd> 
<dt>$self-&gt;unlink_if_error(<i>filename</i>)</dt> 
<dd>Requests the given file be deleted if any errors are detected when the Logger object is destroyed. Used for temporary files.</dd> 
<dt>$self-&gt;warn(<i>Text...</i>)</dt> 
<dd>Print a warning about the object in a standard format. The object must have a fileline method.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist, Verilog::Netlist::Subclass</p>
