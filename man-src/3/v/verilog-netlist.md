---
title: "Verilog::Netlist(3)"
name: "verilog-netlist"
section: "3"
letter: "v"
url: "/docs/linux/man/3-verilog-netlist/"
description: "Verilog::Netlist – Verilog Netlist"
---

<p>Verilog::Netlist – Verilog Netlist</p> <h2>SYNOPSIS</h2>
<pre><code>    use Verilog::Netlist;
    # Setup options so files can be found
    use Verilog::Getopt;
    my $opt = new Verilog::Getopt;
    $opt-&gt;parameter( "+incdir+verilog",
                     "-y","verilog",
                     );
    # Prepare netlist
    my $nl = new Verilog::Netlist(options =&gt; $opt,);
    foreach my $file ('testnetlist.v') {
        $nl-&gt;read_file(filename=&gt;$file);
    }
    # Read in any sub-modules
    $nl-&gt;link();
    #$nl-&gt;lint();  # Optional, see docs; probably not wanted
    $nl-&gt;exit_if_error();
    foreach my $mod ($nl-&gt;top_modules_sorted) {
        show_hier($mod, "  ", "", "");
    }
    sub show_hier {
        my $mod = shift;
        my $indent = shift;
        my $hier = shift;
        my $cellname = shift;
        if (!$cellname) {$hier = $mod-&gt;name;} #top modules get the design name
        else {$hier .= ".$cellname";} #append the cellname
        printf("%-45s %s\n", $indent."Module ".$mod-&gt;name,$hier);
        foreach my $sig ($mod-&gt;ports_sorted) {
            printf($indent."      %sput %s\n", $sig-&gt;direction, $sig-&gt;name);
        }
        foreach my $cell ($mod-&gt;cells_sorted) {
            printf($indent. "    Cell %s\n", $cell-&gt;name);
            foreach my $pin ($cell-&gt;pins_sorted) {
                printf($indent."     .%s(%s)\n", $pin-&gt;name, $pin-&gt;netname);
            }
            show_hier($cell-&gt;submod, $indent."   ", $hier, $cell-&gt;name) if $cell-&gt;submod;
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>Verilog::Netlist reads and holds interconnect information about a whole design database.</p>
<p>See the &quot;Which Package&quot; section of Verilog::Language if you are unsure which parsing package to use for a new application.</p>
<p>A Verilog::Netlist is composed of files, which contain the text read from each file.</p>
<p>A file may contain modules, which are individual blocks that can be instantiated (designs, in Synopsys terminology.)</p>
<p>Modules have ports, which are the interconnection between nets in that module and the outside world. Modules also have nets, (aka signals), which interconnect the logic inside that module.</p>
<p>Modules can also instantiate other modules. The instantiation of a module is a Cell. Cells have pins that interconnect the referenced module's pin to a net in the module doing the instantiation.</p>
<p>Each of these types, files, modules, ports, nets, cells and pins have a class. For example Verilog::Netlist::Cell has the list of Verilog::Netlist::Pin(s) that interconnect that cell.</p> <h2>FUNCTIONS</h2>
<p>See also Verilog::Netlist::Subclass for additional accessors and methods.</p>
<dl> 
<dt>$netlist-&gt;lint</dt> 
<dd>Error checks the entire netlist structure. Currently there are only two checks, that modules are bound to instantiations (which is also checked by $netlist-&gt;link), and that signals aren't multiply driven. Note that as there is no elaboration you may get false errors about multiple drivers from generate statements that are mutually exclusive. For this reason and the few lint checks you may not want to use this method. Alternatively to avoid pin interconnect checks, set the $netlist-&gt;new (...use_vars=&gt;0...) option.</dd> 
<dt>$netlist-&gt;<b>link()</b></dt> 
<dd>Resolves references between the different modules. <p>If link_read=&gt;1 is passed when netlist-&gt;new is called (it is by default), undefined modules will be searched for using the Verilog::Getopt package, passed by a reference in the creation of the netlist. To suppress errors in any missing references, set link_read_nonfatal=&gt;1 also.</p> </dd> 
<dt>$netlist-&gt;new</dt> 
<dd>Creates a new netlist structure. Pass optional parameters by name, with the following parameters:</dd>
</dl> <dl> 
<dt>implicit_wires_ok =&gt; $true_or_false</dt> 
<dd>Indicates whether to allow undeclared wires to be used.</dd> 
<dt>include_open_nonfatal =&gt; $true_or_false</dt> 
<dd>Indicates that include files that do not exist should be ignored.</dd> 
<dt>keep_comments =&gt; $true_or_false</dt> 
<dd>Indicates that comment fields should be preserved and on net declarations into the Vtest::Netlist::Net structures. Otherwise all comments are stripped for speed.</dd> 
<dt>link_read =&gt; $true_or_false</dt> 
<dd>Indicates whether or not the parser should automatically search for undefined modules through the &quot;options&quot; object.</dd> 
<dt>link_read_nonfatal =&gt; $true_or_false</dt> 
<dd>Indicates that modules that referenced but not found should be ignored, rather than causing an error message.</dd> 
<dt>logger =&gt; object</dt> 
<dd>Specify a message handler object to be used for error handling, this class should be a Verilog::Netlist::Logger object, or derived from one. If unspecified, a Verilog::Netlist::Logger local to this netlist will be used.</dd> 
<dt>options =&gt; $opt_object</dt> 
<dd>An optional pointer to a Verilog::Getopt object, to be used for locating files.</dd> 
<dt>parser =&gt; $package_name</dt> 
<dd>The name of the parser class. Defaults to &quot;Verilog::Netlist::File::Parser&quot;.</dd> 
<dt>preproc =&gt; $package_name</dt> 
<dd>The name of the preprocessor class. Defaults to &quot;Verilog::Preproc&quot;.</dd> 
<dt>synthesis =&gt; $true_or_false</dt> 
<dd>With synthesis set, define SYNTHESIS, and ignore text between &quot;ambit&quot;, &quot;pragma&quot;, &quot;synopsys&quot; or &quot;synthesis&quot; translate_off and translate_on meta comments. Note using metacomments is discouraged as they have led to silicon bugs (versus ifdef SYNTHESIS); see &lt;https://www.veripool.org/papers/TenIPEdits_SNUGBos07_paper.pdf&gt;.</dd> 
<dt>use_pinselects =&gt; $true_or_false</dt> 
<dd>Indicates that bit selects should be parsed and interpreted. False for backward compatibility, but true recommended in new applications.</dd> 
<dt>use_vars =&gt; $true_or_false</dt> 
<dd>Indicates that signals, variables, and pin interconnect information is needed; set by default. If clear do not read it, nor report lint related pin warnings, which can greatly improve performance.</dd>
</dl> 
<dl> 
<dt>$netlist-&gt;dump</dt> 
<dd>Prints debugging information for the entire netlist structure.</dd>
</dl> <h2>INTERFACE FUNCTIONS</h2>
<dl> 
<dt>$netlist-&gt;find_interface($name)</dt> 
<dd>Returns Verilog::Netlist::Interface matching given name.</dd> 
<dt>$netlist-&gt;interfaces</dt> 
<dd>Returns list of Verilog::Netlist::Interface.</dd> 
<dt>$netlist-&gt;interfaces_sorted</dt> 
<dd>Returns name sorted list of Verilog::Netlist::Interface.</dd> 
<dt>$netlist-&gt;new_interface</dt> 
<dd>Creates a new Verilog::Netlist::Interface.</dd>
</dl> <h2>MODULE FUNCTIONS</h2>
<dl> 
<dt>$netlist-&gt;find_module($name)</dt> 
<dd>Returns Verilog::Netlist::Module matching given name.</dd> 
<dt>$netlist-&gt;modules</dt> 
<dd>Returns list of Verilog::Netlist::Module.</dd> 
<dt>$netlist-&gt;modules_sorted</dt> 
<dd>Returns name sorted list of Verilog::Netlist::Module.</dd> 
<dt>$netlist-&gt;modules_sorted_level</dt> 
<dd>Returns level sorted list of Verilog::Netlist::Module. Leaf modules will be first, the top most module will be last.</dd> 
<dt>$netlist-&gt;new_module</dt> 
<dd>Creates a new Verilog::Netlist::Module.</dd> 
<dt>$netlist-&gt;new_root_module</dt> 
<dd>Creates a new Verilog::Netlist::Module for $root, if one doesn't already exist.</dd> 
<dt>$netlist-&gt;top_modules_sorted</dt> 
<dd>Returns name sorted list of Verilog::Netlist::Module, only for those modules which have no children and are not unused library cells.</dd>
</dl> <h2>FILE FUNCTIONS</h2>
<dl> 
<dt>$netlist-&gt;dependency_write(<i>filename</i>)</dt> 
<dd>Writes a dependency file for make, listing all input and output files.</dd> 
<dt>$netlist-&gt;defvalue_nowarn(<i>define</i>)</dt> 
<dd>Return the value of the specified define or undef.</dd> 
<dt>$netlist-&gt;dependency_in(<i>filename</i>)</dt> 
<dd>Adds an additional input dependency for dependency_write.</dd> 
<dt>$netlist-&gt;dependency_out(<i>filename</i>)</dt> 
<dd>Adds an additional output dependency for dependency_write.</dd> 
<dt>$netlist-&gt;delete</dt> 
<dd>Delete the netlist, reclaim memory. Unfortunately netlists will not disappear simply with normal garbage collection from leaving of scope due to complications with reference counting and weaking Class::Struct structures; solutions welcome.</dd> 
<dt>$netlist-&gt;files</dt> 
<dd>Returns list of Verilog::Netlist::File.</dd> 
<dt>$netlist-&gt;files_sorted</dt> 
<dd>Returns a name sorted list of Verilog::Netlist::File.</dd> 
<dt>$netlist-&gt;find_file($name)</dt> 
<dd>Returns Verilog::Netlist::File matching given name.</dd> 
<dt>$netlist-&gt;read_file( filename=&gt;$name)</dt> 
<dd>Reads the given Verilog file, and returns a Verilog::Netlist::File reference. <p>Generally called as $netlist-&gt;read_file. Pass a hash of parameters. Reads the filename=&gt; parameter, parsing all instantiations, ports, and signals, and creating Verilog::Netlist::Module structures.</p> </dd> 
<dt>$netlist-&gt;<b>read_libraries()</b></dt> 
<dd>Read any libraries specified in the options=&gt; argument passed with the netlist constructor. Automatically invoked when netlist linking results in a module that wasn't found, and thus might be inside the libraries.</dd> 
<dt>$netlist-&gt;remove_defines(<i>string</i>)</dt> 
<dd>Expand any `defines in the string and return the results. Undefined defines will remain in the returned string.</dd> 
<dt>$netlist-&gt;resolve_filename(<i>string</i>, [<i>lookup_type</i>])</dt> 
<dd>Convert a module name to a filename. Optional lookup_type is 'module', 'include', or 'all', to use only module_dirs, incdirs, or both for the lookup. Return undef if not found.</dd> 
<dt>$self-&gt;verilog_text</dt> 
<dd>Returns verilog code which represents the netlist. The netlist must be already -&gt;link'ed for this to work correctly.</dd>
</dl> <h2>BUGS</h2>
<p>Cell instantiations without any arguments are not supported, a empty set of parenthesis are required. (Use &quot;cell <b>cell()</b>;&quot;, not &quot;cell cell;&quot;.)</p>
<p>Order based pin interconnect is not supported, use name based connections.</p> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Netlist::Cell, Verilog::Netlist::File, Verilog::Netlist::Interface, Verilog::Netlist::Logger, Verilog::Netlist::ModPort, Verilog::Netlist::Module, Verilog::Netlist::Net, Verilog::Netlist::Pin, Verilog::Netlist::PinSelection, Verilog::Netlist::Port, Verilog::Netlist::Subclass</p>
<p>And the &lt;https://www.veripool.org/verilog-mode&gt;Verilog-Mode package for Emacs.</p>
