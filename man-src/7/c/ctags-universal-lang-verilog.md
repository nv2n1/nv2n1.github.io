---
title: "ctags-universal-lang-verilog(7)"
name: "ctags-universal-lang-verilog"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-verilog/"
description: "ctags-lang-verilog – The man page about SystemVerilog/Verilog parser for Universal Ctags"
---

<p>ctags-lang-verilog - The man page about SystemVerilog/Verilog parser for Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... [--kinds-systemverilog=+Q] [--fields-SystemVerilog=+{parameter}] ...
ctags ... [--fields-Verilog=+{parameter}] ...</code></pre><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Language</td> <td style="border-right-style: solid;">Language ID</td> <td>File Mapping</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">SystemVerilog</td> <td style="border-right-style: solid;">SystemVerilog</td> <td>.sv, .svh, svi</td> </tr> <tr> <td style="border-right-style: solid;">Verilog</td> <td style="border-right-style: solid;">Verilog</td> <td>.v</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>This man page describes about the SystemVerilog/Verilog parser for Universal Ctags. SystemVerilog parser supports IEEE Std 1800-2017 keywords. Verilog parser supports IEEE Std 1364-2005 keywords.</p> <h3>Supported Kinds</h3> 
<pre>$ ctags --list-kinds-full=SystemVerilog
#LETTER NAME       ENABLED REFONLY NROLES MASTER DESCRIPTION
A       assert     yes     no      0      NONE   assertions (assert, assume, cover, restrict)
C       class      yes     no      0      NONE   classes
E       enum       yes     no      0      NONE   enumerators
H       checker    yes     no      0      NONE   checkers
I       interface  yes     no      0      NONE   interfaces
K       package    yes     no      0      NONE   packages
L       clocking   yes     no      0      NONE   clocking
M       modport    yes     no      0      NONE   modports
N       nettype    yes     no      0      NONE   nettype declarations
O       constraint yes     no      0      NONE   constraints
P       program    yes     no      0      NONE   programs
Q       prototype  no      no      0      NONE   prototypes (extern, pure)
R       property   yes     no      0      NONE   properties
S       struct     yes     no      0      NONE   structs and unions
T       typedef    yes     no      0      NONE   type declarations
V       covergroup yes     no      0      NONE   covergroups
b       block      yes     no      0      NONE   blocks (begin, fork)
c       constant   yes     no      0      NONE   constants (parameter, specparam, enum values)
d       define     yes     no      0      NONE   text macros
e       event      yes     no      0      NONE   events
f       function   yes     no      0      NONE   functions
i       instance   yes     no      0      NONE   instances of module or interface
l       ifclass    yes     no      0      NONE   interface class
m       module     yes     no      0      NONE   modules
n       net        yes     no      0      NONE   net data types
p       port       yes     no      0      NONE   ports
q       sequence   yes     no      0      NONE   sequences
r       register   yes     no      0      NONE   variable data types
t       task       yes     no      0      NONE   tasks
w       member     yes     no      0      NONE   struct and union members
</pre>
<p>Note that <b>prototype</b> (<b>Q</b>) is disabled by default.</p> 
<pre>$ ctags --list-kinds-full=Verilog
#LETTER NAME     ENABLED REFONLY NROLES MASTER DESCRIPTION
b       block    yes     no      0      NONE   blocks (begin, fork)
c       constant yes     no      0      NONE   constants (parameter, specparam)
d       define   yes     no      0      NONE   text macros
e       event    yes     no      0      NONE   events
f       function yes     no      0      NONE   functions
i       instance yes     no      0      NONE   instances of module
m       module   yes     no      0      NONE   modules
n       net      yes     no      0      NONE   net data types
p       port     yes     no      0      NONE   ports
r       register yes     no      0      NONE   variable data types
t       task     yes     no      0      NONE   tasks
</pre>
<h3>Supported Language Specific Fields</h3> 
<pre>$ ctags --list-fields=Verilog
#LETTER NAME      ENABLED LANGUAGE JSTYPE FIXED DESCRIPTION
-       parameter no      Verilog  --b    no    parameter whose value can be overridden.
$ ctags --list-fields=SystemVerilog
#LETTER NAME      ENABLED LANGUAGE      JSTYPE FIXED DESCRIPTION
-       parameter no      SystemVerilog --b    no    parameter whose value can be overridden.
</pre>
<h3><b>parameter</b> field</h3>
<p>If the field <b>parameter</b> is enabled, a field <b>parameter:</b> is added on a parameter whose value can be overridden on an instantiated module, interface, or program. This is useful for a editor plugin or extension to enable auto-instantiation of modules with parameters which can be overridden.</p> 
<pre>$ ctags ... --fields-Verilog=+{parameter} ...
$ ctags ... --fields-SystemVerilog=+{parameter} ...
</pre>
<p>On the following source code fields <b>parameter:</b> are added on parameters <b>P*</b>, not on ones <b>L*</b>. Note that <b>L4</b> and <b>L6</b> is declared by <b>parameter</b> statement, but fields <b>parameter:</b> are not added, because they cannot be overridden.</p>
<p>&quot;input.sv&quot;</p> 
<pre>// compilation unit scope
parameter L1 = &quot;synonym for the localparam&quot;;
module with_parameter_port_list #(
        P1,
        localparam L2 = P1+1,
        parameter P2)
        ( /*port list...*/ );
        parameter  L3 = &quot;synonym for the localparam&quot;;
        localparam L4 = &quot;localparam&quot;;
        // ...
endmodule
module with_empty_parameter_port_list #()
        ( /*port list...*/ );
        parameter  L5 = &quot;synonym for the localparam&quot;;
        localparam L6 = &quot;localparam&quot;;
        // ...
endmodule
module no_parameter_port_list
        ( /*port list...*/ );
        parameter  P3 = &quot;parameter&quot;;
        localparam L7 = &quot;localparam&quot;;
        // ...
endmodule
</pre>

<pre>$ ctags -uo - --fields-SystemVerilog=+{parameter} input.sv
L1      input.sv        /^parameter L1 = &quot;synonym for the localparam&quot;;$/;&quot;      c       parameter:
with_parameter_port_list        input.sv        /^module with_parameter_port_list #($/;&quot;        m
P1      input.sv        /^      P1,$/;&quot; c       module:with_parameter_port_list parameter:
L2      input.sv        /^      localparam L2 = P1+1,$/;&quot;       c       module:with_parameter_port_list
P2      input.sv        /^      parameter P2)$/;&quot;       c       module:with_parameter_port_list parameter:
L3      input.sv        /^      parameter  L3 = &quot;synonym for the localparam&quot;;$/;&quot;       c       module:with_parameter_port_list
L4      input.sv        /^      localparam L4 = &quot;localparam&quot;;$/;&quot;       c       module:with_parameter_port_list
with_empty_parameter_port_list  input.sv        /^module with_empty_parameter_port_list #()$/;&quot; m
L5      input.sv        /^      parameter  L5 = &quot;synonym for the localparam&quot;;$/;&quot;       c       module:with_empty_parameter_port_list
L6      input.sv        /^      localparam L6 = &quot;localparam&quot;;$/;&quot;       c       module:with_empty_parameter_port_list
no_parameter_port_list  input.sv        /^module no_parameter_port_list$/;&quot;     m
P3      input.sv        /^      parameter  P3 = &quot;parameter&quot;;$/;&quot;        c       module:no_parameter_port_list   parameter:
L7      input.sv        /^      localparam L7 = &quot;localparam&quot;;$/;&quot;       c       module:no_parameter_port_list
</pre>
<h3>Supported Roles</h3> 
<pre>$ ./ctags --list-roles=SystemVerilog
#KIND(L/N) NAME ENABLED DESCRIPTION
m/module   decl on      declaring instances
$ ./ctags --list-roles=Verilog
#KIND(L/N) NAME ENABLED DESCRIPTION
m/module   decl on      declaring instances
</pre>
<p>The parser extracts names of modules used in instance declarations as reference tags. <b>decl</b> is the role for the tags. See &quot;TAG ENTRIES&quot; section of <a href="/docs/linux/man/1-ctags/">ctags</a>(1) about reference tags and roles.</p>
<p><b>Warning:</b></p> <p>The support for references in Universal Ctags is still experimental; the names of the roles may be changed in the future.</p><h3>TIPS</h3>
<p>If you want to map files <b>*.v</b> to SystemVerilog, add <b>--langmap=SystemVerilog:.v</b> option.</p> <h2>KNOWN ISSUES</h2>
<p>See &lt;https://github.com/universal-ctags/ctags/issues/2674&gt; for more information.</p> <h2>VERSIONS</h2> <h3>Change since &quot;0.0&quot;</h3> <dl> 
<dt>•</dt> 
<dd>New kind <b>define</b></dd>
</dl><h2>SEE ALSO</h2> <ul> <li>ctags(1)</li> <li>ctags-client-tools(7)</li> <li>Language Reference Manuals (LRM)</li>
</ul> <ul> <li>IEEE Standard for SystemVerilog — Unified Hardware Design, Specification, and Verification Language, IEEE Std 1800-2017, &lt;https://ieeexplore.ieee.org/document/8299595&gt;</li> <li>IEEE Standard for Verilog Hardware Description Language, IEEE Std 1364-2005, &lt;https://ieeexplore.ieee.org/document/1620780&gt;</li>
</ul>
