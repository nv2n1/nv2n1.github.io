---
title: "Devel::Cover::Report::Compilation(3)"
name: "devel-cover-report-compilation"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-report-compilation/"
description: "Devel::Cover::Report::Compilation – backend for Devel::Cover"
---

<p>Devel::Cover::Report::Compilation – backend for Devel::Cover</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> cover -report compilation</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a textual reporting mechanism for coverage data. It is designed to be called from the &quot;cover&quot; program.</p>
<p>It produces one report per line, in a format like Perl's own compilation error messages. This makes it easy to use with development tools that understand compilation output formats, such as Emacs compilation mode, vim quickfix, or IDE error navigation features.</p> <h2>OUTPUT FORMAT</h2>
<p>The compilation report generates output in the following formats:</p>
<ul> <li>Statements  <pre>  Uncovered statement at filename.pm line 42:
    </pre> </li> <li>Branches  <pre>  Branch never true at filename.pm line 15: condition
  Branch never false at filename.pm line 20: unless condition
  Branch never reached at filename.pm line 25: condition
    </pre> </li> <li>Conditions  <pre>  Uncovered condition (left, right) at filename.pm line 30: expr &amp;&amp; expr
    </pre> </li> <li>Subroutines  <pre>  Uncovered subroutine function_name at filename.pm line 50
    </pre> </li> <li>POD Documentation  <pre>  Uncovered pod at filename.pm line 60
    </pre> </li>
</ul> <h2>USAGE WITH DEVELOPMENT TOOLS</h2> <h3>Emacs Compilation Mode</h3>
<p>To use with Emacs compilation mode:</p>

<pre>  M-x compile
  cover -report compilation
</pre>
<p>Then use C-x ` (next-error) to jump to each uncovered location.</p> <h3>Vim Quickfix</h3>
<p>To use with vim quickfix:</p>

<pre>  :cgetexpr system('cover -report compilation')
  :copen
</pre>
<p>Then use :cn and :cp to navigate between uncovered locations.</p> <h2>COVERAGE TYPES</h2>
<p>The compilation report supports all standard Devel::Cover coverage types:</p>
<ul> <li><b>statement</b> - Individual Perl statements</li> <li><b>branch</b> - Conditional branch execution paths</li> <li><b>condition</b> - Boolean condition combinations</li> <li><b>subroutine</b> - Subroutine call coverage</li> <li><b>pod</b> - POD documentation coverage</li>
</ul>
<p>Use the standard &quot;cover&quot; command options to select which types to report:</p>

<pre>  cover -report compilation +statement +branch +condition +subroutine +pod
</pre> <h2>FUNCTIONS</h2> <h3>print_statement($db, $file, $options)</h3>
<p>Prints uncovered statement coverage information for the specified file. Outputs one line per uncovered statement in the format:</p>

<pre>  &quot;Uncovered statement at $file line $line_number:&quot;
</pre> <h3>print_branches($db, $file, $options)</h3>
<p>Prints uncovered branch coverage information for the specified file. Reports branches where one or both execution paths were not taken. Outputs detailed information about which branch condition was never true, false, or reached.</p> <h3>print_conditions($db, $file, $options)</h3>
<p>Prints uncovered condition coverage information for the specified file. Reports logical conditions that were not fully exercised, showing which parts of complex boolean expressions were not tested.</p> <h3>print_subroutines($db, $file, $options)</h3>
<p>Prints uncovered subroutine coverage information for the specified file. Reports subroutines that were never called during testing.</p> <h3>print_pod($db, $file, $options)</h3>
<p>Prints uncovered POD (Plain Old Documentation) coverage information for the specified file. Reports sections of POD documentation that do not have corresponding tested code.</p> <h3>report($pkg, $db, $options)</h3>
<p>Main entry point for generating compilation-style coverage reports. Iterates through all files and calls the appropriate print functions based on the coverage types requested in the options.</p> <h2>SEE ALSO</h2>
<pre> Devel::Cover
</pre> <h2>LICENCE</h2>
<p>Copyright 2001-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
