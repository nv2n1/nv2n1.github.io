---
title: "vislcg3(1)"
name: "vislcg3"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vislcg3/"
description: "vislcg3 – This application is part of ( cg3 )"
---

<p>vislcg3 – This application is part of ( <b>cg3</b> )</p>
<p>This tool is part of the CG-3 constraint grammar system: <b>https://edu.visl.dk/cg3.html</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>vislcg3 [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>vislcg3</b> is the grammar parser and disambiguator in the VISL constraint grammar system. It chooses between different analyses (or &quot;readings&quot;) of a word delivered by a morphological analyser based on a set of grammatical rules.</p>
<p>By default, vislcg3 reads input from stdin and writes output to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>shows this help</dd> 
<dt>-?, <b>--</b>?</dt> 
<dd>shows this help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>prints copyright and version information</dd> 
<dt><b>-g</b>, <b>--grammar</b></dt> 
<dd>specifies the grammar file to use for disambiguation</dd> 
<dt><b>--grammar-out</b></dt> 
<dd>writes the compiled grammar in textual form to a file</dd> 
<dt><b>--grammar-bin</b></dt> 
<dd>writes the compiled grammar in binary form to a file</dd> 
<dt><b>--grammar-only</b></dt> 
<dd>only compiles the grammar; implies <b>--verbose</b></dd> 
<dt><b>--ordered</b></dt> 
<dd>(will in future allow full ordered matching)</dd> 
<dt><b>-u</b>, <b>--unsafe</b></dt> 
<dd>allows the removal of all readings in a cohort, even the last one</dd> 
<dt><b>-s</b>, <b>--sections</b></dt> 
<dd>number or ranges of sections to run; defaults to all sections</dd> 
<dt><b>--rules</b></dt> 
<dd>number or ranges of rules to run; defaults to all rules</dd> 
<dt><b>--rule</b></dt> 
<dd>a name or number of a single rule to run</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>enables debug output (very noisy)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increases verbosity</dd> 
<dt><b>-2</b>, <b>--vislcg-compat</b></dt> 
<dd>enables compatibility mode for older CG-2 and vislcg grammars</dd> 
<dt><b>-I</b>, <b>--stdin</b></dt> 
<dd>file to read input from instead of stdin</dd> 
<dt><b>-O</b>, <b>--stdout</b></dt> 
<dd>file to print output to instead of stdout</dd> 
<dt><b>-E</b>, <b>--stderr</b></dt> 
<dd>file to print errors to instead of stderr</dd> 
<dt><b>-C</b>, <b>--codepage-all</b></dt> 
<dd>codepage to use for grammar, input, and output streams; defaults to UTF-8</dd> 
<dt><b>--codepage-grammar</b></dt> 
<dd>codepage to use for grammar; overrides <b>--codepage-all</b></dd> 
<dt><b>--codepage-input</b></dt> 
<dd>codepage to use for input; overrides <b>--codepage-all</b></dd> 
<dt><b>--codepage-output</b></dt> 
<dd>codepage to use for output and errors; overrides <b>--codepage-all</b></dd> 
<dt><b>-L</b>, <b>--locale-all</b></dt> 
<dd>locale to use for grammar, input, and output streams; defaults to en_US_POSIX</dd> 
<dt><b>--locale-grammar</b></dt> 
<dd>locale to use for grammar; overrides <b>--locale-all</b></dd> 
<dt><b>--locale-input</b></dt> 
<dd>locale to use for input; overrides <b>--locale-all</b></dd> 
<dt><b>--locale-output</b></dt> 
<dd>locale to use for output and errors; overrides <b>--locale-all</b></dd> 
<dt><b>--no-mappings</b></dt> 
<dd>disables all MAP, ADD, and REPLACE rules</dd> 
<dt><b>--no-corrections</b></dt> 
<dd>disables all SUBSTITUTE and APPEND rules</dd> 
<dt><b>--no-before-sections</b></dt> 
<dd>disables all rules in BEFORE-SECTIONS parts</dd> 
<dt><b>--no-sections</b></dt> 
<dd>disables all rules in SECTION parts</dd> 
<dt><b>--no-after-sections</b></dt> 
<dd>disables all rules in AFTER-SECTIONS parts</dd> 
<dt><b>-t</b>, <b>--trace</b></dt> 
<dd>prints debug output alongside with normal output</dd> 
<dt><b>--trace-name-only</b></dt> 
<dd>if a rule is named, omit the line number; implies <b>--trace</b></dd> 
<dt><b>--trace-no-removed</b></dt> 
<dd>does not print removed readings; implies <b>--trace</b></dd> 
<dt><b>--trace-encl</b></dt> 
<dd>traces which enclosure pass is currently happening; implies <b>--trace</b></dd> 
<dt><b>--dry-run</b></dt> 
<dd>make no actual changes to the input</dd> 
<dt><b>--single-run</b></dt> 
<dd>runs each section only once; same as <b>--max-runs</b> 1</dd> 
<dt><b>--max-runs</b></dt> 
<dd>runs each section max N times; defaults to unlimited (0)</dd> 
<dt><b>-S</b>, <b>--statistics</b></dt> 
<dd>gathers profiling statistics while applying grammar</dd> 
<dt><b>-Z</b>, <b>--optimize-unsafe</b></dt> 
<dd>destructively optimize the profiled grammar to be faster</dd> 
<dt><b>-z</b>, <b>--optimize-safe</b></dt> 
<dd>conservatively optimize the profiled grammar to be faster</dd> 
<dt><b>-p</b>, <b>--prefix</b></dt> 
<dd>sets the mapping prefix; defaults to @</dd> 
<dt><b>--unicode-tags</b></dt> 
<dd>outputs Unicode code points for things like -&gt;</dd> 
<dt><b>--unique-tags</b></dt> 
<dd>outputs unique tags only once per reading</dd> 
<dt><b>--num-windows</b></dt> 
<dd>number of windows to keep in before/ahead buffers; defaults to 2</dd> 
<dt><b>--always-span</b></dt> 
<dd>forces scanning tests to always span across window boundaries</dd> 
<dt><b>--soft-limit</b></dt> 
<dd>number of cohorts after which the SOFT-DELIMITERS kick in; defaults to 300</dd> 
<dt><b>--hard-limit</b></dt> 
<dd>number of cohorts after which the window is forcefully cut; defaults to 500</dd> 
<dt><b>-D</b>, <b>--dep-delimit</b></dt> 
<dd>delimit windows based on dependency instead of DELIMITERS; defaults to 10</dd> 
<dt><b>--dep-original</b></dt> 
<dd>outputs the original input dependency tag even if it is no longer valid</dd> 
<dt><b>--dep-allow-loops</b></dt> 
<dd>allows the creation of circular dependencies</dd> 
<dt><b>--dep-no-crossing</b></dt> 
<dd>prevents the creation of dependencies that would result in crossing branches</dd> 
<dt><b>--no-magic-readings</b></dt> 
<dd>prevents running rules on magic readings</dd> 
<dt><b>-o</b>, <b>--no-pass-origin</b></dt> 
<dd>prevents scanning tests from passing the point of origin</dd> 
<dt><b>-e</b>, <b>--show-end-tags</b></dt> 
<dd>allows the &lt;&lt;&lt; tags to appear in output</dd> 
<dt><b>--show-unused-sets</b></dt> 
<dd>prints a list of unused sets and their line numbers; implies <b>--grammar-only</b></dd> 
<dt><b>--show-tag-hashes</b></dt> 
<dd>prints a list of tags and their hashes as they are parsed during the run</dd> 
<dt><b>--show-set-hashes</b></dt> 
<dd>prints a list of sets and their hashes; implies <b>--grammar-only</b></dd>
</dl>
 <h2>BUGS</h2>
<p>Email to: Tino Didriksen &lt;mail@tinodidriksen.com&gt;</p> <h2>AUTHOR</h2>
<p>(c) 2007-2025 GrammarSoft ApS</p>
