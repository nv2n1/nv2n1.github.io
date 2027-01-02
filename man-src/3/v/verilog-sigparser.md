---
title: "Verilog::SigParser(3)"
name: "verilog-sigparser"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-sigparser/"
description: "Verilog::SigParser – Signal Parsing for Verilog language files"
---

<p>Verilog::SigParser – Signal Parsing for Verilog language files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Verilog::Preproc;
  use Verilog::SigParser;
  my $pp = Verilog::Preproc-&gt;new(keep_comments=&gt;0,);
  my $parser = new Verilog::SigParser;
  $parser-&gt;parse_preproc_file($pp);
  # The below described callbacks are then invoked</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::SigParser builds upon the Verilog::Parser module to provide callbacks for when a signal is declared, a module instantiated, or a module defined.</p>
<p>See the &quot;Which Package&quot; section of Verilog::Language if you are unsure which parsing package to use for a new application. For a higher level interface to this package, see Verilog::Netlist.</p> <h2>METHODS</h2>
<p>The method interface to Verilog::SigParser is described in the Verilog::Parser module which this package inherits. You will probably want to use the preprocessing option of Verilog::Parser with this package.</p> <h2>CALLBACKS</h2>
<p>In order to make the parser do anything interesting, you must make a subclass where you override one or more of the following methods as appropriate.</p>
<p>Note Verilog::Parser callbacks also are invoked when SigParser is parsing.</p>
<dl> 
<dt>$self-&gt;attribute($text)</dt> 
<dd>Scanned an attribute or meta-comment. The parser inspects the first word of each comment line (&quot;//key rest&quot; to end of line) or comment block (&quot;/*key rest */). It calls &quot;$self-&quot;attribute( meta_text )&quot; if the first word has a true value in hash &quot;$self-&quot;metacomment&gt;.</dd> 
<dt>$self-&gt;class($token, $name, $virtual)</dt> 
<dd>This method is called at a class.</dd> 
<dt>$self-&gt;covergroup($token, $name)</dt> 
<dd>This method is called at a covergroup.</dd> 
<dt>$self-&gt;contassign($token, $lhs, $rhs)</dt> 
<dd>This method is called at a continuous &quot;assign&quot; keyword, with the left and right hand part of the assignment. Note that &quot;wire&quot; initializations are not considered assignments; those are received via the var callback's value parameter.</dd> 
<dt>$self-&gt;defparam($token, $lhs, $rhs)</dt> 
<dd>This method is called at a &quot;defparam&quot; keyword, with the left and right hand part of the assignment.</dd> 
<dt>$self-&gt;endcell($token)</dt> 
<dd>This method is called at the end of defining a cell. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endgroup($token)</dt> 
<dd>This method is called at the end of defining a covergroup. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endinterface($token)</dt> 
<dd>This method is called at a endinterface keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endclass($token)</dt> 
<dd>This method is called at a endclass keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endtaskfunc($token)</dt> 
<dd>This method is called at a endfunction or endtask keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endmodport($token)</dt> 
<dd>This method is called at a endmodport keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endmodule($token)</dt> 
<dd>This method is called at a endmodule keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endpackage($token)</dt> 
<dd>This method is called at a endpackage keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;endprogram($token)</dt> 
<dd>This method is called at a endprogram keyword. It is useful for writing clean up routines.</dd> 
<dt>$self-&gt;function($keyword, $name, $data-type)</dt> 
<dd>This method is called when a function is defined. Type is the output size or typename, plus &quot;signed&quot;, for example &quot;&quot;, &quot;[3:0]&quot;, &quot;integer&quot;, or &quot;signed [2:0]&quot;.</dd> 
<dt>$self-&gt;import($package, $id)</dt> 
<dd>This method is called when an import is defined.</dd> 
<dt>$self-&gt;instant($module, $cell, $range)</dt> 
<dd>This method is called when a instantiation is defined. The first parameter is the name of the module being instantiated. The second parameter is the name of the cell, which may be &quot;&quot; for primitives. The third is the range if the cell was arrayed. <p>Prior to version 3.000, the name of the parameters were also included in this callback. This has been replaced with the parampin callback.</p> </dd> 
<dt>$self-&gt;interface($keyword, $name)</dt> 
<dd>This method is called when an interface is defined.</dd> 
<dt>$self-&gt;modport($keyword, $name)</dt> 
<dd>This method is called when an interface modport is defined.</dd> 
<dt>$self-&gt;module($keyword, $name, ignored, $in_celldefine)</dt> 
<dd>This method is called when a module is defined.</dd> 
<dt>$self-&gt;package($keyword, $name)</dt> 
<dd>This method is called when a package is defined.</dd> 
<dt>$self-&gt;parampin($name, $connection, $index)</dt> 
<dd>This method is called when a parameter is connected to an instantiation, IE the &quot;#(...)&quot; syntax. It is also used for UDP delays (Three calls for &quot;#(delay0,delay1,delay2)&quot;), as the parser does not know if the instantiation is for an UDP versus a module.</dd> 
<dt>$self-&gt;pin($name, $connection, $index)</dt> 
<dd>This method is called when a pin on an instant is defined and &quot;use_pinselects&quot; is not set (the default, see <b>pinselects()</b> below. If a pin name was not provided and the connection is by position, name will be '' or undef. <p>If you do not need the pin nor var nor port callbacks, consider the &quot;$self-&gt;new (... use_vars=&gt;0 ...)&quot; option to accelerate parsing.</p> </dd> 
<dt>$self-&gt;pinselects($name, $connections, $index)</dt> 
<dd>If &quot;$self-&gt;new (... use_pinselects=&gt;1 ...)&quot; is used this function is called instead of &quot;$self-&gt;pin (...)&quot;. The difference is that the second parameter (&quot;$connections&quot;) is a Perl hash that contains all connected nets in the case of concatenations including the MSB and LSB bounds used at these locations.</dd> 
<dt>$self-&gt;port($name, $objof, $direction, $data_type, $array, $pinnum)</dt> 
<dd>This method is called when a module port is defined. It may be called twice on a port if the 1995 style is used; the first call is made at the port header, the second call at the input/output declaration. <p>The first argument $name, is the name of the port. $objof is what the port is an object of ('module', 'function', etc). $direction is the port direction ('input', 'output', 'inout', 'ref', 'const ref', or 'interface'). $data_type is the data type ('reg', 'user_type_t', 'signed [31:0]', etc, or for interfaces the &quot;{interface_id}.{modport_name}&quot;). $array is the arraying of the port ('[1:0][2:0]', '', etc). $pinnum is set to the pin number for ANSI style declarations, and 0 for Verilog 1995 declarations made outside the port list.</p> <p>If you do not need the pin nor var nor port callbacks, consider the &quot;$self-&gt;new (... use_vars=&gt;0 ...)&quot; option to accelerate parsing.</p> </dd> 
<dt>$self-&gt;program($keyword, $name)</dt> 
<dd>This method is called when a program is defined.</dd> 
<dt>$self-&gt;signal_decl($keyword, $signame, $vector, $mem, $signed, $value)</dt> 
<dd>This method is no longer used, see $self-&gt;var.</dd> 
<dt>$self-&gt;task($keyword, $name)</dt> 
<dd>This method is called when a task is defined.</dd> 
<dt>$self-&gt;var($kwd, $name, $objof, $nettype, $data_type, $array, $value)</dt> 
<dd>This method is called when a variable or net is defined. <p>The first argument $kwd is how it was declared ('port', 'var', 'genvar', 'parameter', 'localparam', 'typedef') or if applicable a net type ('supply0', 'wire', etc). $name is the name of the variable. $objof is what the variable is an object of ('module', 'function', etc). $nettype is the net type if any was defined ('', 'supply0', 'wire', 'tri', etc). $data_type is the data type ('user_type_t', '[31:0] signed', etc). $array is the arraying of the variable which is the text AFTER the variable name ('[1:0][2:0]', '', etc). $value is what the variable was assigned to ('', or expression).</p> <p>Note typedefs are included here, because &quot;parameter type&quot; is both a variable and a type declaration.</p> <p>If you do not need the pin nor var nor port callbacks, consider the &quot;$self-&gt;new (... use_vars=&gt;0 ...)&quot; option to accelerate parsing.</p> <p>Below are some example declarations and the callbacks:</p>  <pre>   reg [4:0]  vect = 5'b10100;
   # VAR  'var' 'vect' 'module' '' 'reg [4:0]' '' '5'b10100'
   wire (weak0, weak1) value = pullval;
   # VAR  'net' 'value' 'module' 'wire' '' '' 'pullval'
   reg [1:0] mem [12:2];
   # VAR  'var' 'mem' 'module' '' 'reg [1:0]' '[12:2]' ''
   int n[1:2][1:3] = '{'{0,1,2}, '{3{4}}};
   # verilog/parser_sv.v:121: VAR  'var' 'n' 'module' '' 'int' '[1:2][1:3]' ''{'{0,1,2},'{3}}'
   module ( output logic [SZ-1:0] o_sized );
   # VAR  'port' 'o_sized' 'module' '' 'logic [SZ-1:0]' '' ''
   struct packed signed { bit [7:0] m_b; };
   # VAR  'member' 'm_b' 'struct' '' 'bit [7:0]' '' ''
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>This is being distributed as a baseline for future contributions. Don't expect a lot, the Parser is still naive, and there are many awkward cases that aren't covered.</p>
<p>Note the SigParser is focused on extracting signal information. It does NOT extract enough information to derive general interconnect; for example the contents of 'assign' statements are not parsed.</p> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Parser, Verilog::Language, Verilog::Netlist, Verilog::Getopt</p>
