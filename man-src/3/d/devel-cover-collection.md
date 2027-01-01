---
title: "Devel::Cover::Collection(3)"
name: "devel-cover-collection"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-collection/"
description: "Devel::Cover::Collection – Code coverage for a collection of modules"
---

<p>Devel::Cover::Collection – Code coverage for a collection of modules</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::Cover::Collection;
  my $collection = Devel::Cover::Collection-&gt;new(
    results_dir =&gt; "/path/to/results",
    bin_dir     =&gt; "/path/to/bin",
    workers     =&gt; 4,
    verbose     =&gt; 1,
  );
  # Add modules to process
  $collection-&gt;add_modules("Some::Module", "Another::Module");
  # Or load from a file
  $collection-&gt;set_module_file("/path/to/modules.txt");
  $collection-&gt;process_module_file;
  # Run coverage collection
  $collection-&gt;cover_modules;
  # Generate HTML reports
  $collection-&gt;generate_html;</code></pre><h2>DESCRIPTION</h2>
<p>Devel::Cover::Collection provides infrastructure for running code coverage analysis across a collection of CPAN modules. It is primarily used by the CPANCover service (&lt;http://cpancover.com&gt;) to generate coverage reports for CPAN distributions.</p>
<p>The module supports:</p>
<ul> <li>Parallel processing of multiple modules</li> <li>Docker-based isolation for coverage runs</li> <li>HTML and JSON report generation</li> <li>Tracking of covered and failed modules</li> <li>Compression of old coverage results</li>
</ul>
<p>This module requires Perl 5.42.0 or later and uses the builtin &quot;class&quot; feature.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>  my $collection = Devel::Cover::Collection-&gt;new(%options);
</pre>
<p>Creates a new Collection object. All options are optional and have sensible defaults.</p> <h2>ATTRIBUTES</h2> <h3>Read-Only Attributes</h3>
<p>These attributes can only be set via the constructor.</p>
<p><i>bin_dir</i></p>
<p>Directory containing the &quot;cover&quot; binary. Used when running coverage commands.</p>
<p><i>cpancover_dir</i></p>
<p>Directory for CPANCover-specific files and configuration.</p>
<p><i>cpan_dir</i></p>
<p>An arrayref of CPAN directories to search for build directories. Defaults to &quot;~/.cpan&quot; and &quot;~/.local/share/.cpan&quot; if they exist.</p>
<p><i>results_dir</i></p>
<p>Directory where coverage results are stored. Required for most operations.</p>
<p><i>dryrun</i></p>
<p>Boolean. If true, commands are printed but not executed. Default: 0.</p>
<p><i>env</i></p>
<p>Environment identifier (e.g., 'prod', 'dev'). Default: 'prod'.</p>
<p><i>force</i></p>
<p>Boolean. If true, re-run coverage even for already-covered modules. Default: 0.</p>
<p><i>output_file</i></p>
<p>Filename for the main output file. Default: 'index.html'.</p>
<p><i>report</i></p>
<p>Report format to generate. Default: 'html_basic'.</p>
<p><i>timeout</i></p>
<p>Timeout in seconds for coverage runs. Default: 1800 (30 minutes).</p>
<p><i>verbose</i></p>
<p>Boolean. If true, print additional progress information. Default: 0.</p>
<p><i>workers</i></p>
<p>Number of parallel workers for coverage runs. Default: 0 (no parallelism).</p>
<p><i>docker</i></p>
<p>Docker command to use. Default: 'docker'.</p>
<p><i>local</i></p>
<p>Boolean. If true, run in local mode without Docker. Default: 0.</p> <h3>Read-Write-Private Attributes</h3>
<p>These attributes have public readers but private setters. Use the provided methods to modify them.</p>
<p><i>build_dirs</i></p>
<p>Arrayref of build directories to process. Modify via &quot;add_build_dirs&quot;.</p>
<p><i>modules</i></p>
<p>Arrayref of module names to process. Modify via &quot;add_modules&quot; or &quot;set_modules&quot;.</p>
<p><i>module_file</i></p>
<p>Path to a file containing module names (one per line). Set via &quot;set_module_file&quot;.</p> <h3>Read-Write Attributes</h3>
<p>These attributes can be read and written directly.</p>
<p><i>dir</i></p>

<pre>  $collection-&gt;dir(&quot;/path/to/dir&quot;);
  my $dir = $collection-&gt;dir;
</pre>
<p>Working directory for the current operation.</p>
<p><i>file</i></p>

<pre>  $collection-&gt;file(&quot;/path/to/file&quot;);
  my $file = $collection-&gt;file;
</pre>
<p>Current file being processed.</p> <h2>METHODS</h2> <h3>Module Management</h3>
<p><i>add_modules</i></p>

<pre>  $collection-&gt;add_modules(@module_names);
</pre>
<p>Appends modules to the list of modules to process.</p>
<p><i>set_modules</i></p>

<pre>  $collection-&gt;set_modules(@module_names);
</pre>
<p>Replaces the entire module list with the given modules.</p>
<p><i>set_module_file</i></p>

<pre>  $collection-&gt;set_module_file(&quot;/path/to/modules.txt&quot;);
</pre>
<p>Sets the path to a file containing module names.</p>
<p><i>process_module_file</i></p>

<pre>  $collection-&gt;process_module_file;
</pre>
<p>Reads module names from the file specified by &quot;module_file&quot; and adds them to the modules list. Blank lines and lines starting with &quot;#&quot; are ignored.</p> <h3>Build Operations</h3>
<p><i>build_modules</i></p>

<pre>  $collection-&gt;build_modules;
</pre>
<p>Builds all modules in the modules list using &quot;cpan -Ti&quot;. If &quot;force&quot; is true, uses the &quot;-f&quot; flag.</p>
<p><i>add_build_dirs</i></p>

<pre>  $collection-&gt;add_build_dirs;
</pre>
<p>Scans the CPAN directories for build directories and adds them to &quot;build_dirs&quot;.</p>
<p><i>local_build</i></p>

<pre>  $collection-&gt;local_build;
</pre>
<p>Orchestrates a complete local build workflow: processes the module file, builds modules, adds build directories, and runs coverage on all.</p> <h3>Coverage Operations</h3>
<p><i>run</i></p>

<pre>  $collection-&gt;run($build_dir);
</pre>
<p>Runs coverage analysis on a single build directory. Creates coverage reports in the results directory.</p>
<p><i>run_all</i></p>

<pre>  $collection-&gt;run_all;
</pre>
<p>Runs coverage analysis on all directories in &quot;build_dirs&quot;, using parallel workers if configured.</p>
<p><i>cover_modules</i></p>

<pre>  $collection-&gt;cover_modules;
</pre>
<p>Covers all modules using Docker containers. Processes the module file, then runs coverage for each module in parallel.</p> <h3>Report Generation</h3>
<p><i>generate_html</i></p>

<pre>  $collection-&gt;generate_html;
</pre>
<p>Generates HTML coverage reports for all modules in the results directory. Creates an index page, per-module pages, and an about page.</p>
<p><i>coverage_class</i></p>

<pre>  my $css_class = $collection-&gt;coverage_class($percentage);
</pre>
<p>Converts a coverage percentage to a CSS class name for HTML reports:</p>

<pre>  n/a     -&gt; &quot;na&quot;
  &lt; 75    -&gt; &quot;c0&quot;
  &lt; 90    -&gt; &quot;c1&quot;
  &lt; 100   -&gt; &quot;c2&quot;
  100     -&gt; &quot;c3&quot;
</pre>
<p><i>write_summary</i></p>

<pre>  $collection-&gt;write_summary($vars);
</pre>
<p>Writes the HTML summary pages using Template Toolkit. Called by &quot;generate_html&quot;.</p>
<p><i>write_json</i></p>

<pre>  $collection-&gt;write_json($vars);
</pre>
<p>Writes a JSON file (&quot;cpancover.json&quot;) containing coverage data for all modules.</p> <h3>Status Tracking</h3>
<p><i>is_covered</i></p>

<pre>  if ($collection-&gt;is_covered($module_dir)) { ... }
</pre>
<p>Returns true if coverage results exist for the given module directory.</p>
<p><i>is_failed</i></p>

<pre>  if ($collection-&gt;is_failed($module_dir)) { ... }
</pre>
<p>Returns true if the module has been marked as failed.</p>
<p><i>set_covered</i></p>

<pre>  $collection-&gt;set_covered($module_dir);
</pre>
<p>Marks a module as successfully covered (removes any failure marker).</p>
<p><i>set_failed</i></p>

<pre>  $collection-&gt;set_failed($module_dir);
</pre>
<p>Marks a module as failed by creating a timestamp file in the failed directory.</p> <h3>Path Methods</h3>
<p><i>made_res_dir</i></p>

<pre>  my ($path, $output) = $collection-&gt;made_res_dir;
  my ($path, $output) = $collection-&gt;made_res_dir($subdir);
</pre>
<p>Creates and returns the results directory path. If $subdir is provided, creates that subdirectory within the results directory.</p>
<p><i>covered_dir</i></p>

<pre>  my $path = $collection-&gt;covered_dir($module_dir);
</pre>
<p>Returns the path where coverage results for a module are stored.</p>
<p><i>failed_dir</i></p>

<pre>  my $path = $collection-&gt;failed_dir;
</pre>
<p>Returns the path to the directory containing failure markers.</p>
<p><i>failed_file</i></p>

<pre>  my $path = $collection-&gt;failed_file($module_dir);
</pre>
<p>Returns the path to the failure marker file for a module.</p>
<p><i>dc_file</i></p>

<pre>  my $path = $collection-&gt;dc_file;
</pre>
<p>Returns the path to the &quot;dc&quot; utility script.</p> <h3>Maintenance</h3>
<p><i>compress_old_versions</i></p>

<pre>  $collection-&gt;compress_old_versions($num_versions_to_keep);
</pre>
<p>Compresses old coverage results, keeping only the specified number of most recent versions for each module.</p>
<p><i>get_latest</i></p>

<pre>  $collection-&gt;get_latest;
</pre>
<p>Fetches and prints the latest CPAN release information using CPAN::Releases::Latest.</p> <h3>System Commands</h3>
<p><i>sys</i></p>

<pre>  my $output = $collection-&gt;sys(@command);
</pre>
<p>Runs a system command, displaying the first portion of output immediately and buffering the rest. Returns the output on success, empty string on failure.</p>
<p><i>bsys</i></p>

<pre>  my $output = $collection-&gt;bsys(@command);
</pre>
<p>Like &quot;sys&quot;, but buffers all output (no immediate display).</p>
<p><i>fsys</i></p>

<pre>  my $output = $collection-&gt;fsys(@command);
</pre>
<p>Like &quot;sys&quot;, but dies on failure.</p>
<p><i>fbsys</i></p>

<pre>  my $output = $collection-&gt;fbsys(@command);
</pre>
<p>Like &quot;bsys&quot;, but dies on failure.</p> <h2>EMBEDDED CLASSES</h2> <h3>Devel::Cover::Collection::Template::Provider</h3>
<p>A subclass of Template::Provider that provides built-in templates for HTML report generation. The following templates are available:</p>
<ul> <li>colours - CSS colour definitions</li> <li>html - Base HTML wrapper</li> <li>summary - Main index page</li> <li>about - About page</li> <li>module_by_start - Module listing by first letter</li>
</ul> <h2>DEPENDENCIES</h2>
<ul> <li>Perl 5.42.0 or later (for builtin &quot;class&quot; feature)</li> <li>Devel::Cover::DB</li> <li>JSON::MaybeXS</li> <li>Parallel::Iterator</li> <li>Template</li> <li>Time::HiRes</li>
</ul> <h2>SEE ALSO</h2>
<p>Devel::Cover, &lt;http://cpancover.com&gt;</p> <h2>AUTHOR</h2>
<p>Paul Johnson &lt;paul@pjcj.net&gt;</p> <h2>LICENCE</h2>
<p>Copyright 2014-2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available on CPAN and from my homepage: &lt;https://pjcj.net/&gt;.</p>
