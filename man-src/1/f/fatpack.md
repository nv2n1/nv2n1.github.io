---
title: "fatpack(1)"
name: "fatpack"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fatpack/"
description: "fatpack – Command line frontend for App::FatPacker"
---

<p>fatpack – Command line frontend for App::FatPacker</p> <h2>COMMANDS</h2> <h3>pack</h3>
<pre>  $ fatpack pack myscript.pl &gt; myscript.packed.pl
</pre>
<p>A shortcut to do all the work of tracing, collecting packlists, extracting modules in fatlib, then concatenating into a packed script - in one shot. If you need more detailed controls for additional modules, use the following commands separately (see &quot;RECIPES&quot;).</p> <h3>trace</h3>
<pre>  $ fatpack trace [--to=trace-file|--to-stderr] [--use=MODULE]
      myscript.pl
</pre>
<p>Compiles myscript.pl (as in &quot;perl -c&quot;) and writes out a trace file containing every module <b>require()</b>d during the compilation.</p>
<p>The trace file is called 'fatpacker.trace' by default; the --to option overrides this.</p>
<p>If you pass --to-stderr fatpack writes the trace to STDERR instead.</p>
<p>You cannot pass both --to and --to-stderr.</p>
<p>If the --use option specifies a module (or modules, if used multiple times) those modules will be additionally included in the trace output.</p> <h3>packlists-for</h3>
<pre>  $ fatpack packlists-for Module1 Module2 Module3
</pre>
<p>Searches your perl's @INC for .packlist files containing the .pm files for the modules requested and emits a list of unique packlist files to STDOUT.</p>
<p>These packlists will, in a pure cpan-installation environment, be all non-core distributions required for those modules.</p>
<p>Unfortunately most vendors strip the .packlist files so if you installed modules via e.g. apt-get you may be missing those modules; installing your dependencies into a local::lib first is the preferred workaround.</p> <h3>tree</h3>
<pre>  $ fatpack tree fatlib packlist1 packlist2 packlist3
</pre>
<p>Takes a list of packlist files and copies their contents into a tree at the requested location.</p>
<p>This tree should be sufficient to 'use lib' to make available all modules provided by the distributions whose packlists were specified.</p> <h3>file</h3>
<pre>  $ fatpack file
</pre>
<p>Recurses into the 'lib' and 'fatlib' directories and bundles all .pm files found into a BEGIN block which adds a virtual @INC entry to load these files from the bundled code rather than disk.</p> <h2>RECIPES</h2>
<p>Current basic recipe for packing:</p>

<pre>  $ fatpack trace myscript.pl
  $ fatpack packlists-for `cat fatpacker.trace` &gt;packlists
  $ fatpack tree `cat packlists`
  $ fatpack file myscript.pl &gt;myscript.packed.pl
</pre> <h2>COPYRIGHT, LICENSE, AUTHOR</h2>
<p>See the corresponding sections in App::FatPacker.</p>
