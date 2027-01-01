---

title: "geninfo(1)"
name: "geninfo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geninfo/"
description: "geninfo – geninfo documentation"
---

<p>geninfo – geninfo documentation</p> <h2>NAME</h2> <dl> 
<dt><b>geninfo</b></dt> 
<dd>Generate tracefiles from GCOV coverage data files</dd>
</dl><h2>SYNOPSIS</h2>
<pre><code>geninfo
         [-h | --help]
         [--version]
         [-q | --quiet]
         [-v | --verbose]
         [--debug]
         [--comment *comment-string*]
         [-i | --initial]
         [--all]
         [-t | --test-name *test-name*]
         [-o | --output-filename *filename*]
         [-f | --follow]
         [-b | --base-directory *directory*]
         [--build-directory *directory*]
         [--branch-coverage]
         [--mcdc-coverage]
         [--checksum]
         [--no-checksum]
         [--compat-libtool]
         [--no-compat-libtool]
         [--gcov-tool *tool*]
         [--parallel | -j [*integer*]]
         [--large-file *regexp*]
         [--memory *integer_num_Mb*]
         [--msg-log [*log_file_name*]]
         [--ignore-errors *errors*]
         [--expect-message-count *message_type* = *expr* [,*message_type* = *expr* ..]]
         [--keep-going]
         [--preserve]
         [--filter *type*]
         [--demangle-cpp [param]]
         [--no-recursion]
         [--external]
         [--no-external]
         [--sort-input]
         [--config-file *config-file*]
         [--no-markers]
         [--profile [*profile-file*]]
         [--history-script *callback*]
         [--compat *mode* = on|off|auto]
         [--rc *keyword* = *value*]
         [--include *glob_pattern*]
         [--exclude *glob_pattern*]
         [--erase-functions *regexp_pattern*]
         [--substitute *regexp_pattern*]
         [--omit-lines *regexp_pattern*]
         [--fail-under-branches *percentage*]
         [--fail-under-lines *percentage*]
         [--forget-test-names]
         [--context-script *script_file*]
         [--criteria-script *script_file*]
         [--resolve-script *script_file*]
         [--version-script *script_file*]
         [--unreachable-script *module_file*]
         [--tempdir *dirname*]
         *directory*</code></pre><h2>DESCRIPTION</h2>
<p>Use <b>geninfo</b> to create LCOV tracefiles from GCC and LLVM/Clang coverage data files (see <b>--gcov-tool</b> for considerations when working with LLVM). You can use <b>genhtml</b> to create an HTML report from a tracefile.</p>
<p>Note that <b>geninfo</b> is called by <b>lcov --capture</b>, so there is typically no need to call it directly.</p>
<p>Unless the <b>--output-filename</b> option is specified <b>geninfo</b> writes its output to one file with .info filename extension per input file.</p>
<p>Note also that the current user needs write access to both <i>directory</i> as well as to the original source code location. This is necessary because some temporary files have to be created there during the conversion process.</p>
<p>By default, <b>geninfo</b> collects line and function coverage data. Neither branch nor MC/DC data is collected by default; you can use the <b>--branch-coverage</b> and <b>--mcdc-coverage</b> command line options to enable them, or you can permanently enable them by adding <b>branch_coverage = 1</b> and/or <b>mcdc_coverage = 1</b> to your personal, group, or site lcov configuration file. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <h3>File types</h3>
<p>A <b>tracefile</b> is a coverage data file in the format used by all LCOV tools such as <b>geninfo</b>, <b>lcov</b>, and <b>genhtml</b>. By convention, tracefiles have a .info filename extension. See &quot;Tracefile format&quot; below for a description of the file format.</p>
<p>A <b>.gcda file</b> is a compiler-specific file containing run-time coverage data. It is created and updated when a program compiled with GCC/LLVM's <b>--coverage</b> option is run to completion. <b>geninfo</b> reads .gcda files in its default mode of operation. Note: earlier compiler versions used the .da filename extension for this file type.</p>
<p>A <b>.gcno file</b> is a compiler-specific file containing static, compile-time coverage data. It is created when source code is compiled with GCC/LLVM's <b>--coverage</b> option. <b>geninfo</b> reads .gcno files when option <b>--initial</b> is specified. Note: earlier compiler versions used .bb and .bbg filename extensions for this file type.</p>
<p>A <b>.gcov file</b> is a textual or JSON representation of the data found in .gcda and .gcno files. It is created by the <b>gcov</b> tools that is part of GCC (see <b>--gcov-tool</b> for LLVM considerations). There are multiple gcov file format versions, including textual, intermediate, and JSON format. <b>geninfo</b> internally uses <b>gcov</b> to extract coverage data from .gcda and .gcno files using the best supported gcov file format.</p>
<p>See the <b>gcov</b> man page for more information on .gcda, .gcno and .gcov output formats.</p> <h3>Exclusion markers</h3>
<p>To exclude specific lines of code from a tracefile, you can add exclusion markers to the source code. Similarly, you can mark specific regions of code as &quot;unreachable&quot;. An &quot;unreachable&quot; error message is generated if any coverpoints in unreachable regions are executed (<i>i.e.,</i> have non-zero hit counts. See the <i>retain_unreachable_coverpoints_if_executed</i> section in <b>lcovrc(1) &lt;file://../man/lcovrc.1.html&gt;</b> for a description of the actions taken in this case.</p>
<p>Additionally you can exclude specific branches or MC/DC expressions without excluding the involved lines from line and function coverage.</p>
<p>Exclusion markers are keywords which can for example be added in the form of a comment. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> how to override the exclusion keywords (<i>e.g.,</i> to reuse markers inserted for other tools or to generate reports with different sets of excluded regions).</p>
<p>The following markers are recognized by geninfo:</p> <dl> 
<dt><b><b>LCOV_EXCL_LINE</b></b></dt> 
<dd>Lines containing this marker will be excluded.</dd> 
<dt><b><b>LCOV_EXCL_START</b></b></dt> 
<dd>Marks the beginning of an excluded section. The current line is part of this section.</dd> 
<dt><b><b>LCOV_EXCL_STOP</b></b></dt> 
<dd>Marks the end of an excluded section. The current line not part of this section.</dd> 
<dt><b><b>LCOV_UNREACHABLE_LINE</b></b></dt> 
<dd>If the marked line is 'hit', then generate an error: we believe the marked code is unreachable and so there is a bug in the code, the placement of the directive, or both. Lines containing this marker will be excluded from reporting. Apart from error reporting, this directive is equivalent to <i>LCOV_EXCL_LINE.</i></dd> 
<dt><b><b>LCOV_UNREACHABLE_START</b></b></dt> 
<dd>Marks the beginning of an unreachable section of code. The current line in part of this region. As described in the <i>LCOV_UNREACHABLE_LINE</i> section, above: an error is generated if any code in the region is hit, but the code is excluded from reporting.</dd> 
<dt><b><b>LCOV_UNREACHABLE_STOP</b></b></dt> 
<dd>Marks the end of the region of unreachable code. The current line not part of this section.</dd> 
<dt><b><b>LCOV_EXCL_BR_LINE</b></b></dt> 
<dd>Lines containing this marker will be excluded from branch coverage.</dd> 
<dt><b><b>LCOV_EXCL_BR_START</b></b></dt> 
<dd>Marks the beginning of a section which is excluded from branch coverage. The current line is part of this section.</dd> 
<dt><b><b>LCOV_EXCL_BR_STOP</b></b></dt> 
<dd>Marks the end of a section which is excluded from branch coverage. The current line not part of this section.</dd> 
<dt><b><b>LCOV_EXCL_EXCEPTION_BR_LINE</b></b></dt> 
<dd>Lines containing this marker will be excluded from exception branch coverage: Exception branches will be ignored, but non-exception branches will not be affected.</dd> 
<dt><b><b>LCOV_EXCL_EXCEPTION_BR_START</b></b></dt> 
<dd>Marks the beginning of a section which is excluded from exception branch coverage. The current line is part of this section.</dd> 
<dt><b><b>LCOV_EXCL_EXCEPTION_BR_STOP</b></b></dt> 
<dd>Marks the end of a section which is excluded from exception branch coverage. The current line not part of this section.</dd>
</dl><p>In addition, <b>geninfo</b> also supports the <i>&quot;--unreachable-script&quot;</i> option. This provides a mechanism to exclude particular branch expressions and/or MC/DC conditions from coverage reports. A simple sample callback can be found in:</p> <p><b>bin</b>/unreach.pm.</p><p>This sample callback adds support for branch-specific and condition-specific exclusion, specified by end-of-line annotations in the source code:</p> <dl> 
<dt><b><b>LCOV_EXCLUDE_BRANCH (expressionId[,blockId])+</b></b></dt> 
<dd>One or more space-separated branch exclusions may specified.</dd>
</dl> <dl> 
<dt><b><b>expressionId</b>:</b></dt> 
<dd>decimal integer which specifies which branch to exclude. An error is generated if the index is invalid</dd> 
<dt><b><b>blockId</b></b></dt> 
<dd>decimal integer which specified the block index which contains the excluded expression. An error is generated if the block index is invalid. If there is only one branch block at this location, then the block ID does not need to be specified</dd>
</dl>
<dl> 
<dt><b><b>LCOV_UNREACHABLE_COND ([groupSize,]conditionId(t|f))+</b></b></dt> 
<dd>One or more space-separated MC/DC exclusions may specified.</dd>
</dl> <dl> 
<dt><b><b>groupSize</b></b></dt> 
<dd>decimal integer which specified the group which contains the excluded condition. An error is generated if the groupSize is invalid. If there is only one MC/DC group at this location, then the groupSize does not need to be specified.</dd> 
<dt><b><b>conditionId</b></b></dt> 
<dd>decimal integer which specifies which condition to exclude. An error is generated if the index is invalid</dd> 
<dt><b><b>sense</b></b></dt> 
<dd>'t' or 'f': the value of the condition which is unreachable</dd>
</dl>
<p>For example, the line:</p> 
<pre>code // LCOV_EXCLUDE_BRANCH 0,1 3 LCOV_EXCLUDE_CONDITION 0f
</pre>
<p>will exclude branch expressions 1 and 3 from block 0 (or generate an error if there is more than one branch block on this line), and the 'false' sense of condition 0 (or generate an error if there is more than one MC/DC group on this line).</p>
<p>One way to determine the branch and/or condition ID in order to exclude them is to generate an HTML report without exclusions then hover the mouse over the colorized branch/condition region and read the IDs from the tooltip popup. Another way is to simply read the BRDA/MCDC entries in coverage data file.</p>
<p>See the comment at the top of the sample script for more details.</p> <h2>OPTIONS</h2>
<p>In general, (almost) all <b>geninfo</b> options can also be specified in your personal, group, project, or site configuration file - see the <i>--config-file</i> section, below, and <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <dl> 
<dt><b><b>-b</b>, <b>--base-directory</b> <i>directory</i></b></dt> 
<dd>Use <i>directory</i> as base directory for relative paths.</dd>
</dl> <p>Use this option to specify the base directory of a build-environment when geninfo produces error messages like:</p> 
<pre>ERROR: could not read source file /home/user/project/subdir1/subdir2/subdir1/subdir2/file.c
</pre>
<p>In this example, use /home/user/project as base directory.</p>
<p>This option is required when using geninfo on projects built with libtool or similar build environments that work with a base directory, <i>i.e.</i> environments, where the current working directory when invoking the compiler is not the same directory in which the source code file is located.</p>
<p>Note that this option will not work in environments where multiple base directories are used. In that case use configuration file setting <b>geninfo_auto_base=1</b> (see <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>).</p>
<dl> 
<dt><b><b>--build-directory</b> <i>build_dir</i></b></dt> 
<dd>Search for .gcno data files from <i>build_dir</i> rather finding them only adjacent to the corresponding .o and/or .gcda file. <p>By default, geninfo expects to find the .gcno and .gcda files (compile- and run-time data, respectively) in the same directory.</p> <p>When this option is used:</p> </dd>
</dl> 
<pre>geninfo path1 --build-directory path2 ...
</pre>
<p>then geninfo will look for .gcno file</p> 
<pre>path2/relative/path/to/da_base.gcno
</pre>
<p>when it finds .gcda file</p> 
<pre>path1/relative/path/to/da_base.gcda.
</pre>
<p>Use this option when you have used the <i>GCOV_PREFIX</i> environment variable to direct the gcc or llvm runtime environment to write coverage data files to somewhere other than the directory where the code was originally compiled. See <b><a href="/docs/linux/man/1-gcc/">gcc</a>(1) &lt;file://../man/gcc.1.html&gt;</b> and/or search for <i>GCOV_PREFIX</i> and <i>GCOV_PREFIX_STRIP</i>.</p>
<p>This option can be used several times to specify multiple alternate directories to look for .gcno files. This may be useful if your application uses code which is compiled in many separate locations - for example, common libraries that are shared between teams.</p>
<dl> 
<dt><b><b>--source-directory</b> <i>dirname</i></b></dt> 
<dd>Add 'dirname' to the list of places to look for source files. <p>For relative source file paths found in the gcov data - possibly after substitutions have been applied, <b>geninfo</b> will first look for the path from 'cwd' (where genhtml was invoked) and then from each alternate directory name in the order specified. The first location matching location is used.</p> <p>This option can be specified multiple times, to add more directories to the source search path.</p> </dd> 
<dt><b><b>--branch-coverage</b></b></dt> 
<dd>Collect and retain branch coverage data. <p>This is equivalent to using the option &quot;--rc branch_coverage=1&quot;; the option was added to better match the genhtml interface.</p> </dd> 
<dt><b><b>--mcdc-coverage</b></b></dt> 
<dd>Collect and retain MC/DC data. <p>This is equivalent to using the option &quot;--rc mcdc_coverage=1&quot;. MC/DC coverage capture is supported for GCC versions 14.2 and higher, or LLVM versions 18.1 and higher.</p> <p>See <i>llvm2lcov --help</i> for details on MC/DC data capture in LLVM.</p> <p>See the MC/DC section of <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details.</p> </dd> 
<dt><b><b>--checksum</b>, <b>--no-checksum</b></b></dt> 
<dd>Specify whether to generate checksum data when writing tracefiles.</dd>
</dl> <p>Use <b>--checksum</b> to enable checksum generation or <b>--no-checksum</b> to disable it. Checksum generation is <b>disabled</b> by default.</p><p>When checksum generation is enabled, a checksum will be generated for each source code line and stored along with the coverage data. This checksum will be used to prevent attempts to combine coverage data from different source code versions.</p>
<p>If you don't work with different source code versions, disable this option to speed up coverage data processing and to reduce the size of tracefiles.</p>
<p>Note that this options is somewhat subsumed by the <b>--version-script</b> option - which does something similar, but at the 'whole file' level.</p>
<dl> 
<dt><b><b>--compat</b> <i>mode</i> = <i>value</i> [,*mode* = <i>value</i>,...]</b></dt> 
<dd>Set compatibility mode. <p>Use <b>--compat</b> to specify that geninfo should enable one or more compatibility modes when capturing coverage data. You can provide a comma-separated list of mode=value pairs to specify the values for multiple modes.</p> <p>Valid <i>values</i> are:</p> </dd>
</dl> <dl> 
<dt><b><b>on</b></b></dt> 
<dd>Enable compatibility mode.</dd> 
<dt><b><b>off</b></b></dt> 
<dd>Disable compatibility mode.</dd> 
<dt><b><b>auto</b></b></dt> 
<dd>Apply auto-detection to determine if compatibility mode is required. Note that auto-detection is not available for all compatibility modes.</dd>
</dl>
<p>If no value is specified, 'on' is assumed as default value.</p>
<p>Valid <i>modes</i> are:</p> <dl> 
<dt><b><b>libtool</b></b></dt> 
<dd>Enable this mode if you are capturing coverage data for a project that was built using the libtool mechanism. See also <b>--compat-libtool</b>. <p>The default value for this setting is 'on'.</p> </dd> 
<dt><b><b>hammer</b></b></dt> 
<dd>Enable this mode if you are capturing coverage data for a project that was built using a version of GCC 3.3 that contains a modification (hammer patch) of later GCC versions. You can identify a modified GCC 3.3 by checking the build directory of your project for files ending in the extension .bbg. Unmodified versions of GCC 3.3 name these files .bb. <p>The default value for this setting is 'auto'.</p> </dd> 
<dt><b><b>split_crc</b></b></dt> 
<dd>Enable this mode if you are capturing coverage data for a project that was built using a version of GCC 4.6 that contains a modification (split function checksums) of later GCC versions. Typical error messages when running geninfo on coverage data produced by such GCC versions are 'out of memory' and 'reached unexpected end of file'. <p>The default value for this setting is 'auto'.</p> </dd>
</dl>
<dl> 
<dt><b><b>--compat-libtool</b>, <b>--no-compat-libtool</b></b></dt> 
<dd>Specify whether to enable libtool compatibility mode.</dd>
</dl> <p>Use <b>--compat-libtool</b> to enable libtool compatibility mode or <b>--no-compat-libtool</b> to disable it. The libtool compatibility mode is <b>enabled</b> by default.</p><p>When libtool compatibility mode is enabled, geninfo will assume that the source code relating to a .gcda file located in a directory named &quot;.libs&quot; can be found in its parent directory.</p>
<p>If you have directories named &quot;.libs&quot; in your build environment but don't use libtool, disable this option to prevent problems when capturing coverage data.</p>
<dl> 
<dt><b><b>--config-file</b> <i>config-file</i></b></dt> 
<dd>Specify a configuration file to use. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details of the file format and options. Also see the <i>config_file</i> entry in the same man page for details on how to include one config file into another. <p>When this option is specified, neither the system-wide configuration file /etc/lcovrc, nor the per-user configuration file ~/.lcovrc is read.</p> <p>This option may be useful when there is a need to run several instances of <b>geninfo</b> with different configuration file options in parallel.</p> <p>Note that this option must be specified in full - abbreviations are not supported.</p> </dd> 
<dt><b><b>--profile</b> [<i>profile-data-file</i>]</b></dt> 
<dd>Tell the tool to keep track of performance and other configuration data. If the optional <i>profile-data-file</i> is not specified, then the profile data is written to a file named with the same basename as the <i>--output-filename</i>, with suffix <i>&quot;.json&quot;</i> appended. <p>Profile data is useful if you are trying to optimize the <b>geninfo</b> implementation (see <b>$LCOV_ROOT/share/lcov/support-scripts/spreadsheet.py</b>), and can also enable faster 'geninfo --parallel' execution (see the &quot;--history-script&quot; section of this man page).</p> </dd> 
<dt><b><b>--history-script</b> <i>callback</i></b></dt> 
<dd>Tell the tool to use performance data from a prior job to predict resource usage by the current job. This may allow better segmentation to enable more balanced workloads between parallel threads - thus improving wall clock execution time. <p>A common source for the performance history is the <i>previous-profile-data-file</i> generated by the <i>&quot;--profile&quot;</i> argument.</p> <p>See a sample callback implementation in <b>$LCOV_ROOT/share/lcov/support-scripts/history.pm</b> and its use in <b>$LCOV_ROOT/share/lcov/example</b> in the installed release (or <b>.../example</b> and <b>.../scripts/history.pm</b> in the source repository).</p> <p>See <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details.</p> </dd> 
<dt><b><b>--external</b>, <b>--no-external</b></b></dt> 
<dd>Specify whether to capture coverage data for external source files.</dd>
</dl> <p>External source files are files which are not located in one of the directories specified by <i>--directory</i> or <i>--base-directory.</i> Use <i>--external</i> to include coverpoints in external source files while capturing coverage data or <i>--no-external</i> to exclude them. If your <i>--directory</i> or <i>--base-directory</i> path contains a soft link, then actual target directory is not considered to be &quot;internal&quot; unless the <i>--follow</i> option is used.</p><p>The <i>--no-external</i> option is somewhat of a blunt instrument; the <i>--exclude</i> and <i>--include</i> options provide finer grained control over which coverage data is and is not included if your project structure is complex and/or <i>--no-external</i> does not do what you want.</p>
<p>Data for external source files is <b>included</b> by default.</p>
<dl> 
<dt><b><b>-f</b>, <b>--follow</b></b></dt> 
<dd>Follow links when searching .gcda files, as well as to decide whether a particular (symbolically linked) source directory is &quot;internal&quot; to the project or not - see the <i>--no-external</i> option, above, for more information. The <i>--follow</i> command line option is equivalent to the <i>geninfo_follow_symlinks</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more information.</dd> 
<dt><b><b>--sort-input</b></b></dt> 
<dd>Specify whether to sort file names before capture and/or aggregation. Sorting reduces certain types of processing order-dependent output differences. See the <b>sort_input</b> section in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</dd> 
<dt><b><b>--gcov-tool</b> <i>tool</i></b></dt> 
<dd>Specify the location of the gcov tool. <p>If the <b>--gcov-tool</b> option is used multiple times, then the arguments are concatenated when the callback is executed - similar to how the gcc <b>-Xlinker</b> parameter works. This provides a possibly easier way to pass arguments to your tool, without requiring a wrapper script. In that case, your callback will be executed as: <i>tool-0 'tool-1; ... 'filename'</i>'. Note that the second and subsequent arguments are quoted when passed to the shell, in order to handle parameters which contain spaces.</p> <p>The <b>--gcov-tool</b> argument may be a <i>split_char</i> separated string - see <b>man(4) lcovrc</b>.</p> <p>A common use for this option is to enable LLVM:</p> </dd>
</dl> 
<pre>geninfo --gcov-tool llvm-cov --gcov-tool gcov ...
geninfo --gcov-tool llvm-cov,gcov ...
</pre>
<p>Note: 'llvm-cov gcov da_file_name' will generate output in gcov-compatible format as required by lcov.</p>
<p>If not specified, 'gcov' is used by default.</p>
<dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help text, then exit.</dd> 
<dt><b><b>--include</b> <i>pattern</i></b></dt> 
<dd>Include source files matching <i>pattern</i>. <p>Use this switch if you want to include coverage data for only a particular set of source files matching any of the given patterns. Multiple patterns can be specified by using multiple <b>--include</b> command line switches. The <i>patterns</i> will be interpreted as shell wildcard patterns (note that they may need to be escaped accordingly to prevent the shell from expanding them first).</p> <p>See the lcov man page for details.</p> </dd> 
<dt><b><b>--exclude</b> <i>pattern</i></b></dt> 
<dd>Exclude source files matching <i>pattern</i>. <p>Use this switch if you want to exclude coverage data from a particular set of source files matching any of the given patterns. Multiple patterns can be specified by using multiple <b>--exclude</b> command line switches. The <i>patterns</i> will be interpreted as shell wildcard patterns (note that they may need to be escaped accordingly to prevent the shell from expanding them first). Note: The pattern must be specified to match the <b>absolute</b> path of each source file.</p> <p>Can be combined with the <b>--include</b> command line switch. If a given file matches both the include pattern and the exclude pattern, the exclude pattern will take precedence.</p> <p>See the lcov man page for details.</p> </dd> 
<dt><b><b>--erase-functions</b> <i>regexp</i></b></dt> 
<dd>Exclude coverage data from lines which fall within a function whose name matches the supplied regexp. Note that this is a mangled or demangled name, depending on whether the --demangle-cpp option is used or not. <p>Note that this option requires that you use a gcc version which is new enough to support function begin/end line reports or that you configure the tool to derive the required data - see the <b>derive_function_end_line</b> discussion in the <b>lcovrc</b> man page.</p> </dd> 
<dt><b><b>--substitute</b> <i>regexp_pattern</i></b></dt> 
<dd>Apply Perl regexp <i>regexp_pattern</i> to source file names found during processing. This is useful when the path name reported by gcov does not match your source layout and the file is not found. See the lcov man page for more details.</dd> 
<dt><b><b>--omit-lines</b> <i>regexp</i></b></dt> 
<dd>Exclude coverage data from lines whose content matches <i>regexp</i>. <p>Use this switch if you want to exclude line, branch, and MC/DC coverage data for some particular constructs in your code (<i>e.g.</i>, some complicated macro). See the lcov man page for details.</p> </dd> 
<dt><b><b>--forget-test-names</b></b></dt> 
<dd>If non-zero, ignore testcase names in tracefile - <i>i.e.,</i> treat all coverage data as if it came from the same testcase. This may improve performance and reduce memory consumption if user does not need per-testcase coverage summary in coverage reports. <p>This option can also be configured permanently using the configuration file option <i>forget_testcase_names</i>.</p> </dd> 
<dt><b><b>--msg-log</b> [<i>log_file_name</i>]</b></dt> 
<dd>Specify location to store error and warning messages (in addition to writing to STDERR). If <i>log_file_name</i> is not specified, then default location is used.</dd> 
<dt><b><b>--ignore-errors</b> <i>errors</i></b></dt> 
<dd>Specify a list of errors after which to continue processing. <p>Use this option to specify a list of one or more classes of errors after which <b>geninfo</b> should continue processing instead of aborting. Note that the tool will generate a warning (rather than a fatal error) unless you ignore the error two (or more) times:</p> </dd>
</dl> 
<pre>geninfo ... --ignore-errors unused,unused
</pre>
<p><i>errors</i> can be a comma-separated list of the following keywords:</p> <dl> 
<dt><b><b>branch</b></b></dt> 
<dd>branch ID (2nd field in the .info file 'BRDA' entry) does not follow expected integer sequence.</dd> 
<dt><b><b>callback</b></b></dt> 
<dd>Version script error.</dd> 
<dt><b><b>child</b></b></dt> 
<dd>child process returned non-zero exit code during <i>--parallel</i> execution. This typically indicates that the child encountered an error: see the log file immediately above this message. In contrast: the <b>parallel</b> error indicates an unexpected/unhandled exception in the child process - not a 'typical' lcov error.</dd> 
<dt><b><b>corrupt</b></b></dt> 
<dd>corrupt/unreadable file found.</dd> 
<dt><b><b>count</b></b></dt> 
<dd>An excessive number of messages of some class have been reported - subsequent messages of that type will be suppressed. The limit can be controlled by the 'max_message_count' variable. See the lcovrc man page.</dd> 
<dt><b><b>deprecated</b></b></dt> 
<dd>You are using a deprecated option. This option will be removed in an upcoming release - so you should change your scripts now.</dd> 
<dt><b><b>empty</b></b></dt> 
<dd>the .info data file is empty (<i>e.g.</i>, because all the code was 'removed' or excluded.</dd> 
<dt><b><b>excessive</b></b></dt> 
<dd>your coverage data contains a suspiciously large 'hit' count which is unlikely to be correct - possibly indicating a bug in your toolchain. <p>See the <i>excessive_count_threshold</i> section in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> </dd> 
<dt><b><b>fork</b></b></dt> 
<dd>Unable to create child process during <i>--parallel</i> execution. If the message is ignored (<i>--ignore-errors fork</i>), then genhtml will wait a brief period and then retry the failed execution. If you see continued errors, either turn off or reduce parallelism, set a memory limit, or find a larger server to run the task.</dd> 
<dt><b><b>format</b></b></dt> 
<dd>Unexpected syntax or value found in .info file - for example, negative number or zero line number encountered.</dd> 
<dt><b><b>gcov</b></b></dt> 
<dd>the gcov tool returned with a non-zero return code.</dd> 
<dt><b><b>graph</b></b></dt> 
<dd>the graph file could not be found or is corrupted.</dd> 
<dt><b><b>inconsistent</b></b></dt> 
<dd>your coverage data is internally inconsistent: it makes two or more mutually exclusive claims. For example, some expression is marked as both an exception branch and not an exception branch. (See <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details.</dd> 
<dt><b><b>internal</b></b></dt> 
<dd>internal tool issue detected. Please report this bug along with a testcase.</dd> 
<dt><b><b>mismatch</b></b></dt> 
<dd>Incorrect information found in coverage data and/or source code - for example, the source code contains overlapping exclusion directives.</dd> 
<dt><b><b>missing</b></b></dt> 
<dd>File does not exist or is not readable.</dd> 
<dt><b><b>negative</b></b></dt> 
<dd>negative 'hit' count found. <p>Note that negative counts may be caused by a known GCC bug - see</p> </dd>
</dl> 
<pre>https://gcc.gnu.org/bugzilla/show_bug.cgi?id=68080
</pre>
<p>and try compiling with &quot;-fprofile-update=atomic&quot;. You will need to recompile, re-run your tests, and re-capture coverage data.</p>
<dl> 
<dt><b><b>package</b></b></dt> 
<dd>a required perl package is not installed on your system. In some cases, it is possible to ignore this message and continue - however, certain features will be disabled in that case.</dd> 
<dt><b><b>parallel</b></b></dt> 
<dd>various types of errors related to parallelism - <i>i.e.,</i> a child process died due to an error. The corresponding error message appears in the log file immediately before the <i>parallel</i> error. <p>If you see an error related to parallel execution that seems invalid, it may be a good idea to remove the --parallel flag and try again. If removing the flag leads to a different result, please report the issue (along with a testcase) so that the tool can be fixed.</p> </dd> 
<dt><b><b>parent</b></b></dt> 
<dd>the parent process exited while child was active during <i>--parallel</i> execution. This happens when the parent has encountered a fatal error - <i>e.g.</i> an error in some other child which was not ignored. This child cannot continue working without its parent - and so will exit.</dd> 
<dt><b><b>path</b></b></dt> 
<dd>some file paths were not resolved - <i>e.g.</i>, .gcno file corresponding to some .gcda was not found see <i>--build-directory</i> option for additional information.</dd> 
<dt><b><b>range</b></b></dt> 
<dd>Coverage data refers to a line number which is larger than the number of lines in the source file. This can be caused by a version mismatch or by an issue in the <i>gcov</i> data.</dd> 
<dt><b><b>source</b></b></dt> 
<dd>the source code file for a data set could not be found.</dd> 
<dt><b><b>unreachable</b></b></dt> 
<dd>a coverpoint (line, branch, function, or MC/DC) within an &quot;unreachable&quot; region is executed (hit); either the code, directive placement, or both are wrong. If the error is ignored, the offending coverpoint is retained (not excluded) or not, depending on the value of the <i>retain_unreachable_coverpoints_if_executed</i> configuration parameter. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> and the <i>&quot;Exclusion markers&quot;</i> section, above.</dd> 
<dt><b><b>unsupported</b></b></dt> 
<dd>the requested feature is not supported for this tool configuration. For example, function begin/end line range exclusions use some GCOV features that are not available in older GCC releases.</dd> 
<dt><b><b>unused</b></b></dt> 
<dd>the include/exclude/erase/omit/substitute pattern did not match any file pathnames.</dd> 
<dt><b><b>usage</b></b></dt> 
<dd>unsupported usage detected - <i>e.g.</i> an unsupported option combination.</dd> 
<dt><b><b>utility</b></b></dt> 
<dd>a tool called during processing returned an error code (<i>e.g.</i>, 'find' encountered an unreadable directory).</dd> 
<dt><b><b>version</b></b></dt> 
<dd>revision control IDs of the file which we are trying to merge are not the same - line numbering and other information may be incorrect.</dd>
</dl>
<p>Also see the <i>--ignore-errors</i> section in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>. The description there may be more complete and/or more fully explained.</p>
<p>See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a discussion of the 'max_message_count' parameter which can be used to control the number of warnings which are emitted before all subsequent messages are suppressed. This can be used to reduce log file volume.</p>
<dl> 
<dt><b><b>--expect-message-count</b> <i>message_type</i> = <i>expr</i> [,*message_type* = <i>expr</i>]</b></dt> 
<dd>Give <b>geninfo</b> a constraint on the number of messages of one or more types which are expected to be produced during execution. If the constraint is not true, then generate an error of type <i>&quot;count&quot;</i> (see above). <p>See <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details about the flag, as well as the <i>&quot;expect_message_count&quot;</i> section in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a description of the equivalent configuration file option.</p> </dd> 
<dt><b><b>--keep-going</b></b></dt> 
<dd>Do not stop if error occurs: attempt to generate a result, however flawed. <p>This command line option corresponds to the <i>stop_on_error [0|1]</i> lcovrc option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more details.</p> </dd> 
<dt><b><b>--fail-under-lines</b> <i>percentage</i></b></dt> 
<dd>Use this option to tell geninfo to exit with a status of 1 if the total line coverage is less than <i>percentage.</i> See <b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b> for more details.</dd> 
<dt><b><b>--preserve</b></b></dt> 
<dd>Preserve intermediate data files (<i>e.g.</i>, for debugging). <p>By default, intermediate files are deleted.</p> </dd> 
<dt><b><b>--filter</b> <i>filters</i></b></dt> 
<dd>Specify a list of coverpoint filters to apply to input data. See the genhtml man page for details.</dd> 
<dt><b><b>--demangle-cpp</b> [param]</b></dt> 
<dd>Demangle C++ method and function names in captured output. See the genhtml man page for details.</dd> 
<dt><b><b>-i</b>, <b>--initial</b></b></dt> 
<dd>Capture initial zero coverage data.</dd>
</dl> <p>Run geninfo with this option on the directories containing .bb, .bbg or .gcno files before running any test case. The result is a &quot;baseline&quot; coverage data file that contains zero coverage for every instrumented line and function. Combine this data file (using lcov -a) with coverage data files captured after a test run to ensure that the percentage of total lines covered is correct even when not all object code files were loaded during the test. Also see the <i>--all</i> flag, below.</p><p>Note: the <b>--initial</b> option is not supported for gcc versions less than 6, and does not generate branch coverage information for gcc versions less than 8.</p>
<dl> 
<dt><b><b>--all</b></b></dt> 
<dd>Capture coverage data from both compile time (.gcno) data files which do not have corresponding runtime (.gcda) data files, as well as from those that <i>do</i> have corresponding runtime data. There will be no runtime data unless some executable which links the corresponding object file has run to completion. <p>Note that the execution count of coverpoints found only in files which do not have any runtime data will be zero.</p> <p>This flag is ignored if the <i>--initial</i> flag is set.</p> <p>Using the <b>--all</b> flag is equivalent to executing both <i>geninfo --initial ...</i> and <i>geninfo ...</i> and merging the result.</p> <p>Also see the <i>geninfo_capture_all</i> entry in <b><a href="/docs/linux/man/5-man/">man</a>(5) lcovrc</b>.</p> </dd> 
<dt><b><b>--no-markers</b></b></dt> 
<dd>Unless the <i>--no-markers</i> option is used, <b>geninfo</b> will apply both <i>region</i> and <i>branch_region</i> filters to the captured coverage data. Use this option if you want to get coverage data without regard to exclusion markers in the source code file. <p>If any <i>--filter</i> options are applied, then the default region filters are not used.</p> <p><i>--no-markers</i> should not be specified along with <i>--filter</i>.</p> </dd> 
<dt><b><b>--no-recursion</b></b></dt> 
<dd>Use this option if you want to get coverage data for the specified directory only without processing subdirectories.</dd> 
<dt><b><b>-o</b>, <b>--output-filename</b> <i>output-filename</i></b></dt> 
<dd>Write all data to <i>output-filename</i>.</dd>
</dl> <p>If you want to have all data written to a single file (for easier handling), use this option to specify the respective filename. By default, one tracefile will be created for each processed .gcda file.</p><dl> 
<dt><b><b>--context-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to collect additional tool execution context information - to aid in infrastructure debugging and/or tracking. <p>See the genhtml man page for more details on the context script.</p> </dd> 
<dt><b><b>--criteria-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to test for coverage acceptance criteria. <p>See the genhtml man page for more details on the criteria script. Note that geninfo does not keep track of date and owner information (see the <i>--annotate-script</i> entry in the genhtml man page) - so this information is not passed to the geninfo callback.</p> </dd> 
<dt><b><b>--resolve-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to find the file path for some source or GCNO file which appears in an input data file if the file is not found after applying <i>--substitute</i> patterns and searching the <i>--source-directory</i> or <i>--build-directory</i> list. <p>This option is equivalent to the <b>resolve_script</b> config file option. In addition, the <i>geninfo_follow_path_links</i> config file option can be used to resolve source paths to their actual target.</p> <p>See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> </dd> 
<dt><b><b>--version-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to get a source file's version ID from revision control when extracting data. The ID is used for error checking when merging .info files. <p>See the genhtml man page for more details on the version script.</p> </dd> 
<dt><b><b>--unreachable-script</b> <i>module</i></b></dt> 
<dd>Use <i>module</i> to decide whether particular branch expressions and/or MC/DC conditions should be removed from the coverage report. This option is equivalent to the <b>unreachable_script</b> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details. <p>Note that <i>&quot;module&quot;</i> is required to be a Perl module.</p> <p>See the genhtml man page and the <i>&quot;Exclusion markers&quot;</i> section, above, for more information.</p> </dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Increment informational message verbosity. This is mainly used for script and/or flow debugging - <i>e.g.</i>, to figure out which data file are found, where. Also see the <b>--quiet</b> flag.</dd>
</dl> <p>Messages are sent to stdout unless there is no output file (<i>i.e.</i>, if the coverage data is written to stdout rather than to a file) and to stderr otherwise.</p><dl> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Decrement informational message verbosity.</dd>
</dl> <p>Decreased verbosity will suppress 'progress' messages for example - while error and warning messages will continue to be printed.</p><dl> 
<dt><b><b>--debug</b></b></dt> 
<dd>Increment 'debug messages' verbosity. This is useful primarily to developers who want to enhance the lcov tool suite.</dd> 
<dt><b><b>--comment</b> <i>comment_string</i></b></dt> 
<dd>Append <i>comment_string</i> to list of comments emitted into output result file. This option may be specified multiple times. Comments are printed at the top of the file, in the order they were specified. <p>Comments can be useful to document the conditions under which the trace file was generated: host, date, environment, <i>etc.</i></p> </dd> 
<dt><b><b>--parallel</b> [<i>integer</i>], <b>-j</b> [<i>integer</i>]</b></dt> 
<dd>Specify parallelism to use during processing (maximum number of forked child processes). If the optional integer parallelism parameter is zero or is missing, then use to use up the number of cores on the machine. Default is to use a single process (no parallelism).</dd>
</dl> <p>The <i>--large-file</i> option described below may be necessary to enable parallelism to succeed in the presence of data files which consume excessive memory in <b>gcov</b>.</p><p>Also see the <i>memory, memory_percentage, max_fork_fails, fork_fail_timeout, geninfo_chunk_size</i> and <i>geninfo_interval_update</i> entries in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a description of some options which may aid in parameter tuning and performance optimization. A previously generated execution profile may help to enable better utilization and faster parallel execution. See the <i>&quot;--profile&quot;</i> and <i>&quot;--history-script&quot;</i> sections of this man page.</p>
<dl> 
<dt><b><b>--large-file</b> <i>regexp</i></b></dt> 
<dd>GCDA files whose name matches a <i>--large-file</i> regexp are processed serially - not in parallel with other files - so that their <b>gcov</b> process can use all available system memory. <p>Use this option is you see errors related to memory allocation from gcov.</p> <p>This feature is exactly as if you had moved the matching GCDA files to another location and processed them serially, then processed remaining GDCA files in parallel and merged the results.</p> <p>This option may be used multiple times to specify more than one regexp.</p> </dd> 
<dt><b><b>--memory</b> <i>integer</i></b></dt> 
<dd>Specify the maximum amount of memory to use during parallel processing, in Mb. Effectively, the process will not fork() if this limit would be exceeded. Default is 0 (zero) - which means that there is no limit. <p>This option may be useful if the compute farm environment imposes strict limits on resource utilization such that the job will be killed if it tries to use too many parallel children - but the user does not know a priori what the permissible maximum is. This option enables the tool to use maximum parallelism - up to the limit imposed by the memory restriction.</p> <p>The configuration file <i>memory_percentage</i> option provided another way to set the maximum memory consumption. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> </dd> 
<dt><b><b>--rc</b> <i>keyword</i> = <i>value</i></b></dt> 
<dd>Override a configuration directive. <p>Use this option to specify a <i>keyword = value</i> statement which overrides the corresponding configuration statement in the lcovrc configuration file. You can specify this option more than once to override multiple configuration statements. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a list of available keywords and their meaning.</p> </dd> 
<dt><b><b>-t</b>, <b>--test-name</b> <i>testname</i></b></dt> 
<dd>Use test case name <i>testname</i> for resulting data. Valid test case names can consist of letters, decimal digits and the underscore character ('_').</dd>
</dl> <p>This proves useful when data from several test cases is merged (<i>i.e.</i> by simply concatenating the respective tracefiles) in which case a test name can be used to differentiate between data from each test case.</p><dl> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version number, then exit.</dd> 
<dt><b><b>--tempdir</b> <i>dirname</i></b></dt> 
<dd>Write temporary and intermediate data to indicated directory. Default is &quot;/tmp&quot;.</dd>
</dl><h2>TRACEFILE FORMAT</h2>
<p>Following is a quick description of the tracefile format as used by <b>genhtml</b>, <b>geninfo</b> and <b>lcov</b>.</p>
<p>A tracefile is made up of several human-readable lines of text, divided into sections. If the <b>---comment comment_string</b> option is supplied, then:</p> 
<pre>#comment_string
</pre>
<p>will appear at the top of the tracefile. There is no space before or after the <i>#</i> character.</p>
<p>If available, a tracefile begins with the <i>testname</i> which is stored in the following format:</p> 
<pre>TN:&lt;test name&gt;
</pre>
<p>For each source file referenced in the .gcda file, there is a section containing filename and coverage data:</p> 
<pre>SF:&lt;path to the source file&gt;
</pre>
<p>An optional source code version ID follows:</p> 
<pre>VER:&lt;version ID&gt;
</pre>
<p>If present, the version ID is compared before file entries are merged (see <b>lcov --add-tracefile</b>), and before the 'source detail' view is generated by genhtml. See the <b>--version-script callback_script</b> documentation and the sample usage in the lcov regression test examples.</p>
<p>Function coverage data follows. Note that the format of the function coverage data has changed from LCOV 2.2 onward. The tool continues to be able to read the old format but now writes only the new format. This change was made so that <b>function</b> filter outcome is persistent in the generated tracefile.</p>
<p>Functions and their aliases are recorded contiguously:</p>
<p>First, the leader:</p> 
<pre>FNL:&lt;index&gt;,&lt;line number of function start&gt;[,line number of function end&gt;]
</pre>
<p>Then the aliases of the function; there will be at least one alias. All aliases of a particular function share the same index.</p> 
<pre>FNA:&lt;index&gt;,&lt;execution count&gt;,&lt;name&gt;
</pre>
<p>The now-obsolete function data format is:</p> 
<pre>FN:&lt;line number of function start&gt;,[&lt;line number of function end&gt;,]&lt;function name&gt;
</pre>
<p>The 'end' line number is optional, and is generated only if the compiler/toolchain version is recent enough to generate the data (<i>e.g.</i>, gcc 9 or newer). This data is used to support the <b>--erase-functions</b> and <b>--show-proportions</b> options. If the function end line data is not available, then these features will not work.</p>
<p>Next, there is a list of execution counts for each instrumented function:</p> 
<pre>FNDA:&lt;execution count&gt;,&lt;function name&gt;
</pre>
<p>This list is followed by two lines containing the number of functions found and hit:</p> 
<pre>FNF:&lt;number of functions found&gt;
FNH:&lt;number of function hit&gt;
</pre>
<p>Note that, as of LCOV 2.2, these numbers count function groups - not the individual aliases.</p>
<p>Branch coverage information is stored one line per branch:</p> 
<pre>BRDA:&lt;line_number&gt;,[&lt;exception&gt;][&lt;fallthrough][&lt;unreachable&gt;]&lt;block&gt;,&lt;branch&gt;,&lt;taken&gt;
</pre>
<dl> 
<dt><b><i>&lt;line_number&gt;</i></b></dt> 
<dd>is the line number where the branch is found - and is expected to be a non-zero integer.</dd> 
<dt><b><i>&lt;block&gt;</i> and <i>&lt;branch&gt;</i></b></dt> 
<dd>serve to uniquely define a particular edge in the expression tree of a particular conditional found on the associated line. <p>Within a particular line, <i>&lt;block&gt;</i> is an integer numbered from zero with no gaps. For some languages and some coding styles, there will only be one block (index value zero) on any particular line.</p> <p><i>&lt;branch&gt;</i> is a string which serves to uniquely identify a particular edge. For some languages and tools - <i>e.g.</i>, C/C++ code compiled with gcc or llvm - <i>&lt;branch&gt;</i> is an ordered integer index related to expression tree traversal order of the associated conditional. For others, it may be a meaningful string - see below. <i>&lt;branch&gt;</i> appears in the 'tooltip' popup of the associated branch in the <b>genhtml</b> output - so human-readable values are helpful to users who are trying to understand coverage results - for example, in order to develop additional regression tests, to improve coverage.</p> </dd> 
<dt><b><i>&lt;taken&gt;</i></b></dt> 
<dd>is either '-' if the corresponding expression was never evaluated (<i>e.g.</i>, the basic block containing the branch was never executed) or a number indicating how often that branch was taken.</dd> 
<dt><b><i>&lt;exception&gt;</i></b></dt> 
<dd>is 'e' (single character) if this is a branch related to exception handling - and is not present if the branch is not related to exceptions. Exception branch identification requires compiler support. geninfo will be able to identify exception branches only if your toolchain version is new enough to support the feature.</dd> 
<dt><b><i>&lt;fallthrough&gt;</i></b></dt> 
<dd>is 'f' (single character) if this is a branch is marked as 'fallthrough' (<i>e.g.</i>, in the gcov output) - and is not present if the branch is not marked. Fallthrough branch identification requires compiler support. geninfo will be able to identify fallthrough branches only if your toolchain version is new enough to support the feature. A branch may be marked as '&lt;exception&gt;' or '&lt;fallthough' - but not both.</dd> 
<dt><b><i>&lt;unreachable&gt;</i></b></dt> 
<dd>is 'U' (single character) if this branch is associated with an 'unreachable directive, and is not present if the branch is reachable. Unreachability is intended to mark branch expressions which are should not appear in coverage reports - enabling users to ignore uncovered branches which can never be covered, to concentrate on other areas of the coverage report. <p>See the <i>&quot;--unreachable-script&quot;</i> discussion in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> and the <i>&quot;ignore_unreachable_flag&quot;</i> discussion in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more information on how branch exclusion markers are set and used.</p> </dd>
</dl><p>The following are example branch records whose <i>&lt;branch&gt;</i> expression values are human-readable strings.</p> 
<pre>BRDA:10,0,enable,1
BRDA:10,0,!enable,0
</pre>
<p>In this case, the corresponding code from line 10 is very likely similar to:</p> 
<pre>if (enable) {
  ...
}
</pre>
<p>such that the associated testcase entered the block ('enable' evaluated to 'true').</p>
<p>Arbitrarily complicated branch expressions are supported - including branch expressions which contain commas (<i>e.g.,</i> in an expression containing a function call).</p>
<p>Note that particular tools may or may not suppress expressions which are statically true or statically false - <i>e.g.,</i> expressions using template parameters. This makes it potentially complicated to compare coverage data generated by two different tools.</p>
<p>A note on branch identification, matching, and merging:</p>
<p>As noted previously: lcov merely presents coverage data which is identified by other tools such as gcov. Unfortunately, gcov (and other tools) do not produce sufficient information to uniquely identify branch expressions - so lcov is forced to use a heuristic solution based on the order of appearance as well as the number and type of individual branch elements - say, in the gcov output.</p>
<p>lcov computes a 'signature' for each &quot;&lt;block&gt;&quot;. If the block ID and signature found while capturing data from multiple files or while merging coverage data - then the block is considered identical and corresponding expression counts are combined.</p>
<p>Within a particular line, there may be one or more blocks with the same signature - for example, corresponding to independent branch expressions in function call arguments on that line, or to different macro or template expansion. lcov keeps track of the order that branch blocks were found (say, in the gcov output or in an lcov .info file).</p>
<p>When merging branch data on a particular line:</p> <ul> <li>Blocks which have different signatures are considered to be distinct.</li> <li>Blocks which have identical signatures are matched in order: the zeroth block with signature <i>s1</i> in coverage DB A is merged with the zeroth block with signature <i>s1</i> in coverage DB B - and so on.</li> <li>If one or the other DB does not contain some signature, or one DB contains more blocks with the same signature: then those non-matching blocks are simply copied to the merged output.</li>
</ul><p>This heuristic can cause ambiguity in the generated report - especially for cases that a particular line expands in different ways in different compilation units - <i>e.g.,</i> due to template or macro expansion. In such cases, it may not be possible for lcov to know that some block whose signature and order appear to match, is not actually the same block. It may be possible to refactor the code slightly to introduce explicit temporaries (on their own line) to resolve the ambiguity.</p>
<p>Branch coverage summaries are stored in two lines:</p> 
<pre>BRF:&lt;number of branches found&gt;
</pre>
<p>Note that this count does not include 'excluded' branches. Excluded branches <i>do</i> appear as BRDA records.</p> 
<pre>BRH:&lt;number of branches hit&gt;
</pre>
<p>Note that this count does not include 'excluded' branches. Excluded branches <i>do</i> appear as BRDA records.</p>
<p>MC/DC information is stored one line per expression:</p> 
<pre>MCDC:&lt;line_number&gt;,[&lt;unreachable&gt;]&lt;groupSize&gt;,&lt;sense&gt;,&lt;taken&gt;,&lt;index&gt;,&lt;expression&gt;
</pre>
<p>where:</p> <dl> 
<dt><b><i>&lt;line_number&gt;</i></b></dt> 
<dd>is the line number where the condition is found - and is expected to be a non-zero integer.</dd> 
<dt><b><i>&lt;groupSize&gt;</i> and <i>&lt;index&gt;</i></b></dt> 
<dd>serve to uniquely define a particular element in the expression tree of a particular conditional found on the associated line. <p>Within a particular line and group,</p> </dd> 
<dt><b><i>&lt;index&gt;</i></b></dt> 
<dd>is an integer numbered from zero to <i>&lt;groupSize&gt; - 1</i> with no gaps. For some languages and some coding styles, there will only be one group on any particular line.</dd> 
<dt><b><i>&lt;sense&gt;</i></b></dt> 
<dd>is either <i>&quot;f&quot;</i> or <i>&quot;t&quot;</i>, indicating whether the condition is sensitive to the indicated change - that is, does the condition outcome change if the corresponding changes from 'false' to 'true' or from 'true to false, respectively.</dd> 
<dt><b><i>&lt;taken&gt;</i></b></dt> 
<dd>is a count - 0 (zero) if the expression was not sensitized, non-zero if it was sensitized. Note that some tools may treat <i>&lt;taken&gt;</i> as the number of times that the expression was sensitized where others may treat it as a boolean - 1:sensitized or 0: not sensitized.</dd> 
<dt><b><i>&lt;expression&gt;</i></b></dt> 
<dd>is an arbitrary string, intended to be a meaningful string which will help the user to understand the condition context - see below. <i>&lt;expression&gt;</i> appears in the 'tooltip' popup of the associated MC/DC condition in the <b>genhtml</b> output - so human-readable values are helpful to users who are trying to understand coverage results - for example, in order to develop additional regression tests, to improve coverage. <p>For a given &lt;groupSize&gt; and &lt;index&gt;, the &lt;expression&gt; should be identical for both &quot;t&quot; and &quot;f&quot; senses.</p> </dd> 
<dt><b><i>&lt;unreachable&gt;</i></b></dt> 
<dd>is 'U' (single character) if this condition is associated with an 'unreachable directive, and is not present if the condition is reachable. Unreachability is intended to mark conditions which should not appear in coverage reports - enabling users to ignore uncovered conditions which can never be covered, to concentrate on other areas of the coverage report. <p>See the <i>&quot;--unreachable-script&quot;</i> discussion in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> and the <i>&quot;ignore_unreachable_flag&quot;</i> discussion in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more information on how branch exclusion markers are set and used.</p> </dd>
</dl><p>The following are example MC/DC records whose <i>&lt;expression&gt;</i> values are human-readable strings.</p> 
<pre>MCDC:10,2,f,0,0,enable
MCDC:10,2,t,1,0,enable
...
</pre>
<p>In this case, the corresponding code from line 10 is very likely similar to:</p> 
<pre>if (enable ...) {
  ...
}
</pre>
<p>such that the associated testcase was sensitive to a change of 'enable' from true to false (but not the converse).</p>
<p>Arbitrarily complicated expressions are supported - including expressions which contain commas (<i>e.g.,</i> in an expression containing a function call).</p>
<p>Note that particular tools may or may not suppress expressions which are statically true or statically false - <i>e.g.,</i> expressions using template parameters. This makes it potentially complicated to compare coverage data generated by two different tools.</p>
<p>MCDC coverage summaries are stored in two lines:</p> 
<pre>MCF:&lt;number of conditions found&gt;
</pre>
<p>Note that this count does not include 'excluded' conditions. Excluded branches <i>do</i> appear as MCDC records.</p> 
<pre>MCH:&lt;number of condition hit&gt;
</pre>
<p>Note that this count does not include 'excluded' conditions. Excluded branches <i>do</i> appear as MCDC records.</p>
<p>Then there is a list of execution counts for each instrumented line (<i>i.e.</i> a line which resulted in executable code):</p> 
<pre>DA:&lt;line number&gt;,&lt;execution count&gt;[,&lt;checksum&gt;]
</pre>
<p>Note that there may be an optional checksum present for each instrumented line. The current <b>geninfo</b> implementation uses an MD5 hash as checksumming algorithm.</p>
<p>At the end of a section, there is a summary about how many lines were found and how many were actually instrumented:</p> 
<pre>LH:&lt;number of lines with a non-zero execution count&gt;
LF:&lt;number of instrumented lines&gt;
</pre>
<p>Each sections ends with:</p> 
<pre>end_of_record
</pre>
<p>In addition to the main source code file there are sections for all #included files which also contain executable code.</p>
<p>Note that the absolute path of a source file is generated by interpreting the contents of the respective .gcno file (see <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b> for more information on this file type). Relative filenames are prefixed with the directory in which the .gcno file is found.</p>
<p>Note also that symbolic links to the .gcno file will be resolved so that the actual file path is used instead of the path to a link. This approach is necessary for the mechanism to work with the /proc/gcov files.</p> <h2>FILES</h2> <dl> 
<dt><b><i>/etc/lcovrc</i></b></dt> 
<dd>The system-wide configuration file.</dd> 
<dt><b><i>~/.lcovrc</i></b></dt> 
<dd>The per-user configuration file.</dd> 
<dt><b><b>bin</b>/getp4version</b></dt> 
<dd>Sample script for use with <b>--version-script</b> that obtains version IDs via Perforce.</dd> 
<dt><b><b>bin</b>/get_signature</b></dt> 
<dd>Sample script for use with <b>--version-script</b> that uses md5hash as version IDs.</dd>
</dl><h2>AUTHOR</h2>
<p>Peter Oberparleiter &lt;&lt;Peter.Oberparleiter@de.ibm.com&gt;&gt;</p> <dl> 
<dt><b>Henry Cox &lt;&lt;henry.cox@mediatek.com&gt;&gt;</b></dt> 
<dd>Filtering, error management, parallel execution sections.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>, <b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b>, <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>, <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b>, <b>llvm2lcov(1) &lt;file://../man/llvm2lcov.1.html&gt;</b></p>
<p>&lt;https://github.com/linux-test-project/lcov&gt;</p> <h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
