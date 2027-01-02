---
title: "vpassert(1)"
name: "vpassert"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpassert/"
description: "vpassert – Preprocess Verilog code assertions"
---

<p>vpassert – Preprocess Verilog code assertions</p> <h2>SYNOPSIS</h2>
<pre><code>vpassert [ --help ] [ --date ] [ --quiet ] [ -y directories... ] [ files... ]</code></pre><h2>DESCRIPTION</h2>
<p>Vpassert will read the specified Verilog files and preprocess special PLI assertions. The files are written to the directory named .vpassert unless another name is given with <b>-o</b>. If a directory is passed, all files in that directory will be preprocessed.</p> <h2>ARGUMENTS</h2>
<p>Standard VCS and GCC-like parameters are used to specify the files to be preprocessed:</p>

<pre>    +libext+I&lt;ext&gt;+I&lt;ext&gt;...    Specify extensions to be processed
    -f I&lt;file&gt;          Parse parameters in file
    -v I&lt;file&gt;          Parse the library file (I&lt;file&gt;)
    -y I&lt;dir&gt;           Parse all files in the directory (I&lt;dir&gt;)
    -II&lt;dir&gt;            Parse all files in the directory (I&lt;dir&gt;)
    +incdir+I&lt;dir&gt;      Parse all files in the directory (I&lt;dir&gt;)
</pre>
<p>To prevent recursion and allow reuse of the input.vc being passed to the simulator, if the output directory is requested to be preprocessed, that directory is simply ignored.</p>
<dl> 
<dt>--allfiles</dt> 
<dd>Preprocess and write out files that do not have any macros that need expanding. By default, files that do not need processing are not written out. <p>This option may speed up simulator compile times; the file will always be found in the preprocessed directory, saving the compiler from having to search a large number of -v directories to find it.</p> </dd> 
<dt>--axiom</dt> 
<dd>Special Axiom ATHDL enables/disables added around unreachable code.</dd> 
<dt>--call-error &lt;function&gt;</dt> 
<dd>When $uerror (or $uassert etc.) wants to display a message, call the specified function instead of $display and $stop.</dd> 
<dt>--call-info &lt;function&gt;</dt> 
<dd>When $uinfo wants to display a message, call the specified function instead of $display.</dd> 
<dt>--call-warn &lt;function&gt;</dt> 
<dd>When $uwarn (or $uwarn_clk etc.) wants to display a message, call the specified function instead of $display and $stop.</dd> 
<dt>--date</dt> 
<dd>Check file dates and sizes versus the last run of vpassert and don't process if the given source file has not changed.</dd> 
<dt>--exclude</dt> 
<dd>Exclude processing any files which begin with the specified prefix.</dd> 
<dt>--help</dt> 
<dd>Displays this message and program version and exits.</dd> 
<dt>--language &lt;1364-1995|1364-2001|1364-2005|1800-2005|1800-2009|1800-2012|1800-2017|1800-2023&gt;</dt> 
<dd>Set the language standard for the files. This determines which tokens are signals versus keywords, such as the ever-common &quot;do&quot; (data-out signal, versus a do-while loop keyword).</dd> 
<dt>--minimum</dt> 
<dd>Include `__message_minimum in the $uinfo test, so that by defining __message_minimum=1 some uinfos may be optimized away at compile time.</dd> 
<dt>--noline</dt> 
<dd>Do not emit `line directives. If not specified they will be used under --language 1364-2001 and later.</dd> 
<dt>--nopli</dt> 
<dd>Delete all 'simple' PLI calls. PLI function calls inside parenthesis will not be changed, and thus may still need to be manually ifdef'ed out. Useful for reducing the amount of `ifdef's required to feed non-PLI competent synthesis programs.</dd> 
<dt>--nostop</dt> 
<dd>By default, $error and $warn insert a $stop statement. With --nostop, this is replaced by incrementing a variable, which may then be used to conditionally halt simulation.</dd> 
<dt>--o <i>file</i></dt> 
<dd>Use the given filename for output instead of the input name .vpassert. If the name ends in a / it is used as a output directory with the default name.</dd> 
<dt>--quiet</dt> 
<dd>Suppress messages about what files are being preprocessed.</dd> 
<dt>--realintent</dt> 
<dd>Special RealIntent enable/disables added around unreachable code.</dd> 
<dt>--synthcov</dt> 
<dd>When &quot;ifdef SYNTHESIS&quot; is seen, disable coverage. Resume on the `else or `endif. This does NOT follow child defines, for example:  <pre>  `ifdef SYNTHSIS
    `define MYSYNTH
  `endif
  `ifdef MYSYNTH   // This will not be coveraged-off
    </pre> </dd> 
<dt>--timeformat-units <i>units</i></dt> 
<dd>If specified, include Verilog $timeformat calls before all messages. Use the provided argument as the units. Units is in powers of 10, so -9 indicates to use nanoseconds.</dd> 
<dt>--timeformat-precision <i>prec</i></dt> 
<dd>When using --timeformat-units, use this as the precision value, the number of digits after the decimal point. Defaults to zero.</dd> 
<dt>--vericov</dt> 
<dd>Special Vericov enable/disables added around unreachable code.</dd> 
<dt>--verilator</dt> 
<dd>Special Verilator translations enabled.</dd> 
<dt>--version</dt> 
<dd>Displays program version and exits.</dd> 
<dt>--vcs</dt> 
<dd>Special Synopsys VCS enables/disables added around unreachable code.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>These Verilog pseudo-pli calls are expanded:</p>
<dl> 
<dt>/*vp_coverage_off*/</dt> 
<dd>Disable coverage for all tools starting at this point. Does not need to be on a unique line.</dd> 
<dt>/*vp_coverage_on*/</dt> 
<dd>Re-enable coverage after a vp_coverage_off. Does not need to be on a unique line.</dd> 
<dt>$uassert(<i>case</i>, &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a $uerror if the given case is FALSE. (Like <b>assert()</b> in C.)</dd> 
<dt>$uassert_amone(<i>sig</i>, [<i>sig</i>...], &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a $uerror if more than one signal is asserted, or any are X. (None asserted is ok.) The error message will include a binary display of the signal values.</dd> 
<dt>$uassert_info(<i>case</i>, &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a $uinfo if the given case is FALSE. (Like <b>assert()</b> in C.)</dd> 
<dt>$uassert_onehot(<i>sig</i>, [<i>sig</i>...], &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a $uerror if other than one signal is asserted, or any are X. The error message will include a binary display of the signal values.</dd> 
<dt>$uassert_req_ack(<i>req_sig</i>, <i>ack_sig</i>, [<i>data_sig</i>,...] )</dt> 
<dd>Check for a single cycle request pulse, followed by a single cycle acknowledgment pulse. Do not allow any of the data signals to change between the request and acknowledgment.</dd> 
<dt>$ucheck_ilevel(<i>level</i> )</dt> 
<dd>Return true if the __message level is greater or equal to the given level, and that global messages are turned on.</dd> 
<dt>$ucover_clk(<i>clock</i>, <i>label</i>)</dt> 
<dd>Similar to $uerror_clk, add a SystemVerilog assertion at the next specified clock's edge, with the label specified. This allows cover properties to be specified &quot;inline&quot; with normal RTL code.</dd> 
<dt>$ucover_foreach_clk(<i>clock</i>, <i>label</i>, &quot;<i>msb</i>:<i>lsb</i>&quot;, (... $ui ...))</dt> 
<dd>Similar to $ucover_clk, however cover a range where $ui in the expression is replaced with the range index. <p>Range is &quot;<i>msb</i>:<i>lsb</i>&quot; to indicate from <i>msb</i> downto <i>lsb</i> inclusive, and/or a comma separated list of values.</p> <p>Similar to:</p>  <pre>   for ($ui=msb; $ui&gt;=lsb; $ui=$ui-1) begin
        if (expression with $ui)
            $ucover_clk(clock, label ## &quot;_&quot; ## bit)
   end
    </pre> <p>However there's no way to form a label from a for loop (as psudocoded with ## above), thus this macro.</p> </dd> 
<dt>$ui</dt> 
<dd>Loop index used inside $ucover_foreach_clk.</dd> 
<dt>$uinfo(<i>level</i>, &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a informational message in standard form. End test if warning limit exceeded.</dd> 
<dt>$uerror(&quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a error message in standard form. End test if error limit exceeded.</dd> 
<dt>$uerror_clk(<i>clock</i>, &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a error message in standard form at the next clock edge. If you place a $uerror etc in a combo logic block (always @*), event based simulators may misfire the assertion due to glitches. $uerror_clk fixes this by instead creating a temporary signal and then moving the assert itself to a new clocked block at the specified edge. Note any variables printed will be the values at the time of the next clock edge, which may differ from the value where the $uerror_clk is assigned.</dd> 
<dt>$uwarn(&quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a warning message in standard form.</dd> 
<dt>$uwarn_clk(<i>clock</i> &quot;message&quot;, [<i>vars</i>...] )</dt> 
<dd>Report a warning message in standard form at the next clock edge. See $uerror_clk.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;, Duane Galbi &lt;duane.galbi@conexant.com&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Parser, Verilog::Pli</p>
