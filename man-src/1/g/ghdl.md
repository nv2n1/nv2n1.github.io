---

title: "ghdl(1)"
name: "ghdl"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghdl/"
description: "ghdl – VHDL compiler/simulator"
---

<p>ghdl – VHDL compiler/simulator</p> <h2>SYNOPSIS</h2>
<pre><code>ghdl [command] [options] files...
ghdl-gcc [command] [options] files...
ghdl-llvm [command] [options] files...
ghdl-mcode [command] [options] files...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ghdl</b> command. This manual page was written for user of man, but is not as complete as the reference documentation.</p>
<p>Instead, users should read the GHDL texinfo manual</p>
<p>The Debian package supports installing multiple GHDL backends at the same time. These are then available under their own names as <b>ghdl-gcc</b>, <b>ghdl-llvm</b> or <b>ghdl-mcode</b>. <b>ghdl</b> is symlinked to a default backend. If you have multiple backends installed and would like to change the default, run <i>sudo update-alternatives --config ghdl</i>.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of the main modes and options is included below. For a complete description, refer to the GHDL texinfo manual.</p>
<p>Basic commands:</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Analysis, i.e. <i>ghdl -a file.vhdl</i></dd> 
<dt><b>-e</b></dt> 
<dd>Elaboration, i.e. <i>ghdl -e unit_name</i></dd> 
<dt><b>-r</b></dt> 
<dd>Run: run the simulation, i.e. <i>ghdl -r unit_name</i></dd> 
<dt><b>-s</b></dt> 
<dd>Syntax-check, i.e. <i>ghdl -s file.vhdl</i></dd> 
<dt><b>--clean</b></dt> 
<dd>Clean: remove generated files, i.e. <i>ghdl --clean</i></dd> 
<dt><b>-h, --help</b></dt> 
<dd>Help, i.e. <i>ghdl --help</i></dd> 
<dt><b>--version</b></dt> 
<dd>Version, i.e. <i>ghdl --version</i></dd>
</dl>
<p>Basic options:</p>
<dl> 
<dt><b>--work=NAME</b></dt> 
<dd>Name of the WORK library, i.e. <i> ghdl -a --work=foo foo.vhdl</i></dd> 
<dt><b>--std=STD</b></dt> 
<dd>Which VHDL standard (87|93|93c|00|02), i.e. <i>ghdl -a --std=87 old.vhdl</i></dd> 
<dt><b>--ieee=VER</b></dt> 
<dd>Which IEEE library (none|standard|synopsys|mentor), i.e. <i>ghdl -a --ieee=synopsys broken.vhdl</i></dd> 
<dt><b>--no-vital-checks</b></dt> 
<dd>Disable VITAL restriction checking, i.e. <i>ghdl -a --no-vital-checks unsupported_vital.vhdl</i></dd>
</dl>
<p>There are many more modes and options; please consult the documentation.</p>
<p>Executables created by GHDL have addition simulation options. The most important ones are listed below:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show options for simulation and execution.</dd> 
<dt><b>--assert-level=LEVEL</b></dt> 
<dd>Assert level at which to stop simulation (none|note|warning|error|failure), i.e. <i>./touchy_design --assert-level=note</i><b></b></dd> 
<dt><b>--stop-time=TIME</b></dt> 
<dd>Stop simuation after TIME, i.e. <i>./design --stop-time=50ns</i></dd> 
<dt><b>--vcd=FILENAME</b></dt> 
<dd>Dump VCD to FILENAME (a waveform dump, viewable with--for instance--<b>gtkwave</b>), i.e. <i>./design --vcd=design.vcd</i></dd> 
<dt><b>--sdf=[TYPE=]PATH=FILENAME</b></dt> 
<dd>Back annotate SDF onto design using TYPE (min|typ|max), instance PATH, and SDF file FILENAME, i.e. <i>./sdf_design --sdf=typ=top/inst=inst.sdf</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></b>(1)</p>
<p>The texinfo manual fully documents GHDL. You may also browse it at <b>&lt;https://ghdl.github.io/ghdl/&gt;</b>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Wesley J. Landaker &lt;wjl@icecavern.net&gt;, for the Debian project (but may be used by others). It is released under the same terms as GHDL, i.e. the GNU General Public License. It was modified by Tristan Gingold to include it in the GHDL sources.</p>
