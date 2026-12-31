---

title: "lcov(1)"
name: "lcov"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lcov/"
description: "lcov Capture and manipulate coverage data from lcov tracefiles or gcov"
---

<p>lcov – lcov documentation</p> <h2>NAME</h2>
<p>lcov Capture and manipulate coverage data from lcov tracefiles or gcov</p> <h2>SYNOPSIS</h2>
<p>Capture coverage data tracefile (from compiler-generated data). The lcov tracefile (".info" file) format is described in <a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;.</p><pre><code>lcov -c | --capture
    [ -d | --directory *directory* ]
    [ -k | --kernel-directory *directory* ]
    [ -o | --output-file *tracefile* ]
    [ -t | --test-name *testname* ]
    [ -b | --base-directory *directory* ]
    [ --build-directory *directory* ]
    [ --source-directory *directory* ]
    [ -i | --initial ]
    [ --all ]
    [ --gcov-tool *tool* ]
    [ --branch-coverage ]
    [ --mcdc-coverage ]
    [ --demangle-cpp [ *param* ] ]
    [ --checksum ]
    [ --no-checksum ]
    [ --no-recursion ]
    [ -f | --follow ]
    [ --sort-input ]
    [ --compat-libtool ]
    [ --no-compat-libtool ]
    [ --msg-log [ *log_file_name* ] ]
    [ --ignore-errors *errors* ]
    [ --expect-message-count *message_type=expr[,message_type=expr..]* ]
    [ --preserve ]
    [ --to-package *package* ]
    [ --from-package *package* ]
    [ --no-markers ]
    [ --external ]
    [ --no-external ]
    [ --compat *mode*\ =on|off|auto]
    [ --context-script *script_file* ]
    [ --criteria-script *script_file* ]
    [ --history-script *callback* ]
    [ --resolve-script *script_file* ]
    [ --version-script *script_file* ]
    [ --unreachable-script *callback* ]
    [ --comment *comment_string* ]
    [ --large-file *regexp* ]</code></pre><p>Generate tracefile (from compiler-generated data) with all counter values set to zero:</p><pre><code>lcov -z | --zerocounters
    [ -d | --directory *directory* ]
    [ --no-recursion ]
    [ -f | --follow ]</code></pre><p>Show coverage counts recorded in previously generated tracefiles:</p><pre><code>lcov -l | --list *tracefile*
    [ --list-full-path ]
    [ --no-list-full-path ]</code></pre><p>Aggregate multiple coverage tracefiles into one:</p><pre><code>lcov -a | --add-tracefile *tracefile_patterns*
    [ -o | --output-file *tracefile* ]
    [ --prune-tests ]
    [ --forget-test-names ]
    [ --map-functions ]
    [ --branch-coverage ]
    [ --mcdc-coverage ]
    [ --checksum ]
    [ --no-checksum ]
    [ --sort-input ]</code></pre><p>Depending on your use model, it may not be necessary to create aggregate coverage data files. For example, if your regression tests are split into multiple suites, you may want to keep separate suite data and to compare both per-suite and aggregate results over time. genhtml allows you specify tracefiles via one or more glob patterns - which enables you generate aggregate reports without explicitly generating aggregated trace files. See the genhtml man page.</p><p>Generate new tracefile from existing tracefile, keeping only data from files matching pattern:</p><pre><code>lcov -e | --extract *tracefile pattern*
    [ -o | --output-file *tracefile* ]
    [ --checksum ]
    [ --no-checksum ]</code></pre><p>Generate new tracefile from existing tracefile, removing data from files matching pattern:</p><pre><code>lcov -r | --remove *tracefile pattern*
    [ -o | --output-file *tracefile* ]
    [ --checksum ]
    [ --no-checksum ]</code></pre><p>Generate new tracefile from existing tracefiles by performing set operations on coverage data:</p><pre><code>lcov --intersect *rh_glob_pattern*
    [ -o | --output-file *tracefile* ]
    lh_glob_pattern</code></pre><p>The output will reflect</p><pre><code>(union of files matching lh_glob_patterns) intersect (union of files matching rh_glob_patterns)</code></pre><p>such that coverpoints found in both sets are merged (summed) whereas coverpoints found in only one set are dropped. Note that branch blocks are defined to be the same if and only if their block ID and the associated branch expressions list are identical. Functions are defined to be the same if their name and location are identical.</p><pre><code>lcov --subtract *rh_glob_pattern*
    [ -o | --output-file *tracefile* ]
    lh_glob_pattern</code></pre><p>The output will reflect</p><pre><code>(union of files matching lh_glob_patterns) subtract (union of files matching rh_glob_patterns)</code></pre><p>such that coverpoints found only in the set on the left will be retained and all others are dropped.</p><p>Summarize tracefile content:</p><pre><code>lcov --summary *tracefile*</code></pre><p>Print version or help message and exit:</p><pre><code>lcov [ -h | --help ]
    [ --version ]</code></pre><p>Common lcov options - supported by all the above use cases:</p><pre><code>lcov [ --keep-going ]
    [ --filter *type* ]
    [ -q | --quiet ]
    [ -v | --verbose ]
    [ --comment *comment_string* ]
    [ --debug ]
    [ --parallel | -j [*integer*] ]
    [ --memory *integer_num_Mb* ]
    [ --tempdir *dirname* ]
    [ --branch-coverage ]
    [ --mcdc-coverage ]
    [ --config-file *config-file* ]
    [ --rc *keyword*\ =\ *value* ]
    [ --profile [ *profile-file* ] ]
    [ --include *glob_pattern* ]
    [ --exclude *glob_pattern* ]
    [ --erase-functions *regexp_pattern* ]
    [ --substitute *regexp_pattern* ]
    [ --omit-lines *regexp_pattern* ]
    [ --fail-under-branches *percentage* ]
    [ --fail-under-lines *percentage* ]</code></pre><h2>DESCRIPTION</h2>
<p><b>lcov</b> is a graphical front-end for GCC's coverage testing tool gcov. It collects line, function and branch coverage data for multiple source files and creates HTML pages containing the source code annotated with coverage information. It also adds overview pages for easy navigation within the file structure.</p>
<p>Use <b>lcov</b> to collect coverage data and <b>genhtml</b> to create HTML pages. Coverage data can either be collected from the currently running Linux kernel or from a user space application. To do this, you have to complete the following preparation steps:</p>
<p>For Linux kernel coverage:</p> <p>Follow the setup instructions for the gcov-kernel infrastructure: <i>https://docs.kernel.org/dev-tools/gcov.html</i></p><p>For user space application coverage:</p> <p>Compile the application with GCC using the options &quot;-fprofile-arcs&quot; and &quot;-ftest-coverage&quot; or &quot;--coverage&quot;.</p><p>Please note that this man page refers to the output format of <b>lcov</b> as &quot;.info file&quot; or &quot;tracefile&quot; and that the output of GCOV is called &quot;.da file&quot;.</p>
<p>Also note that when printing percentages, 0% and 100% are only printed when the values are exactly 0% and 100% respectively. Other values which would conventionally be rounded to 0% or 100% are instead printed as nearest non-boundary value. This behavior is in accordance with that of the <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b> tool.</p>
<p>By default, <b>lcov</b> and related tools generate and collect line and function coverage data. Branch data is not collected or displayed by default; all tools support the <b>--branch-coverage</b> and <b>--mcdc-coverage</b> options to enable branch and MC/DC coverage, respectively - or you can permanently enable branch coverage by adding the appropriate settings to your personal, group, or site lcov configuration file. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <h2>OPTIONS</h2>
<p>In general, (almost) all <b>lcov</b> options can also be specified in a configuration file - see man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p>
<p><b>-a</b> <i>tracefile_patterns</i> <b>--add-tracefile</b> <i>tracefile_patterns</i></p> <p>Add contents of all files matching glob pattern <i>tracefile_patterns</i>.</p><p>Specify several tracefiles using the -a switch to combine the coverage data contained in these files by adding up execution counts for matching test and filename combinations.</p>
<p>The result of the add operation will be written to stdout or the tracefile specified with -o.</p>
<p>Only one of -z, -c, -a, -e, -r, -l or --summary may be specified at a time.</p>
<p><b>-b</b> <i>directory</i> <b>--base-directory</b> <i>directory</i></p> <p>Use <i>directory</i> as base directory for relative paths.</p><p>Use this option to specify the base directory of a build-environment when lcov produces error messages like:</p> 
<pre>ERROR: could not read source file /home/user/project/subdir1/subdir2/subdir1/subdir2/file.c
</pre>
<p>In this example, use /home/user/project as base directory.</p>
<p>This option is required when using lcov on projects built with libtool or similar build environments that work with a base directory, <i>i.e.</i> environments, where the current working directory when invoking the compiler is not the same directory in which the source code file is located.</p>
<p>Note that this option will not work in environments where multiple base directories are used. In that case use configuration file setting <b>geninfo_auto_base=1</b> (see man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>).</p>
<p><b>--build-directory</b> <i>build_directory</i></p> <p>search for .gcno data files from build_directory rather than adjacent to the corresponding .gcda file.</p><p>See man <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for details.</p>
<p><b>--source-directory</b> <i>dirname</i></p> <p>Add 'dirname' to the list of places to look for source files.</p><p>For relative source file paths listed in <i>e.g.</i> paths found in <i>tracefile</i>, or found in gcov output during <i>--capture</i> - possibly after substitutions have been applied - <b>lcov</b> will first look for the path from 'cwd' (where genhtml was invoked) and then from each alternate directory name in the order specified. The first location matching location is used.</p>
<p>This option can be specified multiple times, to add more directories to the source search path.</p>
<p><b>-c</b> <b>--capture</b></p> <p>Capture runtime coverage data.</p><p>By default captures the current kernel execution counts and writes the resulting coverage data to the standard output. Use the --directory option to capture counts for a user space program.</p>
<p>The result of the capture operation will be written to stdout or the tracefile specified with -o.</p>
<p>When combined with the <b>--all</b> flag, both runtime and compile-time coverage will be extracted in one step. See the description of the <b>--initial</b> flag, below.</p>
<p>See man <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>) for more details about the capture process and available options and parameters.</p>
<p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>--branch-coverage</b></p> <p>Collect and/or retain branch coverage data.</p><p>This is equivalent to using the option &quot;--rc branch_coverage=1&quot;; the option was added to better match the genhtml interface.</p>
<p><b>--mcdc-coverage</b></p> <p>Collect and retain MC/DC data.</p><p>This is equivalent to using the option &quot;--rc mcdc_coverage=1&quot;. MC/DC coverage is supported for GCC versions 14.2 and higher, or LLVM 18.1 and higher.</p>
<p>See <i>llvm2lcov --help</i> for details on MC/DC data capture in LLVM.</p>
<p>See the MC/DC section of man <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details</p>
<p><b>--checksum</b> <b>--no-checksum</b></p> <p>Specify whether to generate checksum data when writing tracefiles and/or to verify matching checksums when combining trace files.</p><p>Use --checksum to enable checksum generation or --no-checksum to disable it. Checksum generation is <b>disabled</b> by default.</p>
<p>When checksum generation is enabled, a checksum will be generated for each source code line and stored along with the coverage data. This checksum will be used to prevent attempts to combine coverage data from different source code versions.</p>
<p>If you don't work with different source code versions, disable this option to speed up coverage data processing and to reduce the size of tracefiles.</p>
<p>Note that this options is somewhat subsumed by the <b>--version-script</b> option - which does something similar, but at the 'whole file' level.</p>
<p><b>--compat</b> <i>mode</i>=<i>value*[,*mode</i>=<i>value</i>,...]</p> <p>Set compatibility mode.</p><p>Use --compat to specify that lcov should enable one or more compatibility modes when capturing coverage data. You can provide a comma-separated list of mode=value pairs to specify the values for multiple modes.</p>
<p>Valid <i>values</i> are:</p>
<p><b>on</b></p> <p>Enable compatibility mode.</p><p><b>off</b></p> <p>Disable compatibility mode.</p><p><b>auto</b></p> <p>Apply auto-detection to determine if compatibility mode is required. Note that auto-detection is not available for all compatibility modes.</p><p>If no value is specified, 'on' is assumed as default value.</p>
<p>Valid <i>modes</i> are:</p>
<p><b>libtool</b></p> <p>Enable this mode if you are capturing coverage data for a project that was built using the libtool mechanism. See also --compat-libtool.</p><p>The default value for this setting is 'on'.</p>
<p><b>hammer</b></p> <p>Enable this mode if you are capturing coverage data for a project that was built using a version of GCC 3.3 that contains a modification (hammer patch) of later GCC versions. You can identify a modified GCC 3.3 by checking the build directory of your project for files ending in the extension '.bbg'. Unmodified versions of GCC 3.3 name these files '.bb'.</p><p>The default value for this setting is 'auto'.</p>
<p><b>split_crc</b></p> <p>Enable this mode if you are capturing coverage data for a project that was built using a version of GCC 4.6 that contains a modification (split function checksums) of later GCC versions. Typical error messages when running lcov on coverage data produced by such GCC versions are 'out of memory' and 'reached unexpected end of file'.</p><p>The default value for this setting is 'auto'</p>
<p><b>--compat-libtool</b> <b>--no-compat-libtool</b></p> <p>Specify whether to enable libtool compatibility mode.</p><p>Use --compat-libtool to enable libtool compatibility mode or --no-compat-libtool to disable it. The libtool compatibility mode is <b>enabled</b> by default.</p>
<p>When libtool compatibility mode is enabled, lcov will assume that the source code relating to a .da file located in a directory named &quot;.libs&quot; can be found in its parent directory.</p>
<p>If you have directories named &quot;.libs&quot; in your build environment but don't use libtool, disable this option to prevent problems when capturing coverage data.</p>
<p><b>--config-file</b> <i>config-file</i></p> <p>Specify a configuration file to use. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details of the file format and options. Also see the <i>config_file</i> entry in the same man page for details on how to include one config file into another.</p><p>When this option is specified, neither the system-wide configuration file /etc/lcovrc, nor the per-user configuration file ~/.lcovrc is read.</p>
<p>This option may be useful when there is a need to run several instances of <b>lcov</b> with different configuration file options in parallel.</p>
<p>Note that this option must be specified in full - abbreviations are not supported.</p>
<p><b>--profile</b> [<i>profile-data-file</i>]</p> <p>Tell the tool to keep track of performance and other configuration data. If the optional <i>profile-data-file</i> is not specified, then the profile data is written to a file named with the same basename as the <i>--output-filename</i>, with suffix <i>&quot;.json&quot;</i> appended. Profile data is useful if you are trying to optimize the <b>lcov</b> implementation (see <b>$LCOV_ROOT/share/lcov/support-scripts/spreadsheet.py</b>), and can also enable faster <i>--parallel</i> execution (see the <i>&quot;--history-script&quot;</i> section of this man page).</p><p><b>--history-script</b> <i>callback</i></p> <p>Use <i>callback</i> to predict current runtime cost using observed cost from prior execution.</p><p>See man <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more information.</p>
<p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>-d</b> <i>directory</i> <b>--directory</b> <i>directory</i></p> <p>Use .da files in <i>directory</i> instead of kernel.</p><p>If you want to work on coverage data for a user space program, use this option to specify the location where the program was compiled (that's where the counter files ending with .da will be stored).</p>
<p>Note that you may specify this option more than once.</p>
<p><b>--exclude</b> <i>pattern</i></p> <p>Exclude source files matching <i>pattern</i>.</p><p>Use this switch if you want to exclude coverage data for a particular set of source files matching any of the given patterns. Multiple patterns can be specified by using multiple <b>--exclude</b> command line switches. The <i>patterns</i> will be interpreted as shell wildcard patterns (note that they may need to be escaped accordingly to prevent the shell from expanding them first).</p>
<p>Note: The pattern must be specified to match the <b>absolute</b> path of each source file. If you specify a pattern which does not seem to be correctly applied - files that you expected to be excluded still appear in the output - you can look for warning messages in the log file. <b>lcov</b> will emit a warning for every pattern which is not applied at least once.</p>
<p>Can be combined with the <b>--include</b> command line switch. If a given file matches both the include pattern and the exclude pattern, the exclude pattern will take precedence.</p>
<p><b>--erase-functions</b> <i>regexp</i></p> <p>Exclude coverage data from lines which fall within a function whose name matches the supplied regexp. Note that this is a mangled or demangled name, depending on whether the --demangle-cpp option is used or not.</p><p>Note that this option requires that you use a gcc version which is new enough to support function begin/end line reports or that you configure the tool to derive the required data - see the <b>derive_function_end_line</b> discussion in man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p>
<p><b>--substitute</b> <i>regexp_pattern</i></p> <p>Apply Perl regexp <i>regexp_pattern</i> to source file names found during processing. This is useful, for example, when the path name reported by gcov does not match your source layout and the file is not found, or in more complicated environments where the build directory structure does not match the source code layout or the layout in the projects's revision control system.</p><p>Use this option in situations where geninfo cannot find the correct path to source code files of a project. By providing a <i>regexp_pattern</i> in Perl regular expression format (see man <b><a href="/docs/linux/man/1-perlre/">perlre</a>(1) &lt;file://../man/perlre.1.html&gt;</b>), you can instruct geninfo to remove or change parts of the incorrect source path. Also see the <b>--resolve-script</b> option.</p>
<p>One or more <i>--substitution</i> patterns and/or a <i>--resolve-script</i> may be specified. When multiple patterns are specified, they are applied in the order specified, substitution patterns first followed by the resolve callback. The file search order is:</p> <dl> 
<dt>1.</dt> 
<dd>Look for file name (unmodified). <p>If the file exits: return it.</p> </dd> 
<dt>2.</dt> 
<dd>Apply all substitution patterns in order - the result of the first pattern is used as the input of the second pattern, and so forth. <p>If a file corresponding to the resulting name exists: return it.</p> </dd> 
<dt>3.</dt> 
<dd>Apply the 'resolve' callback to the final result of pattern substitutions. <p>If a file corresponding to the resulting name exists: return it.</p> </dd> 
<dt>4.</dt> 
<dd>Otherwise: return original (unmodified) file name. <p>Depending on context, the unresolved file name may or may not result in an error.</p> </dd>
</dl>
<p>Substitutions are used in multiple contexts by lcov/genhtml/geninfo:</p> <ul> <li>during <i>--capture</i>, applied to source file names found in gcov-generated coverage data files (see man <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b>).</li> <li>during <i>--capture</i>, applied to alternate <i>--build-dir</i> paths, when looking for the <i>.gcno</i> (compile time) data file corresponding to some <i>.gcda</i> (runtime) data file.</li> <li>applied to file names found in lcov data files (&quot;.info&quot; files) - <i>e.g.</i>, during lcov data aggregation or HTML and text report generation. <p>For example, substituted names are used to find source files for text-based filtering (see the <i>--filter</i> section, below) and are passed to <i>--version-script, --annotate-script,</i> and <i>-criteria-script</i> callbacks.</p> </li> <li>applied to file names found in the <i>--diff-file</i> passed to genhtml.</li>
</ul>
<p><b>Example:</b></p> <dl> 
<dt>1.</dt> 
<dd>When geninfo reports that it cannot find source file</dd>
</dl> 
<pre>/path/to/src/.libs/file.c
</pre>
<p>while the file is actually located in</p> 
<pre>/path/to/src/file.c
</pre>
<p>use the following parameter:</p> 
<pre>--substitute 's#/.libs##g'
</pre>
<p>This will remove all &quot;/.libs&quot; strings from the path.</p>
<dl> 
<dt>2.</dt> 
<dd>When geninfo reports that it cannot find source file</dd>
</dl> 
<pre>/tmp/build/file.c
</pre>
<p>while the file is actually located in</p> 
<pre>/usr/src/file.c
</pre>
<p>use the following parameter:</p> 
<pre>--substitute 's#/tmp/build#/usr/src#g'
</pre>
<p>This will change all &quot;/tmp/build&quot; strings in the path to &quot;/usr/src&quot;.</p><p><b>--omit-lines</b> <i>regexp</i></p> <p>Exclude coverage data from lines whose content matches <i>regexp</i>.</p><p>Use this switch if you want to exclude line and branch coverage data for some particular constructs in your code (<i>e.g.</i>, some complicated macro). Multiple patterns can be specified by using multiple <b>--omit-lines</b> command line switches. The <i>regexp</i> will be interpreted as perl regular expressions (note that they may need to be escaped accordingly to prevent the shell from expanding them first). If you want the pattern to explicitly match from the start or end of the line, your regexp should start and/or end with &quot;^&quot; and/or &quot;$&quot;.</p>
<p>Note that the <b>lcovrc</b> config file setting <b>lcov_excl_line = regexp</b> is similar to <b>--omit-lines.</b>. <b>--omit-lines</b> is useful if there are multiple teams each of which want to exclude certain patterns. <b>--omit-lines</b> is additive and can be specified across multiple config files whereas each call to <b>lcov_excl_line</b> overrides the previous value - and thus teams must coordinate.</p>
<p><b>--external</b> <b>--no-external</b></p> <p>Specify whether to capture coverage data for external source files.</p><p>External source files are files which are not located in one of the directories specified by <i>--directory</i> or <i>--base-directory</i>. Use <i>--external</i> to include coverpoints in external source files while capturing coverage data or <i>--no-external</i> to exclude them. If your <i>--directory</i> or <i>--base-directory</i> path contains a soft link, then actual target directory is not considered to be &quot;internal&quot; unless the <i>--follow</i> option is used.</p>
<p>The <i>--no-external</i> option is somewhat of a blunt instrument; the <i>--exclude</i> and <i>--include</i> options provide finer grained control over which coverage data is and is not included if your project structure is complex and/or <i>--no-external</i> does not do what you want.</p>
<p>Data for external source files is <b>included</b> by default.</p>
<p><b>--forget-test-names</b></p> <p>If non-zero, ignore testcase names in .info file - <i>i.e.</i>, treat all coverage data as if it came from the same testcase. This may improve performance and reduce memory consumption if user does not need per-testcase coverage summary in coverage reports.</p><p>This option can also be configured permanently using the configuration file option <i>forget_testcase_names</i>.</p>
<p><b>--prune-tests</b></p> <p>Determine list of unique tracefiles.</p><p>Use this option to determine a list of unique tracefiles from the list specified by <b>--add-tracefile</b>. A tracefile is considered to be unique if it is the only tracefile that:</p> <dl> 
<dt>1.</dt> 
<dd>contains data for a specific source file</dd> 
<dt>2.</dt> 
<dd>contains data for a specific test case name</dd> 
<dt>3.</dt> 
<dd>contains non-zero coverage data for a specific line, function or branch</dd>
</dl>
<p>Note that the list of retained files may depend on the order they are processed. For example, if <i>A</i> and <i>B</i> contain identical coverage data, then the first one we see will be retained and the second will be pruned. The file processing order is nondeterministic when the <b>--parallel</b> option is used - implying that the pruned result may differ from one execution to the next in this case.</p>
<p><b>--prune-tests</b> must be specified together with <b>--add-tracefile</b>. When specified, <b>lcov</b> will emit the list of unique files rather than combined tracefile data.</p>
<p><b>--map-functions</b></p> <p>List tracefiles with non-zero coverage for each function.</p><p>Use this option to determine the list of tracefiles that contain non-zero coverage data for each function from the list of tracefiles specified by <b>--add-tracefile</b>.</p>
<p>This option must be specified together with <b>--add-tracefile</b>. When specified, <b>lcov</b> will emit the list of functions and associated tracefiles rather than combined tracefile data.</p>
<p><b>--context-script</b> <i>script</i></p> <p>Use <i>script</i> to collect additional tool execution context information - to aid in infrastructure debugging and/or tracking.</p><p>See the genhtml man page for more details on the context script.</p>
<p><b>--criteria-script</b> <i>script</i></p> <p>Use <i>script</i> to test for coverage acceptance criteria.</p><p>See the genhtml man page for more details on the criteria script. Note that lcov does not keep track of date and owner information (see the <i>--annotate-script</i> entry in the genhtml man page) - so this information is not passed to the lcov callback.</p>
<p><b>--resolve-script</b> <i>script</i></p> <p>Use <i>script</i> to find the file path for some source file which appears in an input data file if the file is not found after applying <i>--substitute</i> patterns and searching the <i>--source-directory</i> list. This option is equivalent to the <b>resolve_script</b> config file option. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p><p><b>--version-script</b> <i>script</i></p> <p>Use <i>script</i> to get a source file's version ID from revision control when extracting data and to compare version IDs for the purpose of error checking when merging .info files.</p><p>See the genhtml man page for more details on the version script.</p>
<p><b>--unreachable-script</b> <i>module</i></p> <p>Use <i>module</i> to decide whether particular branch expressions and/or MC/DC conditions should be removed from the coverage report. This option is equivalent to the <b>unreachable_script</b> config file option. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p><p>Note that <i>&quot;module&quot;</i> is required to be a Perl module.</p>
<p>See the genhtml man page for more details.</p>
<p><b>--comment</b> <i>comment_string</i></p> <p>Append <i>comment_string</i> to list of comments emitted into output result file. This option may be specified multiple times. Comments are printed at the top of the file, in the order they were specified.</p><p>Comments may be useful to document the conditions under which the trace file was generated: host, date, environment, <i>etc.</i></p>
<p>Note that this option has no effect for lcov operations which do not write an output result file: <i>--list</i> <i>--summary</i>, <i>--prune-tests</i>, and <i>--map-functions</i>.</p>
<p>See the <b>geninfo</b> man page for a description of the comment format in the result file.</p>
<p><b>-e</b> <i>tracefile pattern</i> <b>--extract</b> <i>tracefile pattern</i></p> <p>Extract data from <i>tracefile</i>.</p><p>Use this switch if you want to extract coverage data for only a particular set of files from a tracefile. Additional command line parameters will be interpreted as shell wildcard patterns (note that they may need to be escaped accordingly to prevent the shell from expanding them first). Every file entry in <i>tracefile</i> which matches at least one of those patterns will be extracted.</p>
<p>Note: The pattern must be specified to match the <b>absolute</b> path of each source file.</p>
<p>The result of the extract operation will be written to stdout or the tracefile specified with -o.</p>
<p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>-f</b> <b>--follow</b></p> <p>Follow links when searching for .da files.</p><p><b>--large-file</b> <i>regexp</i></p> <p>See the <i>--large-file</i> section of man <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for details.</p><p><b>--from-package</b> <i>package</i></p> <p>Use .da files in <i>package</i> instead of kernel or directory.</p><p>Use this option if you have separate machines for build and test and want to perform the .info file creation on the build machine. See --to-package for more information.</p>
<p><b>--sort-input</b></p> <p>Specify whether to sort file names before capture and/or aggregation. Sorting reduces certain types of processing order-dependent output differences. See the <b>sort_input</b> section in man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p><p><b>--gcov-tool</b> <i>tool</i></p> <p>Specify the location of the gcov tool.</p><p>See the geninfo man page for more details.</p>
<p><b>-h</b> <b>--help</b></p> <p>Print a short help text, then exit.</p><p><b>--include</b> <i>pattern</i></p> <p>Include source files matching <i>pattern</i>.</p><p>Use this switch if you want to include coverage data for only a particular set of source files matching any of the given patterns. Multiple patterns can be specified by using multiple <b>--include</b> command line switches. The <i>patterns</i> will be interpreted as shell wildcard patterns (note that they may need to be escaped accordingly to prevent the shell from expanding them first).</p>
<p>Note: The pattern must be specified to match the <b>absolute</b> path of each source file.</p>
<p>If you specify a pattern which does not seem to be correctly applied - files that you expected to be included in the output do not appear - lcov will generate an error message of type 'unused'. See the --ignore-errors option for how to make lcov ignore the error or turn it into a warning.</p>
<p><b>--msg-log</b> [<i>log_file_name</i>]</p> <p>Specify location to store error and warning messages (in addition to writing to STDERR). If <i>log_file_name</i> is not specified, then default location is used.</p><p><b>--ignore-errors</b> <i>errors</i></p> <p>Specify a list of errors after which to continue processing.</p><p>Use this option to specify a list of one or more classes of errors after which lcov should continue processing instead of aborting. Note that the tool will generate a warning (rather than a fatal error) unless you ignore the error two (or more) times:</p> 
<pre>lcov ... --ignore-errors source,source ...
</pre>
<p><i>errors</i> can be a comma-separated list of the following keywords:</p>
<p><b>branch</b></p> <p>branch ID (2nd field in the .info file 'BRDA' entry) does not follow expected integer sequence.</p><p><b>callback</b></p> <p>Version script error.</p><p><b>child</b></p> <p>child process returned non-zero exit code during <i>--parallel</i> execution. This typically indicates that the child encountered an error: see the log file immediately above this message. In contrast: the <b>parallel</b> error indicates an unexpected/unhandled exception in the child process - not a 'typical' lcov error.</p><p><b>corrupt</b></p> <p>corrupt/unreadable file found.</p><p><b>count</b></p> <p>An excessive number of messages of some class have been reported - subsequent messages of that type will be suppressed. The limit can be controlled by the 'max_message_count' variable. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p><p><b>deprecated</b></p> <p>You are using a deprecated option. This option will be removed in an upcoming release - so you should change your scripts now.</p><p><b>empty</b></p> <p>the .info data file is empty (<i>e.g.</i>, because all the code was 'removed' or excluded.</p><p><b>excessive</b></p> <p>your coverage data contains a suspiciously large 'hit' count which is unlikely to be correct - possibly indicating a bug in your toolchain. See the <i>excessive_count_threshold</i> section in man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p><p><b>fork</b></p> <p>Unable to create child process during <i>--parallel</i> execution.</p><p>If the message is ignored ( <i>--ignore-errors fork</i> ), then genhtml will wait a brief period and then retry the failed execution.</p>
<p>If you see continued errors, either turn off or reduce parallelism, set a memory limit, or find a larger server to run the task.</p>
<p><b>format</b></p> <p>Unexpected syntax or value found in .info file - for example, negative number or zero line number encountered.</p><p><b>gcov</b></p> <p>the gcov tool returned with a non-zero return code.</p><p><b>graph</b></p> <p>the graph file could not be found or is corrupted.</p><p><b>inconsistent</b></p> <p>your coverage data is internally inconsistent: it makes two or more mutually exclusive claims. For example, some expression is marked as both an exception branch and not an exception branch. (See man <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details.</p><p><b>internal</b></p> <p>internal tool issue detected. Please report this bug along with a testcase.</p><p><b>mismatch</b></p> <p>Inconsistent entries found in trace file:</p>
<ul> <li>branch expression (3rd field in the .info file 'BRDA' entry) of merge data does not match, or</li> <li>function execution count (FNDA:...) but no function declaration (FN:...).</li>
</ul>
<p><b>missing</b></p> <p>File does not exist or is not readable.</p><p><b>negative</b></p> <p>negative 'hit' count found.</p><p>Note that negative counts may be caused by a known GCC bug - see</p> <p>&lt;https://gcc.gnu.org/bugzilla/show_bug.cgi?id=68080&gt;</p><p>and try compiling with &quot;-fprofile-update=atomic&quot;. You will need to recompile, re-run your tests, and re-capture coverage data.</p>
<p><b>package</b></p> <p>a required perl package is not installed on your system. In some cases, it is possible to ignore this message and continue - however, certain features will be disabled in that case.</p><p><b>parallel</b></p> <p>various types of errors related to parallelism - <i>i.e.</i>, a child process died due to an error. The corresponding error message appears in the log file immediately before the <i>parallel</i> error.</p><p>If you see an error related to parallel execution that seems invalid, it may be a good idea to remove the --parallel flag and try again. If removing the flag leads to a different result, please report the issue (along with a testcase) so that the tool can be fixed.</p>
<p><b>parent</b></p> <p>the parent process exited while child was active during <i>--parallel</i> execution. This happens when the parent has encountered a fatal error - <i>e.g.</i> an error in some other child which was not ignored. This child cannot continue working without its parent - and so will exit.</p><p><b>range</b></p> <p>Coverage data refers to a line number which is larger than the number of lines in the source file. This can be caused by a version mismatch or by an issue in the <i>gcov</i> data.</p><p><b>source</b></p> <p>the source code file for a data set could not be found.</p><p><b>unreachable</b></p> <p>a coverpoint (line, branch, function, or MC/DC) within an &quot;unreachable&quot; region is executed (hit); either the code, directive placement, or both are wrong. If the error is ignored, the offending coverpoint is retained (not excluded) or not, depending on the value of the <i>retain_unreachable_coverpoints_if_executed</i> configuration parameter. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> and the <i>&quot;Exclusion markers&quot;</i> section of man <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for more information.</p><p><b>unsupported</b></p> <p>the requested feature is not supported for this tool configuration. For example, function begin/end line range exclusions use some GCOV features that are not available in older GCC releases.</p><p><b>unused</b></p> <p>the include/exclude/erase/omit/substitute pattern did not match any file pathnames.</p><p><b>usage</b></p> <p>unsupported usage detected - <i>e.g.</i> an unsupported option combination.</p><p><b>utility</b></p> <p>a tool called during processing returned an error code (<i>e.g.</i>, 'find' encountered an unreadable directory).</p><p><b>version</b></p> <p>revision control IDs of the file which we are trying to merge are not the same - line numbering and other information may be incorrect.</p><p>Also see man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a discussion of the 'max_message_count' parameter which can be used to control the number of warnings which are emitted before all subsequent messages are suppressed. This can be used to reduce log file volume.</p>
<p><b>--expect-message-count message_type:expr[,message_type:expr]</b></p> <p>Give <b>lcov</b> a constraint on the number of messages of one or more types which are expected to be produced during execution. If the constraint is not true, then generate an error of type <i>&quot;count&quot;</i> (see above).</p><p>See man <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details about the flag, as well as the <i>&quot;expect_message_count&quot;</i> section in man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a description of the equivalent configuration file option.</p>
<p><b>--keep-going</b></p> <p>Do not stop if error occurs: attempt to generate a result, however flawed.</p><p>This command line option corresponds to the <i>stop_on_error [0|1]</i> lcovrc option. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more details.</p>
<p><b>--preserve</b></p> <p>Preserve intermediate data files generated by various steps in the tool - <i>e.g.</i>, for debugging. By default, these files are deleted.</p><p><b>--filter</b> <i>filters</i></p> <p>Specify a list of coverpoint filters to apply to input data. See the genhtml man page for details.</p><p><b>--demangle-cpp</b> [<i>param</i>]</p> <p>Demangle C++ function names. See the genhtml man page for details.</p><p><b>-i</b> <b>--initial</b></p> <p>Capture initial zero coverage data - <i>i.e.</i>, from the compile-time '.gcno' data files. Also see the <b>--all</b> flag, which tells the tool to capture both compile-time ('.gcno') and runtime ('.gcda') data at the same time.</p><p>Run lcov with -c and this option on the directories containing .bb, .bbg or .gcno files before running any test case. The result is a &quot;baseline&quot; coverage data file that contains zero coverage for every instrumented line. Combine this data file (using lcov -a) with coverage data files captured after a test run to ensure that the percentage of total lines covered is correct even when not all source code files were loaded during the test.</p>
<p>Recommended procedure when capturing data for a test case:</p> <dl> 
<dt>1.</dt> 
<dd>create baseline coverage data file</dd>
</dl> 
<pre># lcov -c -i -d appdir -o app_base.info
</pre>
<dl> 
<dt>2.</dt> 
<dd>perform test</dd>
</dl> 
<pre># appdir/test
</pre>
<dl> 
<dt>3.</dt> 
<dd>create test coverage data file</dd>
</dl> 
<pre># lcov -c -d appdir -o app_test.info
</pre>
<dl> 
<dt>4.</dt> 
<dd>combine baseline and test coverage data</dd>
</dl> 
<pre># lcov -a app_base.info -a app_test.info -o app_total.info
</pre>
<p>The above 4 steps are equivalent to</p> 
<pre># lcov --capture --all -o app_total.info -d appdir
</pre>
<p>The combined compile- and runtime data will produce a different result than capturing runtime data alone if your project contains some compilation units which are not used in any of your testcase executables or shared libraries - that is, there are some '.gcno' (compile time) data files that do not have matching '.gcda' (runtime) data files. In that case, the runtime-only report will not contain any coverpoints from the unused files, whereas those coverpoints will appear (with all zero 'hit' counts) in the combined report.</p>
<p>The <b>--initial</b> flag is ignored except in <b>--capture</b> mode. The <b>--all</b> flag is ignored if the <b>--initial</b> flag is specified.</p>
<p><b>-k</b> <i>subdirectory</i> <b>--kernel-directory</b> <i>subdirectory</i></p> <p>Capture kernel coverage data only from <i>subdirectory</i>.</p><p>Use this option if you don't want to get coverage data for all of the kernel, but only for specific subdirectories. This option may be specified more than once.</p>
<p>Note that you may need to specify the full path to the kernel subdirectory depending on the version of the kernel gcov support.</p>
<p><b>-l</b> <i>tracefile</i> <b>--list</b> <i>tracefile</i></p> <p>List the contents of the <i>tracefile</i>.</p><p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>--list-full-path</b> <b>--no-list-full-path</b></p> <p>Specify whether to show full paths during list operation.</p><p>Use --list-full-path to show full paths during list operation or --no-list-full-path to show shortened paths. Paths are <b>shortened</b> by default.</p>
<p><b>--no-markers</b></p> <p>Use this option if you want to get coverage data without regard to exclusion markers in the source code file. See <b>geninfo (1)</b> for details on exclusion markers.</p><p><b>--no-recursion</b></p> <p>Use this option if you want to get coverage data for the specified directory only without processing subdirectories.</p><p><b>-o</b> <i>tracefile</i> <b>--output-file</b> <i>tracefile</i></p> <p>Write data to <i>tracefile</i> instead of stdout.</p><p>Specify &quot;-&quot; as a filename to use the standard output.</p>
<p>By convention, lcov-generated coverage data files are called &quot;tracefiles&quot; and should have the filename extension &quot;.info&quot;.</p>
<p><b>-v</b> <b>--verbose</b></p> <p>Increment informational message verbosity. This is mainly used for script and/or flow debugging - <i>e.g.</i>, to figure out which data file are found, where. Also see the --quiet flag.</p><p>Messages are sent to stdout unless there is no output file (<i>i.e.</i>, if the coverage data is written to stdout rather than to a file) and to stderr otherwise.</p>
<p><b>-q</b> <b>--quiet</b></p> <p>Decrement informational message verbosity.</p><p>Decreased verbosity will suppress 'progress' messages for example - while error and warning messages will continue to be printed.</p>
<p><b>--debug</b></p> <p>Increment 'debug messages' verbosity. This is useful primarily to developers who want to enhance the lcov tool suite.</p><p><b>--parallel</b> [<i>integer</i>] <b>-j</b> [<i>integer</i>]</p> <p>Specify parallelism to use during processing (maximum number of forked child processes). If the optional integer parallelism parameter is zero or is missing, then use to use up the number of cores on the machine. Default is to use a single process (no parallelism).</p><p>Also see the <i>memory, memory_percentage, max_fork_fails</i> and <i>fork_fail_timeout</i> entries in man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>. A previously generated execution profile may help to enable better utilization and faster parallel execution. See the <i>&quot;--profile&quot;</i> and <i>&quot;--history&quot;</i> sections of this man page.</p>
<p><b>--memory</b> <i>integer</i></p> <p>Specify the maximum amount of memory to use during parallel processing, in Mb. Effectively, the process will not fork() if this limit would be exceeded. Default is 0 (zero) - which means that there is no limit.</p><p>This option may be useful if the compute farm environment imposes strict limits on resource utilization such that the job will be killed if it tries to use too many parallel children - but the user does now know a priori what the permissible maximum is. This option enables the tool to use maximum parallelism - up to the limit imposed by the memory restriction.</p>
<p>The configuration file <i>memory_percentage</i> option provided another way to set the maximum memory consumption. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p>
<p><b>--rc</b> <i>keyword</i>=<i>value</i></p> <p>Override a configuration directive.</p><p>Use this option to specify a <i>keyword</i>=<i>value</i> statement which overrides the corresponding configuration statement in the lcovrc configuration file. You can specify this option more than once to override multiple configuration statements. See man <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a list of available keywords and their meaning.</p>
<p><b>-r</b> <i>tracefile pattern</i> <b>--remove</b> <i>tracefile pattern</i></p> <p>Remove data from <i>tracefile</i>.</p><p>Use this switch if you want to remove coverage data for a particular set of files from a tracefile. Additional command line parameters will be interpreted as shell wildcard patterns (note that they may need to be escaped accordingly to prevent the shell from expanding them first). Every file entry in <i>tracefile</i> which matches at least one of those patterns will be removed.</p>
<p>Note: The pattern must be specified to match the <b>absolute</b> path of each source file.</p>
<p>The result of the remove operation will be written to stdout or the tracefile specified with -o.</p>
<p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>--summary</b> <i>tracefile</i></p> <p>Show summary coverage information for the specified tracefile.</p><p>Note that you may specify this option more than once.</p>
<p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>--fail-under-branches</b> <i>percentage</i></p> <p>Use this option to tell lcov to exit with a status of 1 if the total branch coverage is less than <i>percentage</i>.</p><p><b>--fail-under-lines</b> <i>percentage</i></p> <p>Use this option to tell lcov to exit with a status of 1 if the total line coverage is less than <i>percentage</i>.</p><p><b>-t</b> <i>testname</i> <b>--test-name</b> <i>testname</i></p> <p>Specify test name to be stored in the tracefile.</p><p>This name identifies a coverage data set when more than one data set is merged into a combined tracefile (see option -a).</p>
<p>Valid test names can consist of letters, decimal digits and the underscore character (&quot;_&quot;).</p>
<p><b>--to-package</b> <i>package</i></p> <p>Store .da files for later processing.</p><p>Use this option if you have separate machines for build and test and want to perform the .info file creation on the build machine. To do this, follow these steps:</p>
<p>On the test machine:</p> <ul> <li>run the test</li> <li>run lcov -c [-d directory] --to-package <i>file</i></li> <li>copy <i>file</i> to the build machine</li>
</ul>
<p>On the build machine:</p> <dl> 
<dt>•</dt> 
<dd>run lcov -c --from-package <i>file</i> [-o and other options]</dd>
</dl>
<p>This works for both kernel and user space coverage data. Note that you might have to specify the path to the build directory using -b with either --to-package or --from-package. Note also that the package data must be converted to a .info file before recompiling the program or it will become invalid.</p>
<p><b>--version</b></p> <p>Print version number, then exit.</p><p><b>-z</b> <b>--zerocounters</b></p> <p>Reset all execution counts to zero.</p><p>By default tries to reset kernel execution counts. Use the --directory option to reset all counters of a user space program.</p>
<p>Only one of -z, -c, -a, -e, -r, -l, --diff or --summary may be specified at a time.</p>
<p><b>--tempdir</b> <i>dirname</i></p> <p>Write temporary and intermediate data to indicated directory. Default is &quot;/tmp&quot;.</p><h2>FILES</h2>
<p><i>/etc/lcovrc</i></p> <p>The system-wide configuration file.</p><p><i>~/.lcovrc</i></p> <p>The per-user configuration file.</p><h2>AUTHOR</h2>
<p>Peter Oberparleiter &lt;&lt;Peter.Oberparleiter@de.ibm.com&gt;&gt;</p>
<p>Henry Cox &lt;&lt;henry.cox@mediatek.com&gt;&gt;</p> <p>Filtering, error management, parallel execution sections.</p><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>, <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>, <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gendesc/">gendesc</a>(1) &lt;file://../man/gendesc.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b> <b>llvm2lcov(1) &lt;file://../man/llvm2lcov.1.html&gt;</b> <b>py2lcov(1) &lt;file://../man/py2lcov.1.html&gt;</b> <b>perl2lcov(1) &lt;file://../man/perl2lcov.1.html&gt;</b></p>
<p><i>https://github.com/linux-test-project/lcov</i></p> <h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
